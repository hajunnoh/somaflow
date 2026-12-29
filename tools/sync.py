#!/usr/bin/env python3
"""글을 고치거나 새로 쓴 뒤, 함께 바뀌어야 하는 곳을 화면의 글(HTML)에 맞춥니다.

    python3 tools/sync.py

맞추는 곳
  - 글마다 있는 '이 글의 순서'
  - 검색엔진용 정보 (og 태그, JSON-LD, 수정한 시각)와 화면에 보이는 쓴 날·고친 날
  - 글 목록과 '함께 읽으면 좋은 글' 카드의 제목, 부위 이름, 설명
  - 질문마다 붙는 위치 이름(q1, q2 …, 이용 안내는 g1, g2 …)과 그 질문을 모은 questions/index.html
  - 줄 끝에서 조사만 떨어지지 않게 묶는 표시(<span class="nb">). 손으로 넣지 않아도 됩니다
  - rss.xml, llms.txt, sitemap.xml

글의 순서와 묶음, 카드의 부위 이름과 설명은 notes/index.html이 원본입니다.
여러 번 실행해도 결과는 같습니다. 수정한 시각은 본문이 마지막 커밋과 다를 때만 새로 적습니다.
"""
import html, json, os, re, subprocess
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
SITE = "https://www.somaflow.kr"
KST = timezone(timedelta(hours=9))
def now(): return datetime.now(KST).replace(microsecond=0)
def rd(p): return open(ROOT + p, encoding="utf-8").read()
def wr(p, s):
    with open(ROOT + p, "w", encoding="utf-8", newline="") as f: f.write(s)
def head(p, ref="HEAD"):
    r = subprocess.run(["git", "-C", ROOT, "show", f"{ref}:{p}"], capture_output=True)
    return r.stdout.decode("utf-8") if r.returncode == 0 else None
def text(h): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip()
LD = re.compile(r'(<script type="application/ld\+json">\n)(.*?)(\n  </script>)', re.S)
def ld_get(s): return json.loads(LD.search(s).group(2))
def ld_set(s, d):
    out = json.dumps(d, ensure_ascii=False, indent=1)
    return LD.sub(lambda m: m.group(1) + out + m.group(3), s, count=1)
def node(d, *t): return next((g for g in d["@graph"] if g["@type"] in t), None)
PAGES = ["index.html", "about/index.html", "method/index.html", "coach/index.html", "programs/index.html",
         "programs/rehab/index.html", "programs/posture/index.html", "programs/senior/index.html", "programs/running-hiking/index.html", "studio/index.html",
         "guide/index.html", "location/index.html", "contact/index.html", "notes/index.html", "questions/index.html", "moves/index.html", "privacy/index.html"]
def slugs():
    """글 목록의 순서가 원본이다"""
    return re.findall(r'<a href="/notes/([\w-]+)/" class="note-card">', rd("notes/index.html"))
def arts(): return [f"notes/{x}/index.html" for x in slugs()]
def allhtml(): return PAGES + arts() + ["404.html"]
RE_H1 = re.compile(r"<h1>(.*?)</h1>")
RE_SUM = re.compile(r'(<p><strong>먼저 요약하면</strong></p>\n      <ul>\n)(.*?)(      </ul>\n    </div>)', re.S)
RE_BODY = re.compile(r'(<div class="note-body">\n)(.*?)(\n      <section class="note-faq" id="faq">)', re.S)
RE_FAQ = re.compile(r'(<section class="note-faq" id="faq">\n        <h2>자주 묻는 질문</h2>\n)(.*?)(      </section>\n)', re.S)
RE_SRC = re.compile(r'        <section class="note-sources".*?        </section>\n', re.S)
RE_QA = re.compile(r'<h3(?: id="(q\d+)")?>(.*?)</h3>\n        <p>(.*?)</p>(?=\s*(?:<h3|\Z))', re.S)   # 답은 여러 문단이어도 된다
def qa(s): return RE_QA.findall(RE_FAQ.search(s).group(2))   # (위치 이름, 질문, 답)
def title_of(s): return re.search(r"<title>(.*?)</title>", s).group(1)
def desc_of(s): return re.search(r'<meta name="description" content="(.*?)">', s).group(1)

# 닫는 괄호나 따옴표, % 뒤에 붙은 조사가 다음 줄로 혼자 떨어지지 않게 앞말과 묶는다: <span class="nb">2019)에서</span>
NB = re.compile(r'<span class="nb">(.*?)</span>', re.S)
JOSA = re.compile(r"[^\s<>]*[)\]’”%][가-힣][^\s<>]*")
SKIP = re.compile(r'(<!--.*?-->|<(script|style|svg|textarea|select|button|h1|h2)\b.*?</\2>|<a [^>]*class="note-card">.*?</a>|<span class="nb">.*?</span>|<[^>]+>)', re.S)
def bind(m):
    w = m.group(0); i = w.find("(")
    if len(w) > 10 and 0 < i < w.find(")"): return f'{w[:i]}<span class="nb">{w[i:]}</span>'   # 긴 이름은 괄호부터만
    return f'<span class="nb">{w}</span>'
def keep(s):
    m = re.search(r"<main.*?</main>", s, re.S)
    if not m: return s
    b = NB.sub(lambda k: k.group(1) if JOSA.fullmatch(k.group(1)) else k.group(0), m.group(0))
    out = ""; at = 0
    for t in SKIP.finditer(b): out += JOSA.sub(bind, b[at:t.start()]) + t.group(0); at = t.end()
    return s[:m.start()] + out + JOSA.sub(bind, b[at:]) + s[m.end():]


# 1. 글마다 '이 글의 순서'. 제목(h2)이 원본이다
def make_toc(p):
    s = rd(p)
    s = re.sub(r'\n    <details class="note-toc">.*?</details>', "", s, flags=re.S)
    a = s.index('<div class="note-body">')
    b = s.index("<h2>참고 자료</h2>", a) if "<h2>참고 자료</h2>" in s else s.index("</article>", a)
    body = re.sub(r'<h2 id="s\d+">', "<h2>", s[a:b]); items = []; k = 0
    def num(m):
        nonlocal k
        if m.group(2) == "자주 묻는 질문":
            assert 'id="faq"' in body, p
            items.append(("faq", m.group(2))); return m.group(0)
        k += 1
        if m.group(1): items.append((m.group(1), m.group(2))); return m.group(0)
        items.append((f"s{k}", m.group(2))); return f'<h2 id="s{k}">{m.group(2)}</h2>'
    body = re.sub(r'<h2(?: id="([^"]+)")?>(.*?)</h2>', num, body)
    names = [t for _, t in items]
    if "자주 묻는 질문" in names: items.pop(names.index("자주 묻는 질문") - 1)   # 바로 앞의 스튜디오 안내 문단은 순서에서 뺀다
    lis = "".join(f'        <li><a href="#{i}">{re.sub("<[^>]+>", "", t)}</a></li>\n' for i, t in items)
    s = s[:a] + body + s[b:]
    m = re.search(r'    <div class="note-summary">.*?\n    </div>', s, re.S); assert m, p
    toc = f'\n    <details class="note-toc">\n      <summary>이 글의 순서</summary>\n      <ol>\n{lis}      </ol>\n    </details>'
    wr(p, s[:m.end()] + toc + s[m.end():])

# 질문마다 위치 이름. 한번 붙은 이름은 질문의 순서가 바뀌어도 그대로 둔다 (밖에서 이어 둔 주소가 끊기지 않게)
def name_questions(p):
    s = rd(p); m = RE_FAQ.search(s); assert m, p
    n = max([int(x) for x in re.findall(r'<h3 id="q(\d+)">', m.group(2))] or [0])
    def f(_):
        nonlocal n
        n += 1; return f'<h3 id="q{n}">'
    b = re.sub(r"<h3>", f, m.group(2))
    if b != m.group(2): wr(p, s[:m.start(2)] + b + s[m.end(2):])

for p in arts(): make_toc(p); name_questions(p)
SERVICE = [p for p in PAGES if p.startswith("programs/") and p.count("/") == 2]   # 재활 PT처럼 프로그램 아래에 있는 안내 쪽
for p in SERVICE: name_questions(p)
SERVICE_NAME = {"rehab": "재활 PT", "posture": "체형교정 PT", "senior": "시니어 PT", "running-hiking": "러닝 · 등산 PT"}   # 새 안내 쪽을 만들면 여기에도 이름을 적는다

# 이용 안내의 질문에도 같은 방식으로 이름을 붙인다 (g1, g2 …)
RE_GQ = re.compile(r'<h3 class="faq-heading"(?: id="(g\d+)")?><button class="faq-question" type="button">\s*<span>(.*?)</span>.*?<div class="faq-answer">\s*(.*?)\s*</div>', re.S)
def name_guide():
    s = rd("guide/index.html"); n = max([int(x) for x in re.findall(r'<h3 class="faq-heading" id="g(\d+)">', s)] or [0])
    def f(_):
        nonlocal n
        n += 1; return f'<h3 class="faq-heading" id="g{n}">'
    wr("guide/index.html", re.sub(r'<h3 class="faq-heading">', f, s))
name_guide()

# 2. 카드, 검색엔진용 정보, RSS, llms.txt, 사이트맵
NOW = now(); TODAY = NOW.strftime("%Y-%m-%d")
SL = slugs()
IDX = rd("notes/index.html")
CARD = {}
for m in re.finditer(r'<a href="/notes/([\w-]+)/" class="note-card">\s*<span class="entry-card-tag">([^<]*)</span>\s*<h[23] class="note-card-title">(.*?)</h[23]>\s*<p class="entry-card-desc">(.*?)</p>', IDX, re.S):
    CARD[m.group(1)] = (m.group(2), m.group(4))
assert list(CARD) == SL, "카드 형식"
H1 = {x: RE_H1.search(rd(f"notes/{x}/index.html")).group(1) for x in SL}

def core(s):
    """화면에 보이는 본문만. 머리글·바닥글·관련 글·날짜 줄은 뺀다"""
    m = re.search(r"<main.*?</main>", s, re.S); b = m.group(0) if m else s
    b = re.sub(r'<section class="section-block notes-related">.*?</section>', "", b, flags=re.S)
    b = re.sub(r'<p class="note-meta">.*?</p>', "", b)
    b = re.sub(r'<h3 id="q\d+">', "<h3>", b); b = re.sub(r' aria-label="[^"]*"', "", b)
    b = NB.sub(r"\1", b)  # 줄이 갈라지지 않게 묶은 표시는 내용이 아니다
    return re.sub(r"\s+", " ", b)

def day(d, year=True):
    y, m, x = d[:10].split("-"); return (f"{y}년 " if year else "") + f"{int(m)}월 {int(x)}일"

def cards(s):
    for x in SL:
        tag, desc = CARD[x]
        pat = re.compile(r'(<a href="/notes/' + x + r'/" class="note-card">\s*<span class="entry-card-tag">)[^<]*(</span>\s*<(h[23]) class="note-card-title">).*?(</\3>\s*<p class="entry-card-desc">).*?(</p>)', re.S)
        s = pat.sub(lambda m: m.group(1) + tag + m.group(2) + H1[x] + m.group(4) + desc + m.group(5), s)
    return s

def rss_body(s):
    s = NB.sub(r"\1", s)
    out = "<ul>" + "".join(re.findall(r"<li>.*?</li>", RE_SUM.search(s).group(2), re.S)) + "</ul>\n"
    pic = lambda m: '<p><img src="' + m.group(1) + '" alt="' + m.group(2) + '"></p>\n'
    IMG = re.compile(r'<img\s[^>]*?src="([^"]*)"[^>]*?alt="([^"]*)"[^>]*>')
    b = RE_BODY.search(s).group(2)
    def fig(m):
        c = re.search(r"<figcaption>(.*?)</figcaption>", m.group(0), re.S)
        return IMG.sub(pic, IMG.search(m.group(0)).group(0)) + (f"<p>{c.group(1).strip()}</p>\n" if c else "")
    b = re.sub(r"<figure.*?</figure>\n?", fig, b, flags=re.S)
    hero = re.search(r'<img\s[^>]*class="note-photo"[^>]*>', s)
    if hero: out = IMG.sub(pic, hero.group(0)) + out
    b = re.sub(r"</?(?:aside|div|nav|section)[^>]*>\n?", "", b)
    b = re.sub(r' (?:class|id)="[^"]*"', "", b)
    b = re.sub(r"\n{2,}", "\n", b.strip("\n"))
    out += b + "\n<h2>자주 묻는 질문</h2>" + "".join(f"<h3>{q}</h3><p>{a}</p>" for _, q, a in qa(s))
    return out.replace('href="/', f'href="{SITE}/').replace('src="/', f'src="{SITE}/')

# 질문으로 찾기: 글 목록의 묶음 순서대로, 질문과 답의 첫 문장을 모은다
GROUPS = [(m.group(1), m.group(2), re.findall(r'<a href="/notes/([\w-]+)/" class="note-card">', m.group(3)))
          for m in re.finditer(r'<section class="notes-group" id="([\w-]+)"[^>]*>\s*<h2[^>]*>(.*?)</h2>(.*?)\n      </section>', IDX, re.S)]
assert [x for g in GROUPS for x in g[2]] == SL, "글 목록의 묶음 형식"
def first(a):
    """답의 첫 문장. 짧으면 다음 문장까지"""
    out = ""
    for x in re.split(r"(?<=[.?!])\s+", text(a)):
        if len(out) >= 26 or (out and len(out + x) > 130): break
        out = (out + " " + x).strip()
    return html.escape(out, quote=False)
# 찾는 말과 글에 적힌 말이 다를 때 이어 준다. 오른쪽 말이 질문이나 답에 있으면 왼쪽 말로도 찾아진다
# 한 줄은 600바이트(한글 200자쯤) 안쪽으로 나눕니다. 더 길면 맥의 파이썬 3.9가 "Non-UTF-8 code" 오류를 내고 멈춥니다.
ALIKE = [
    ("다이어트 감량 비만 체중감량 살빼기", r"살(?:을|이) (?:더 )?(?:빼|빠)|체중 감량|체지방"), ("수면 불면증", r"밤잠|잠을 |잠이 |잠들|낮잠|몇 시간을 자"),
    ("식단 식사", r"끼니|단백질|음식"), ("당뇨 혈당", r"혈당|당뇨"), ("매트리스 침대 베개", r"매트리스|베개"),
    ("비용 가격 요금 수강료", r"수업료|1회 금액"), ("할인 이벤트 프로모션", r"5% 할인"), ("환불 위약금 취소", r"환불|위약금"), ("초보 헬린이 입문", r"완전히 처음|해 ?본 적이|이제 막 시작"),
    ("노인 시니어 어르신 부모님", r"60대|65세|70대|부모님|어르신|나이가 많아도|넘어지지 않으려면"), ("일자목 거북목", r"거북목"),
    ("근감소증 근손실", r"근감소|근육도 빠|근육을 지키|근육이 줄"), ("붓기 부기", r"붓|부었|부어|물이 찼"), ("추위 한파 겨울", r"겨울|영하 "),
    ("마라톤 조깅 러닝 달리기", r"러닝|달리기|달릴|조깅"), ("헬스 웨이트", r"근력 운동|헬스장"), ("스트레스 우울증 불안", r"걱정을 곱씹|우울"),
    ("MRI 엑스레이 영상", r"MRI|엑스레이|검사에서|골밀도 검사"), ("피티", r"PT"), ("임산부 산모 임신 출산", r"임신|출산"),
    ("어린이 청소년 학생", r"아이도|아이와|사춘기"), ("영업시간 휴무 토요일 일요일 공휴일 주말 몇시까지 오픈 마감 퇴근 저녁 야간 직장인", r"운영시간"), ("위치 주소 지하철 지도 약도 길찾기 마포역", r"공덕역에서도|걸어갈 수 있"),
    ("운동복 옷 샤워 탈의실 락커", r"탈의"), ("약 진통제", r"진통제|혈압약|당뇨병 약"),
    ("골프엘보 배드민턴 테니스", r"테니스엘보"), ("체형교정 자세교정", r"체형교정|골반 교정|라운드숄더"), ("굽은등 말린어깨 라운드숄더", r"라운드숄더|굽은 등"), ("회전근개 충돌증후군 어깨힘줄", r"회전근개|어깨충돌증후군"),
    ("고관절 엉덩관절 사타구니", r"고관절"), ("목디스크 경추디스크 팔저림", r"목디스크"), ("견갑골 어깨뼈 등통증", r"날개뼈"), ("허벅지뒤 뒷벅지", r"햄스트링"), ("갱년기 폐경 여성", r"갱년기|폐경"), ("홈트 맨몸운동", r"집에 덤벨이|의자에 앉아 하는"),
    ("담 결림 뭉침", r"뭉친|뭉칠|뻣뻣"), ("강아지 고양이", r"반려동물"), ("코어 복근", r"플랭크"),
    ("수족냉증 손저림 저림", r"저린|저림"), ("재발", r"그때뿐|돌아오"), ("카페인", r"커피"), ("트레드밀 헬스장", r"러닝머신과"),
    ("자가진단 테스트", r"테니스엘보면|손목 때문인가요"), ("유연성", r"햄스트링이 짧은|스트레칭이나 폼롤러|몸이 많이 뻣뻣"),
    ("피티샵 스튜디오 헬스장 차이", r"PT샵과"), ("스탠딩데스크 모션데스크", r"서서 일하는 책상"), ("냉수 얼음물 냉탕", r"찬물에 들어"), ("시간제한 공복", r"간헐적 단식"), ("체력검사 체력장 손목닥터", r"체력인증센터"), ("힙브릿지 브리지", r"브릿지"), ("휜다리 o다리 안짱다리", r"오다리"), ("걸음걸이 안짱걸음 발끝", r"팔자걸음"), ("엄지발가락 발가락변형 버선발", r"무지외반증"), ("종아리경련 근육경련 다리쥐 마그네슘", r"쥐가 나면"),
    ("시간 기록 코어 버티기", r"플랭크는 몇 초"), ("홈트 홈트레이닝 집", r"집에 덤벨|플랭크"), ("스윙 러시안스윙", r"케틀벨"), ("금지운동 피해야할운동 나쁜운동 안좋은운동 조심", r"하면 안 되는 운동"), ("수면자세 잠자는자세 자는자세", r"어떤 자세로 자면|자는 자세|어떻게 자면"), ("사이클 실내자전거 스피닝", r"자전거"), ("낫는기간 완치기간 치료기간 얼마나걸려", r"회복기간|재활 기간"), ("어깨뭉침 목뭉침 담", r"승모근"),
    ("골프엘보 팔꿈치통증", r"테니스엘보"), ("교통사고후유증 접촉사고 추돌", r"교통사고"), ("전방십자인대 후방십자인대 acl", r"십자인대"), ("복직근이개 산후 출산후", r"배 근육이 벌어"), ("식단표 식단관리 다이어트식단", r"PT 식단"), ("불면증 불면 잠안옴 수면", r"잠이 안 올 때"), ("열량 kcal 소모", r"칼로리"), ("옷 옷차림 장갑 바지", r"러닝 복장"), ("노인 어르신 고령 부모님", r"70대, 80대"), ("효과 효능 주의", r"맨발걷기 부작용"),
    ("무릎연골 연골파열 연골찢어짐", r"반월상연골판"), ("오리궁둥이 후방경사", r"전방경사|일자허리"), ("트레이너 선생님 강사 자격증", r"매번 같은 코치|담당 코치|트레이너 자격증"), ("여자 여성", r"생리|갱년기|출산|임신"),
]
# 질문에는 없지만 글에서 다루는 말. 이 말로 찾으면 그 글의 질문이 모두 나온다
EXTRA = {"exercise-after-injury-surgery": " 십자인대 골절 깁스 축구"}
def more(seen, full):
    """눈에 보이는 말(seen)에는 없지만 답까지 읽으면(full) 맞는 말"""
    seen = re.sub(r"\s+", "", seen).lower(); w = []
    for keys, pat in ALIKE:
        if re.search(pat, full): w += [k for k in keys.split() if k.lower() not in seen and k not in w]
    return f' data-more="{" ".join(w)}"' if w else ""
def qlist(url, q, about):
    return "".join(f'              <li{more(about + text(t) + first(a), text(t + " " + a))}><a href="{url}#{i}"><strong>{t}</strong> <span>{first(a)}</span></a></li>\n' for i, t, a in q)
def questions():
    out = ""; n = 0
    for g, name, xs in GROUPS:
        out += f'      <section class="notes-group q-group" id="{g}" aria-labelledby="{g}-title">\n        <h2 class="notes-group-title" id="{g}-title">{name}</h2>\n        <div class="q-topics">\n'
        if (g, name, xs) == GROUPS[-1]:  # 가격, 환불, 주차를 찾는 분께 소마플로우의 답이 먼저 보이게 이용 안내를 맨 앞에 둔다
            q = RE_GQ.findall(rd("guide/index.html")); n += len(q)
            out += f'          <details class="q-topic" data-words="이용 안내">\n            <summary><h3>이용 안내</h3><span>질문 {len(q)}개</span></summary>\n            <ul>\n{qlist("/guide/", q, "이용 안내")}            </ul>\n            <p class="q-more"><a href="/guide/">처음 오시는 분을 위한 이용 안내</a></p>\n          </details>\n'
        for x in xs:
            q = qa(rd(f"notes/{x}/index.html")); n += len(q)
            words = html.escape(text(H1[x] + " " + CARD[x][1]) + EXTRA.get(x, "")); lis = qlist(f"/notes/{x}/", q, CARD[x][0] + words)
            out += f'          <details class="q-topic" data-words="{words}">\n            <summary><h3>{CARD[x][0]}</h3><span>질문 {len(q)}개</span></summary>\n            <ul>\n{lis}            </ul>\n            <p class="q-more"><a href="/notes/{x}/">{H1[x]}</a></p>\n          </details>\n'
        if (g, name, xs) == GROUPS[-1]:
            for p in SERVICE:
                t = rd(p); q = qa(t); n += len(q); u = "/" + p[:-len("index.html")]; nm = SERVICE_NAME[p.split("/")[1]]; h1 = text(re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S).group(1)); words = html.escape(nm + " " + h1)
                out += f'          <details class="q-topic" data-words="{words}">\n            <summary><h3>{nm}</h3><span>질문 {len(q)}개</span></summary>\n            <ul>\n{qlist(u, q, words)}            </ul>\n            <p class="q-more"><a href="{u}">{h1}</a></p>\n          </details>\n'
        out += "        </div>\n      </section>\n"
    s = rd("questions/index.html")
    s = re.sub(r"(<!-- 질문 목록: tools/sync.py가 만듭니다 -->\n).*?(      <!-- 질문 목록 끝 -->)", lambda m: m.group(1) + out + m.group(2), s, flags=re.S)
    s = re.sub(r"질문 \d+가지", f"질문 {n}가지", s); s = re.sub(r"노트 \d+편", f"노트 {len(SL)}편", s)
    wr("questions/index.html", s)
questions()

# 그림 보고 따라 하는 운동: 그림을 더하거나 빼면 장수를 맞춘다
def moves():
    s = rd("moves/index.html"); n = s.count('<article class="move"')
    wr("moves/index.html", re.sub(r"그림 \d+장", f"그림 {n}장", s))
    t = rd("llms.txt"); wr("llms.txt", re.sub(r"운동 그림 \d+장", f"운동 그림 {n}장", t))
moves()

for p in allhtml():
    s0 = s = rd(p)
    t, d = title_of(s), (re.search(r'<meta name="description" content="(.*?)">', s) or [None, None])[1]
    s = re.sub(r'(<meta property="og:title" content=").*?(">)', lambda m: m.group(1) + t + m.group(2), s)
    if d is not None: s = re.sub(r'(<meta property="og:description" content=").*?(">)', lambda m: m.group(1) + d + m.group(2), s)
    s = keep(cards(s))
    if LD.search(s):
        g = ld_get(s)
        pg = node(g, "WebPage", "AboutPage", "ProfilePage", "ContactPage", "CollectionPage")
        if pg and d is not None: pg["name"], pg["description"] = html.unescape(t), html.unescape(d)
        if p == "notes/index.html":
            pg["mainEntity"] = {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/notes/{x}/", "name": text(H1[x])} for i, x in enumerate(SL)]}
        if p == "guide/index.html":
            node(g, "FAQPage")["mainEntity"] = [{"@type": "Question", "name": text(q), "acceptedAnswer": {"@type": "Answer", "text": text(z)}} for _, q, z in RE_GQ.findall(s)]
        if p in SERVICE:
            node(g, "FAQPage")["mainEntity"] = [{"@type": "Question", "name": text(q), "acceptedAnswer": {"@type": "Answer", "text": text(z)}} for _, q, z in qa(s)]
        a = node(g, "Article")
        if a:
            x = p.split("/")[1]; h1 = text(H1[x])
            s = re.sub(r'(<meta property="og:image:alt" content=").*?(">)', lambda m: m.group(1) + H1[x] + ", 소마플로우 움직임 노트" + m.group(2), s)
            a["headline"], a["description"] = h1, html.unescape(d)
            a["articleSection"] = CARD[x][0]
            urls = [html.unescape(u) for u in re.findall(r'<li><a href="(.*?)"', (RE_SRC.search(s) or [""])[0])]
            a.pop("citation", None)
            if urls: a["citation"] = urls
            node(g, "BreadcrumbList")["itemListElement"][2]["name"] = h1
            node(g, "FAQPage")["mainEntity"] = [{"@type": "Question", "name": text(q), "acceptedAnswer": {"@type": "Answer", "text": text(z)}} for _, q, z in qa(s)]
            o = head(p)
            if o is None or core(o) != core(s): a["dateModified"] = NOW.isoformat() if o is not None else a["datePublished"]
            mt = f'  <meta property="article:modified_time" content="{a["dateModified"]}">\n'
            s = re.sub(r'  <meta property="article:modified_time"[^>]*>\n', "", s)
            s = re.sub(r'(  <meta property="article:published_time"[^>]*>\n)', lambda m: m.group(1) + mt, s)
            # 화면의 날짜: 처음 쓴 날, 다른 날에 고쳤다면 고친 날도
            d0, d1 = a["datePublished"][:10], a["dateModified"][:10]
            seen = f'<time datetime="{d0}">{day(d0)}</time>' + (f' · <time datetime="{d1}">{day(d1, d1[:4] != d0[:4])} 고침</time>' if d1 != d0 else "")
            s = re.sub(r'(<p class="note-meta">글 <a href="/coach/">노하준</a> · ).*?(</p>)', lambda m: m.group(1) + seen + m.group(2), s)
        s = ld_set(s, g)
    if s != s0: wr(p, s)

# RSS: 발행일이 늦은 글부터
def pub(x): return datetime.fromisoformat(re.search(r'"datePublished": "(.*?)"', rd(f"notes/{x}/index.html")).group(1))
r = rd("rss.xml")
old_order = [m for m in re.findall(r"<link>https://www\.somaflow\.kr/notes/([\w-]+)/</link>", r)]
order = sorted([x for x in SL if x not in old_order], key=pub, reverse=True) + [x for x in old_order if x in SL]
order = sorted(order, key=lambda x: pub(x), reverse=True)
items = ""
for x in order:
    s = rd(f"notes/{x}/index.html")
    items += f"""  <item>
    <title>{H1[x]}</title>
    <link>{SITE}/notes/{x}/</link>
    <guid>{SITE}/notes/{x}/</guid>
    <category>{CARD[x][0]}</category>
    <description><![CDATA[{rss_body(s)}]]></description>
    <pubDate>{format_datetime(pub(x))}</pubDate>
  </item>
"""
r = re.sub(r"  <item>\n.*  </item>\n", lambda m: items, r, flags=re.S)
r = re.sub(r"(<link>https://www\.somaflow\.kr/notes/</link>\n  <description>).*?(</description>)", lambda m: m.group(1) + desc_of(rd("notes/index.html")) + m.group(2), r)
wr("rss.xml", r)

# llms.txt 글 목록
s = rd("llms.txt"); i = s.index("## 움직임 노트\n")
wr("llms.txt", s[:i] + "## 움직임 노트\n\n" + "".join(f"- [{text(H1[x])}]({SITE}/notes/{x}/): {text(CARD[x][1])}\n" for x in SL))

# 사이트맵: 바뀐 페이지만 날짜를 새로 적고, 화면의 사진을 함께 알려 준다
sm = rd("sitemap.xml"); last = dict(re.findall(r"<loc>(.*?)</loc>\s*<lastmod>(.*?)</lastmod>", sm))
out = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
for p in PAGES + arts():
    u = SITE + "/" + p[:-len("index.html")]; s = rd(p); o = head(p)
    lm = TODAY if (o is None or core(o) != core(s) or u not in last) else last[u]
    main = re.search(r"<main.*?</main>", s, re.S); main = main.group(0) if main else s
    imgs = []
    for src in re.findall(r'<img[^>]*?\ssrc="(/public/images/[^"]+)"', main):
        if src not in imgs: imgs.append(src)
    out += f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{lm}</lastmod>\n" + "".join(f"    <image:image><image:loc>{SITE}{i}</image:loc></image:image>\n" for i in imgs) + "  </url>\n"
wr("sitemap.xml", out + "</urlset>\n")
print("맞춤 완료", len(SL), "편", NOW.isoformat())
