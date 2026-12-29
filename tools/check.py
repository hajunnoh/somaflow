#!/usr/bin/env python3
"""올리기 전에 홈페이지 파일을 점검합니다. 문제가 있으면 목록을 보여 주고 1을 돌려줍니다.

    python3 tools/check.py

살피는 곳: 태그 짝, 제목 단계, 내부 링크와 글 안의 위치, 그림 파일과 크기·대체 글,
검색엔진용 정보와 화면 글의 일치, RSS와 사이트맵, 글꼴 파일, 운영시간·수업료처럼 여러 곳에 적힌 사실
"""
import glob, html, json, os, re, sys
import xml.etree.ElementTree as ET
from urllib.parse import urlparse

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = "https://www.somaflow.kr"; bad = []
def chk(ok, msg):
    if not ok: bad.append(msg)
def rd(p): return open(p, encoding="utf-8").read()
def text(h): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip()
files = ["index.html", "404.html"] + sorted(glob.glob("*/index.html")) + sorted(glob.glob("programs/*/index.html")) + sorted(glob.glob("notes/*/index.html"))
arts = [f for f in files if re.match(r"notes/[^/]+/index\.html", f)]
seen = {"제목": {}, "설명": {}}

for n in ("google-site-verification", "naver-site-verification"):
    chk(re.search(rf'<meta name="{n}" content="[\w-]{{20,}}"', rd("index.html").split("</head>")[0]), f"index.html: {n} 태그가 없음 (지우면 검색엔진의 소유확인이 풀릴 수 있습니다)")

for f in files:
    s = rd(f); vis = re.sub(r"<script.*?</script>|<!--.*?-->", "", s, flags=re.S)
    for tag in "div section ul ol li p a h1 h2 h3 table tr td th strong span main footer figure picture nav details".split():
        o, c = len(re.findall(rf"<{tag}[ >]", vis)), len(re.findall(rf"</{tag}>", vis)); chk(o == c, f"{f}: <{tag}> 여는 태그 {o}개, 닫는 태그 {c}개")
    last = 0
    for m in re.finditer(r"<h([1-6])[^>]*>(.*?)</h\1>", vis, re.S):
        l = int(m.group(1)); chk(not last or l <= last + 1, f"{f}: 제목 단계가 h{last}에서 h{l}로 건너뜀 ({text(m.group(2))[:20]})"); last = l
    chk(len(re.findall(r"<h1[ >]", vis)) == 1, f"{f}: h1은 하나여야 함")
    for h in set(re.findall(r'(?:href|src)="(/[^"]*)"', s)):
        u = urlparse(h); p = u.path.lstrip("/"); t = os.path.join(p, "index.html") if p == "" or p.endswith("/") else p
        if not os.path.exists(t): bad.append(f"{f}: 없는 주소 {h}"); continue
        if u.fragment and t.endswith(".html"): chk(f'id="{u.fragment}"' in rd(t), f"{f}: 없는 위치 {h}")
    for h in set(re.findall(r'href="#([^"]+)"', vis)): chk(f'id="{h}"' in vis, f"{f}: 글 안에 없는 위치 #{h}")
    for h in re.findall(r'srcset="([^"]*)"', s):
        for u in (x.strip().split()[0] for x in h.split(",")): chk(os.path.exists(u.lstrip("/").split("?")[0]), f"{f}: 없는 그림 {u}")
    for i in re.findall(r"<img[^>]*\ssrc=[^>]*>", vis): chk(all(a in i for a in ("alt=", "width=", "height=")), f"{f}: 그림에 alt, width, height가 모두 있어야 함 {i[:80]}")
    t = re.search(r"<title>(.*?)</title>", s).group(1); d = re.search(r'<meta name="description" content="(.*?)">', s); d = d.group(1) if d else None
    if f != "404.html":
        for k, v in (("제목", t), ("설명", d)):
            chk(v and v not in seen[k], f"{f}: {k}이 비었거나 {seen[k].get(v)}과 같음"); seen[k][v] = f
        for k, v in (("og:title", t), ("og:description", d)): chk(f'property="{k}" content="{v}"' in s, f"{f}: {k}이 화면 정보와 다름 (sync.py를 실행하세요)")
        u = SITE + "/" + f[:-len("index.html")]; chk(f'<link rel="canonical" href="{u}">' in s, f"{f}: 대표 주소가 {u}가 아님")
    for b in re.findall(r'<script type="application/ld\+json">\n(.*?)\n  </script>', s, re.S):
        try: g = json.loads(b)
        except ValueError as e: bad.append(f"{f}: JSON-LD 형식 오류 {e}"); continue
        body = text(re.search(r"<main.*?</main>", s, re.S).group(0))
        for n in g.get("@graph", []):
            if n["@type"] == "FAQPage":
                faq = re.search(r'<section class="note-faq" id="faq">\s*<h2>.*?</h2>(.*?)</section>', s, re.S)
                chk(not faq or text(faq.group(1)) == " ".join(q["name"] + " " + q["acceptedAnswer"]["text"] for q in n["mainEntity"]), f"{f}: 자주 묻는 질문의 답이 검색엔진용 정보에서 빠지거나 다름 (sync.py를 실행하세요)")
                for q in n["mainEntity"]: chk(q["name"] in body and q["acceptedAnswer"]["text"] in body, f"{f}: 자주 묻는 질문이 화면과 다름 ({q['name'][:24]})")
            if n["@type"] == "Article":
                chk(n["headline"] == text(re.search(r"<h1>(.*?)</h1>", s).group(1)), f"{f}: JSON-LD 제목이 화면과 다름"); chk(n["dateModified"] >= n["datePublished"], f"{f}: 수정일이 발행일보다 앞섬")

lst = re.findall(r'<a href="/notes/([\w-]+)/" class="note-card">', rd("notes/index.html")); have = [f.split("/")[1] for f in arts]
chk(sorted(lst) == sorted(have), f"글 목록과 글 폴더가 다름: {sorted(set(lst) ^ set(have))}")
told = set()  # '함께 읽으면 좋은 글'에 나온 글
for f in arts:
    m = re.search(r'<section class="section-block notes-related">.*?</section>', rd(f), re.S)
    r = re.findall(r'href="/notes/([\w-]+)/"', m.group(0)) if m else []; me = f.split("/")[1]
    chk(r and me not in r and len(set(r)) == len(r), f"{f}: '함께 읽으면 좋은 글'이 비었거나, 겹치거나, 자기 글을 가리킴"); told |= set(r)
for x in sorted(set(have) - told): bad.append(f"notes/{x}/index.html: 다른 글의 '함께 읽으면 좋은 글'에 한 번도 나오지 않음")
q = rd("questions/index.html")
for f in arts:
    b = re.search(r'<section class="note-faq" id="faq">.*?</section>', rd(f), re.S).group(0); ids = re.findall(r'<h3 id="(q\d+)">', b); x = f.split("/")[1]
    chk(ids and len(set(ids)) == b.count("<h3"), f"{f}: 질문의 위치 이름이 빠졌거나 겹침 (sync.py를 실행하세요)")
    chk(ids == re.findall(rf'href="/notes/{x}/#(q\d+)"', q), f"questions/index.html: 글의 질문과 다름, {x} (sync.py를 실행하세요)")
for f in sorted(glob.glob("programs/*/index.html")):
    ids = re.findall(r'<h3 id="(q\d+)">', rd(f)); chk(ids and ids == re.findall(rf'href="/{f[:-len("index.html")]}#(q\d+)"', q), f"questions/index.html: 프로그램 안내의 질문과 다름, {f} (sync.py를 실행하세요)")
mv = rd("moves/index.html")
for m in re.findall(r'<article class="move" id="[\w-]+">.*?</article>', mv, re.S):
    x, i = re.search(r'href="/notes/([\w-]+)/#', m).group(1), re.search(r'<img src="([^"]+)".*?alt="([^"]*)"', m, re.S)
    b = rd(f"notes/{x}/index.html"); chk(i.group(1) in b and f'alt="{i.group(2)}"' in b, f"moves/index.html: 그림이나 대체 글이 글과 다름, {i.group(1).split('/')[-1]} ({x})")
for name, pat in (("rss.xml", r"<link>https://www\.somaflow\.kr/notes/([\w-]+)/</link>"), ("sitemap.xml", r"<loc>https://www\.somaflow\.kr/notes/([\w-]+)/</loc>"), ("llms.txt", r"\(https://www\.somaflow\.kr/notes/([\w-]+)/\)")):
    got = re.findall(pat, rd(name)); chk(sorted(got) == sorted(have), f"{name}에 빠졌거나 겹친 글: {sorted(set(got) ^ set(have)) or '겹침'}")
for x in ("rss.xml", "sitemap.xml"):
    try: ET.parse(x)
    except ET.ParseError as e: bad.append(f"{x}: 형식 오류 {e}")
chk(not re.search(r'(?:src|href)="/|srcset=', rd("rss.xml")), "rss.xml: 그림과 링크는 https://로 시작해야 함")
for u in set(re.findall(r"<image:loc>" + re.escape(SITE) + r"/([^<]+)</image:loc>", rd("sitemap.xml"))): chk(os.path.exists(u.split("?")[0]), f"sitemap.xml: 없는 그림 {u}")

# 여러 곳에 적힌 사실. 바꿀 때는 README의 '내용을 바꿀 때'를 참고해 모두 바꾸고, 여기도 함께 고친다
FACTS = {"index.html": ["99,000원", "890,000원", "1,680,000원", "10:00 ~ 22:00", "10:00 ~ 13:00", "백범로20길 24-5"], "programs/index.html": ["99,000원", "890,000원", "1,680,000원", '"price": "99000"'],
         "location/index.html": ["10:00 ~ 22:00", "10:00 ~ 13:00", "백범로20길 24-5", "010-5714-9512"], "llms.txt": ["99,000원", "890,000원", "1,680,000원", "10:00~22:00", "10:00~13:00", "010-5714-9512"]}
for f in glob.glob("programs/*/index.html"): FACTS[f] = ["99,000원", "890,000원", "1,680,000원", "10:00 ~ 22:00", "10:00 ~ 13:00", '"price": "99000"']
for f, xs in FACTS.items():
    s = rd(f)
    for x in xs: chk(x in s, f"{f}: '{x}'이(가) 없음. 바뀐 값이라면 다른 곳도 함께 바꾸세요")
# 구조화 데이터의 매장 정보는 어느 쪽에서나 홈과 같아야 한다
for k in ("telephone", "priceRange", "streetAddress", "postalCode"):
    pat = rf'"{k}": "([^"]+)"'; base = set(re.findall(pat, rd("index.html")))
    for f in files:
        if '"ExerciseGym"' in rd(f): chk(set(re.findall(pat, rd(f))) == base, f"{f}: 구조화 데이터의 {k}이(가) 홈과 다르거나 없음")

sys.dont_write_bytecode = True; import font  # tools/font.py
new = sorted(c for c in font.used_chars() - font.covered() if 0xAC00 <= c <= 0xD7A3)
if new: print(f"알림: 글꼴 파일에 없는 글자 {len(new)}자({''.join(map(chr, new[:20]))}). 화면에는 나오지만 python3 tools/font.py를 실행하면 더 빨리 뜹니다")
for f in files: chk(re.search(r'<link rel="preload" href="/fonts/sans-[0-9a-f]{8}\.woff2"', rd(f)), f"{f}: 글꼴을 미리 부르는 줄이 없음 (python3 tools/font.py)")
print(f"{len(files)}쪽 점검, 문제 {len(bad)}건")
for b in bad: print("  -", b)
sys.exit(1 if bad else 0)
