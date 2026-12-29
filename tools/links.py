#!/usr/bin/env python3
"""참고 자료 링크가 아직 그 글로 열리는지 봅니다. 인터넷이 필요하고 30초쯤 걸립니다.

사용: python3 tools/links.py

건강 포털은 글을 고치면 번호를 새로 붙이고, 예전 주소는 첫 화면으로 돌려보냅니다.
눌러 보기 전에는 모르기 때문에 한 달에 한 번쯤 돌려 봅니다.
논문 사이트(PubMed, Springer, Wiley 등)는 자동 접속을 막아 "직접 확인"으로 나옵니다.
질병관리청 글의 새 번호는 포털의 건강정보 목록에서 제목으로 찾습니다."""
import glob, html, os, re, subprocess
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import unquote, urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.4 Safari/605.1.15"
SKIP = re.compile(r"//([\w-]+\.)*(somaflow\.kr|naver\.com|instagram\.com|jsdelivr\.net)(/|$)")


def look(url, again=True):
    r = subprocess.run(["curl", "-sL", "--connect-timeout", "8", "-m", "20", "-o", os.devnull, "-A", UA, "-w", "%{http_code} %{url_effective}", url],
                       capture_output=True, text=True).stdout
    code, _, end = r.partition(" ")
    a, b = urlparse(url), urlparse(end)
    front = len(a.path.strip("/")) > 8 and len(b.path.strip("/")) < len(a.path.strip("/")) / 2
    if front and any(x in unquote(b.query) for x in ("소마플로우", "삼부골든타워")):  # 지도 길찾기는 도착지가 우리 매장이나 주차장이면 맞게 열린 것
        front = False
    if front and code == "200":
        return "첫 화면으로 감"
    if code in ("000", "") and again:  # 잠깐 끊긴 것일 수 있어 한 번 더 본다
        return look(url, False)
    if code in ("404", "410", "000", ""):
        return "열리지 않음"
    return "" if code == "200" else "직접 확인"


def main():
    where = {}
    for f in sorted(glob.glob(ROOT + "**/index.html", recursive=True)):
        body = open(f, encoding="utf-8").read()
        for url, name in re.findall(r'<a href="(https?://[^"]+)"[^>]*>(.*?)</a>', body, re.S):
            if not SKIP.search(url):
                where.setdefault(html.unescape(url), (re.sub(r"<[^>]+>", "", name).strip(), os.path.relpath(f, ROOT)))
    with ThreadPoolExecutor(20) as pool:
        found = [(u, r) for u, r in zip(where, pool.map(look, where)) if r]
    bad = [x for x in found if x[1] != "직접 확인"]
    for url, why in bad:
        print(f"{why}: {where[url][0]}\n   {where[url][1]}\n   {url}")
    print(f"링크 {len(where)}개 중 고칠 것 {len(bad)}개, 자동으로 못 여는 논문 사이트 {len(found) - len(bad)}개")


if __name__ == "__main__":
    main()
