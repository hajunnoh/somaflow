# 홈페이지 관리 도구

홈페이지에는 올라가지 않는 폴더입니다(`.vercelignore`). 화면에 보이는 글(HTML)이 원본이고, 나머지는 도구가 거기에 맞춥니다.

## 글을 고친 뒤

```bash
python3 tools/sync.py    # 글의 순서, 검색엔진용 정보, 카드, 질문 목록, RSS, llms.txt, 사이트맵 맞추기
python3 tools/check.py   # 태그, 링크, 그림, 검색엔진용 정보, 수업료·운영시간 점검
```

`check.py`가 "문제 0건"이면 올려도 됩니다. main에 올리면 Vercel이 홈페이지에 반영하고, GitHub Actions의 "검색엔진에 새 글 알리기"가 바뀐 주소를 네이버와 빙에 알립니다.

홈(`index.html`) 머리글에 있는 `google-site-verification`과 `naver-site-verification` 두 줄은 지우지 않습니다. 구글과 네이버가 홈페이지의 주인을 확인하는 표시입니다.

## 새 글을 쓸 때

1. 비슷한 글의 폴더를 복사해 `notes/새-주소/index.html`로 만듭니다. 주소는 영어 소문자와 붙임표로 짓습니다.
2. 파일 안의 예전 주소를 모두 새 주소로 바꾸고, 제목·설명·본문·자주 묻는 질문·참고 자료를 새로 씁니다.
3. 발행 시각을 두 곳에서 바꿉니다: `article:published_time`과 JSON-LD의 `datePublished`.
4. 공유 이미지(`public/images/share-새-주소.jpg`, 1200×630)를 넣습니다.
5. `notes/index.html`의 알맞은 묶음에 카드를 하나 더합니다. 카드의 순서가 글의 순서입니다.
6. 비슷한 주제의 글 한두 편에서 '함께 읽으면 좋은 글' 카드를 새 글로 바꿉니다. 그래야 다른 글을 읽던 분이 새 글을 만납니다.
7. 위의 두 도구를 차례로 실행합니다.

## 질문으로 찾기 (`/questions/`)

글마다 있는 "자주 묻는 질문"을 `sync.py`가 모아 만드는 쪽입니다. 목록은 손으로 고치지 않습니다.

- 질문과 답은 글에서 고칩니다. 목록에는 답의 첫 문장이 보이므로, 첫 문장이 질문에 바로 답하게 씁니다.
- 질문은 따로 떼어 읽어도 무엇을 묻는지 알 수 있게 씁니다("몇 시간을 자야 하나요?"보다 "하루에 몇 시간을 자야 하나요?").
- 질문 앞의 `id="q1"`은 그 질문의 주소(`/notes/글-주소/#q1`)입니다. 새 질문에는 `sync.py`가 붙여 주며, 이미 붙은 것은 바꾸지 않습니다.
- `/questions/?q=무릎`처럼 주소에 찾는 말을 넣어 보낼 수 있습니다.

## 그림 보고 따라 하는 운동 (`/moves/`)

글에 있는 운동 그림을 몸의 자리대로 모은 쪽입니다. 짧은 설명은 이 쪽에 직접 적혀 있습니다.

- 글의 그림을 새 파일로 바꾸거나 대체 글(alt)을 고치면 이 쪽의 같은 그림도 함께 고칩니다. 다르면 `check.py`가 알려 줍니다.
- 그림을 더할 때는 `<article class="move">` 묶음 하나를 복사해 고칩니다. "그림 22장" 같은 숫자는 `sync.py`가 맞춥니다.
- 하는 횟수와 넘어가는 기준은 글에 적힌 것과 똑같이 씁니다.

## 그림을 고칠 때 (`tools/draw/`)

글 속의 그림은 모두 코드로 그렸습니다. 글자와 숫자, 자세를 고쳐 다시 그릴 수 있습니다.

```bash
cd tools/draw
pip install pillow numpy && npm install playwright pretendard && npx playwright install chromium   # 처음 한 번
python3 build.py                # 그림 이름 목록
python3 build.py knee           # out/에 PC용, 휴대폰용, 공유용으로 그리기
python3 put.py knee             # public/images/에 저장
```

- `python3 put.py`를 이름 없이 실행하면 어느 글의 어느 그림인지 볼 수 있습니다.
- 이미 올린 그림을 바꿀 때는 파일 이름을 새로 짓거나 주소 끝의 `?v=` 숫자를 올립니다. 방문자 화면에 이전 그림이 일주일까지 남기 때문입니다.
- 사람의 자세는 `people.py`, 나무와 산과 글자 카드는 `art.py`, 장면은 `jobs1.py`~`jobs8.py`, 6호선 숲 지도는 `forest_map.py`, 글 목록의 몸 그림은 `bodymap.py`에 있습니다.
