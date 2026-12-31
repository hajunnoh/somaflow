#!/usr/bin/env python3
"""글에 인용한 논문이 철회되거나 정정되지 않았는지 봅니다. 인터넷이 필요하고 5초쯤 걸립니다.

사용: python3 tools/papers.py

미국 국립의학도서관의 PubMed에 논문 번호만 물어봅니다.
"철회"가 나오면 그 논문을 글에서 빼고, "정정"이 나오면 무엇이 바뀌었는지 읽고 우리 문장과 맞춰 봅니다.
코크란 리뷰에 "새 판"이 나오면 링크와 숫자를 새 판으로 바꿉니다.
살펴본 정정은 SEEN에 적어 두면 다시 나오지 않습니다."""
import glob, os, re, subprocess, sys, time
import xml.etree.ElementTree as ET
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
API = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id="
KIND = {"RetractionIn": "철회", "PartialRetractionIn": "일부 철회", "ExpressionOfConcernIn": "우려 표명", "ErratumIn": "정정",
        "UpdateIn": "새 판", "CorrectedandRepublishedIn": "고쳐서 다시 냄", "RetractedandRepublishedIn": "철회 뒤 다시 냄"}
# 2026-12-31에 살펴본 정정
SEEN = {"27440192", "28698222", "32426160",   # 정정문을 읽음: 우리가 쓴 숫자와 상관없음
        "10904038", "28975661", "31105044", "34994794", "37068252", "40713949"}   # 정정문은 열리지 않아, 지금의 초록과 우리 문장을 맞춰 봄: 같음

use = defaultdict(set)
for p in glob.glob(ROOT + "**/index.html", recursive=True):
    for i in re.findall(r"pubmed\.ncbi\.nlm\.nih\.gov/(\d+)", open(p, encoding="utf-8").read()):
        use[i].add(os.path.dirname(p)[len(ROOT):] or "홈")
ids, got, found = sorted(use, key=int), set(), 0
for k in range(0, len(ids), 80):
    x = subprocess.run(["curl", "-s", "-m", "60", API + ",".join(ids[k:k + 80])], capture_output=True).stdout
    try:
        records = list(ET.fromstring(x))
    except ET.ParseError:
        sys.exit("PubMed가 답하지 않습니다. 잠시 뒤에 다시 해 보세요")
    for a in records:
        i = a.findtext(".//PMID"); got.add(i)
        what = [KIND[c.get("RefType")] + " " + (c.findtext("RefSource") or "")[:70] for c in a.iter("CommentsCorrections") if c.get("RefType") in KIND]
        if any("Retracted" in (t.text or "") for t in a.iter("PublicationType")):
            what.insert(0, "철회된 논문")
        if not what or (i in SEEN and all(w.startswith("정정") for w in what)):
            continue
        found += 1; print(f"https://pubmed.ncbi.nlm.nih.gov/{i}/  {', '.join(sorted(use[i]))}\n    " + "\n    ".join(what))
    time.sleep(.4)   # 1초에 세 번까지만 물을 수 있다
missing = [i for i in ids if i not in got]
if missing: print("PubMed에서 찾지 못한 번호:", ", ".join(missing))
print(f"논문 {len(ids)}편 중 살필 것 {found + len(missing)}편")
