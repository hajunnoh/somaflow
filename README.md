# 소마플로우 PT 스튜디오 (SOMAFLOW) 공식 홈페이지

**홈페이지: https://www.somaflow.kr**

서울 마포구 대흥역 근처의 1:1 예약제 PT 스튜디오입니다. 몸 상태와 움직임을 먼저 살피고, 첫 상담부터 모든 수업을 노하준 대표 코치가 1:1로 맡습니다. 병원과 운동 사이에서 다시 움직이는 법을 배우고, 그 몸을 산과 강 같은 자연에서 쓰도록 돕는 운동센터입니다.

- 주소: 서울 마포구 백범로20길 24-5, 4층 (6호선 대흥역 3번 출구 도보 3분)
- 운영시간: 평일 10:00~21:00, 토요일 10:00~15:00, 일요일·공휴일 휴무
- 수업료와 환불 기준: https://www.somaflow.kr/programs/
- 무료 체험·상담 신청: https://www.somaflow.kr/contact/

운영시간과 수업료는 홈페이지에 적힌 내용이 기준입니다.

---

## 폴더 구조

```
index.html                메인
about/ method/ coach/     브랜드 이야기 · 운동 철학 · 코치 소개
programs/ studio/         프로그램과 수업료 · 스튜디오 공간
guide/ location/ contact/ 이용 안내(FAQ) · 오시는 길 · 상담 신청
notes/                    움직임 노트 (글 목록과 글)
questions/                질문으로 찾기 (글마다 있는 질문을 모은 쪽, tools/sync.py가 만듦)
moves/                    그림 보고 따라 하는 운동 (글에 있는 운동 그림을 모은 쪽)
404.html                  없는 주소로 들어왔을 때 보이는 화면
css/style.css             전체 스타일
css/fonts.css, fonts/      글꼴 (홈페이지에서 쓰는 글자만 담은 파일, tools/font.py가 만듦)
js/main.js, js/icons.js   동작, 아이콘
google_apps_script.js     상담 신청 저장·알림용 구글 스크립트 (따로 배포)
sitemap.xml, rss.xml      검색엔진에 제출하는 페이지 목록과 새 글 목록
llms.txt                  AI가 읽기 쉬운 매장 정보 요약
vercel.json               배포·보안 설정
tools/                    글을 고친 뒤 쓰는 도구와 그림 원본 (홈페이지에는 올라가지 않음)
.github/workflows/        새 글 주소를 네이버와 빙에 알리는 자동 실행
```

## 내용을 바꿀 때

- **주소, 전화번호, 운영시간, 수업료, 수업 시간, 유효기간, 주차 안내**는 여러 곳에 들어 있습니다. 한 곳만 바꾸면 검색 결과마다 정보가 달라지므로, 먼저 어디에 있는지 찾아 모두 바꿉니다.

  ```bash
  grep -rln "99,000" --include="*.html" --include="llms.txt" .
  ```

- 수업료는 쉼표 없는 숫자(`"price": "99000"`)로도 `programs/index.html`의 검색엔진용 정보에 들어 있습니다.
- 글을 고치거나 새로 쓴 뒤에는 도구 두 개를 실행합니다. RSS, 사이트맵, 검색엔진용 정보가 글에 맞춰집니다. 새 글을 더하는 순서는 [tools/README.md](tools/README.md)에 있습니다.

  ```bash
  python3 tools/sync.py && python3 tools/check.py
  ```

- 글이 아닌 새 페이지를 만들면 `sitemap.xml`에도 추가합니다.
- 이 저장소는 공개되어 있습니다. 비밀번호, 토큰, 고객 정보는 올리지 않습니다.

## 내 컴퓨터에서 보기

페이지끼리 `/about/` 같은 주소로 연결되어 있어, 파일을 더블 클릭하지 말고 로컬 서버로 엽니다.

```bash
python3 -m http.server 4173
```

브라우저에서 `http://localhost:4173`으로 접속합니다.
