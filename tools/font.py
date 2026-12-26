#!/usr/bin/env python3
"""홈페이지에서 쓰는 글자만 담은 글꼴 파일을 만듭니다.

    pip install fonttools brotli
    python3 tools/font.py

글을 고치다가 처음 쓰는 글자가 생기면 tools/check.py가 알려 줍니다. 그때 한 번 실행하면 됩니다.
실행하지 않아도 화면은 깨지지 않습니다. 그 글자를 sans-more 파일에서 따로 받을 뿐입니다.

만드는 것
  - fonts/sans-*.woff2        홈페이지에서 쓰는 모든 글자 (굵기 400~700)
  - fonts/sans-more-*.woff2   나머지 한글. 상담 신청 칸에 적는 글처럼 필요할 때만 내려받습니다
  - fonts/serif-*.woff2, fonts/serif-italic-*.woff2   영문 장식 글자
  - css/fonts.css             위 파일을 부르는 안내
  - 모든 페이지의 fonts.css?v= 숫자와 글꼴을 미리 부르는 줄

원본: Pretendard v1.3.9, Cormorant Garamond (둘 다 SIL Open Font License 1.1, fonts 폴더에 전문이 있습니다)
Pretendard의 라이선스는 고친 글꼴에 원래 이름을 쓰지 못하게 하므로 'Somaflow Sans'로 이름을 바꿉니다.
"""
import glob, hashlib, html, os, re, sys, tempfile, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = "https://raw.githubusercontent.com/"
CORMORANT = RAW + "google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/cormorantgaramond/"
SOURCES = {  # 이름: (주소, sha256)
    "sans": (RAW + "orioncactus/pretendard/v1.3.9/packages/pretendard/dist/public/variable/PretendardVariable.ttf", "3090ccde0442bb347aa7685d9ba8b17436a60682df6e8f92a9a670de14056e22"),
    "serif": (CORMORANT + "CormorantGaramond%5Bwght%5D.ttf", "b20b7d9626dd956b2c5e558692ad328b1f19e3275e2782db4fa07670d83f35e0"),
    "serif-italic": (CORMORANT + "CormorantGaramond-Italic%5Bwght%5D.ttf", "0f48ea6abb2084537854f7174c470991a463b13036309e3b50a81511611c530d"),
}
# 아직 쓰지 않았지만 글을 고칠 때 나올 만한 글자. 미리 담아 두면 글꼴을 다시 만들 일이 줄어든다
LATER = "삭쇄쟁꿰뭅윙륭텨톰훌톤갤곗괄낱녕놔댐덮덴델돔딸떡뚫뜰렌롱룡륙륜맘맺맹멋멍멘묘뭐밸뱀뵙뷔빅빔빚뺨뻔뼘샌샘샵섹솜솥쇠쑥앤엠옅옥옳욱웃윈윌젤좀죄죽줌즉짙쫓찻챔첩첼촬춧캘캠컬컴컷켠콤쾌쿡쿨퀸큐킹탑탱텍텐템톱투툴팀팜팝팬펄펌펜폴픽핏핸햄혁혹훔훼흑흠흰"
LATIN = set(range(0x20, 0x7F)) | {0xB7, 0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D}


def used_chars():
    """모든 페이지와 js, css에 나오는 글자. 화면에 보이지 않는 설명 글도 함께 담는다."""
    files = glob.glob("**/index.html", recursive=True) + ["404.html"] + glob.glob("js/*.js")
    t = "".join(html.unescape(open(f, encoding="utf-8").read()) for f in files)
    t = re.sub(r' data-more="[^"]*"', "", t)  # 질문 찾기에만 쓰는 비슷한말
    t += "".join(re.findall(r"content: *['\"]([^'\"]*)", open("css/style.css", encoding="utf-8").read()))
    return {ord(c) for c in t + LATER if ord(c) >= 32} | set(range(0x20, 0x7F))


def ranges(us):
    """글자 번호 묶음을 css unicode-range 형식으로 바꾼다."""
    out, us = [], sorted(us)
    i = 0
    while i < len(us):
        j = i
        while j + 1 < len(us) and us[j + 1] == us[j] + 1: j += 1
        out.append(f"U+{us[i]:X}" + (f"-{us[j]:X}" if j > i else "")); i = j + 1
    return ",".join(out)


def covered():
    """지금 fonts.css의 첫 글꼴 파일(sans)에 들어 있는 글자. check.py가 쓴다."""
    m = re.search(r"fonts/sans-[0-9a-f]+\.woff2\).*?unicode-range:([^}]*)", open("css/fonts.css", encoding="utf-8").read())
    out = set()
    for r in (m.group(1).split(",") if m else []):
        a, _, z = r.strip()[2:].partition("-"); out |= set(range(int(a, 16), int(z or a, 16) + 1))
    return out


def main():
    try:
        from fontTools import subset
        from fontTools.ttLib import TTFont
        from fontTools.varLib import instancer
        import brotli  # noqa: F401  woff2로 압축할 때 필요하다
    except ImportError:
        sys.exit("먼저 설치해 주세요: pip install fonttools brotli")
    import logging; logging.getLogger("fontTools").setLevel(logging.ERROR)
    cache = os.path.join(tempfile.gettempdir(), "somaflow-fonts"); os.makedirs(cache, exist_ok=True)

    def source(name):
        url, sha = SOURCES[name]; p = os.path.join(cache, name + ".ttf")
        if not os.path.exists(p): urllib.request.urlretrieve(url, p)
        if hashlib.sha256(open(p, "rb").read()).hexdigest() != sha:
            os.remove(p); sys.exit(f"{name}: 내려받은 원본이 알던 파일과 다릅니다. 다시 실행해 주세요")
        return p

    def build(name, src, chars, weight, family=None):
        f = TTFont(source(src), recalcTimestamp=False); have = set(f.getBestCmap()) & set(chars)
        o = subset.Options(); o.hinting = False; o.notdef_outline = True; o.name_IDs = ["*"]
        o.layout_features = ["kern", "calt", "ccmp", "locl", "mark", "mkmk", "liga"]
        s = subset.Subsetter(o); s.populate(unicodes=have); s.subset(f)
        f = instancer.instantiateVariableFont(f, {"wght": weight})
        if family:
            for r in f["name"].names:
                if r.nameID in (1, 3, 4, 6, 16, 25): r.string = family.replace(" ", "") if r.nameID in (6, 25) else family
        f.flavor = "woff2"; tmp = os.path.join(cache, "out.woff2"); f.save(tmp)
        data = open(tmp, "rb").read(); path = f"fonts/{name}-{hashlib.sha256(data).hexdigest()[:8]}.woff2"
        for old in glob.glob(f"fonts/{name}-*.woff2"):
            if re.fullmatch(rf"fonts/{name}-[0-9a-f]{{8}}\.woff2", old) and old != path: os.remove(old)
        open(path, "wb").write(data); print(f"{path}  {len(have)}자  {len(data) / 1024:.0f}KB")
        return path, have

    os.makedirs("fonts", exist_ok=True)
    used = used_chars()
    hangul = {ord(bytes([a, b]).decode("euc_kr")) for a in range(0xB0, 0xC9) for b in range(0xA1, 0xFF)}  # 흔히 쓰는 한글 2,350자
    sans, a = build("sans", "sans", used, (400, 700), "Somaflow Sans")
    more, _ = build("sans-more", "sans", (hangul | set(range(0x3131, 0x3164))) - used, (400, 700), "Somaflow Sans")
    serif, c = build("serif", "serif", LATIN, 600)
    italic, d = build("serif-italic", "serif-italic", LATIN, 400)

    def face(family, path, weight, chars, style="normal"):
        return (f"@font-face{{font-family:'{family}';font-style:{style};font-weight:{weight};font-display:swap;"
                f"src:url(/{path}) format('woff2');unicode-range:{ranges(chars)}}}\n")
    css = open("css/fonts.css", encoding="utf-8").read()
    fallback = re.search(r"/\* 안드로이드에서.*?\}\n", css, re.S).group(0)
    new = ("/* tools/font.py가 만드는 파일입니다. 손으로 고치지 마세요.\n"
           "   Somaflow Sans는 Pretendard v1.3.9에서 이 홈페이지가 쓰는 글자만 담아 이름을 바꾼 글꼴입니다.\n"
           "   Pretendard, Cormorant Garamond: SIL Open Font License 1.1 (fonts 폴더의 OFL 파일) */\n\n" + fallback + "\n"
           + face("Somaflow Sans", more, "400 700", set(range(0x3131, 0x3164)) | set(range(0xAC00, 0xD7A4)))  # 겹치는 글자는 뒤에 적은 쪽이 먼저 쓰인다
           + face("Somaflow Sans", sans, "400 700", a)
           + face("Cormorant Garamond", serif, 600, c) + face("Cormorant Garamond", italic, 400, d, "italic"))
    pages = glob.glob("**/index.html", recursive=True) + ["404.html"]
    ver = max(int(v) for p in pages for v in re.findall(r"/css/fonts\.css\?v=(\d+)", open(p, encoding="utf-8").read()))
    if new != css: ver += 1; open("css/fonts.css", "w", encoding="utf-8").write(new)
    link = f'  <link rel="preload" href="/{sans}" as="font" type="font/woff2" crossorigin>\n  <link rel="stylesheet" href="/css/fonts.css?v={ver}">\n'
    for p in pages:
        s = open(p, encoding="utf-8").read()
        t = re.sub(r'(?:  <link rel="preload" href="/fonts/[^>]*>\n)?  <link rel="stylesheet" href="/css/fonts\.css\?v=\d+">\n', link, s)
        if t.count(link) != 1: sys.exit(f"{p}: fonts.css를 부르는 줄을 찾지 못했습니다")
        if t != s: open(p, "w", encoding="utf-8").write(t)
    print(f"css/fonts.css  {len(new) / 1024:.1f}KB  v={ver}")


if __name__ == "__main__":
    os.chdir(ROOT); main()
