# Ohtt 홈페이지 (www.ohttne.com)

## 기획 (2026-09-19 개편)

레퍼런스: estherramon.com — 흰 바탕, 큰 세리프 제목, 아주 작은 그로테스크 메타, 번호 붙은 작업 인덱스,
스크롤하면 제목이 왼쪽 위로 줄어들며 고정되는 상세 페이지. 구조만 빌리고 Ohtt의 것으로 바꿨다.

| 레퍼런스 | Ohtt |
|---|---|
| 가운데 로고(나비 장식) | **눈 한 쌍** — 포인터를 따라오고, 깜빡이고, 누르면 놀란다. 첫 방문 땐 화면 가운데서 크게 나타났다가 상단으로 올라간다 |
| `[01] Chain Of Truth` + 수상 배지 | `[01] Siori` + **앱 아이콘·한글 이름·분류** 배지 (신작은 NEW) |
| 작업 상세: Brief / Problem / Solution / Roles | 앱 상세: 한 줄 소개 / The Problem / The Solution / Platforms / Get the app |
| 검은 영상 블록 + 크레딧 줄 | 앱 색 포스터(아이콘) + Released · Platform · Price, 아래로 스크린샷 3열 |
| 상세 끝의 회색 인덱스 | 같음 — 현재 앱만 검정, 나머지는 회색 |
| 좌하단 SNS · 우하단 ©연도 | Instagram(@ohtt_anyway) · Mail · Privacy / ©2026 |

추가한 것: 홈 인덱스에 마우스를 올리면 목록 오른쪽에서 스크린샷 미리보기가 커서를 따라온다(터치 기기 제외),
About 포스터는 큰 눈, 다크 모드, 960px 미만은 고정 안무 없이 위에서 아래로 흐르는 레이아웃.

## 구조

    /                  앱 인덱스 (홈)
    /siori/ /forband/ /photodesk/ /nemong/ /threes/ /croffle/   앱 상세
    /siori/tour/       옛 시오리 스크롤리텔링 랜딩 (시오리 상세의 "기능 둘러보기")
    /siori/get/        스토어 갈림길 — iOS는 App Store, 안드로이드는 Google Play로 자동 이동, 인앱·PC는 버튼 (손으로 관리, noindex)
    /nemong/get/<이름>/ 네몽 받기 링크 — 시오리 갈림길 + 링크별 세기(크리에이터마다 하나). _build/nemong_get.txt 에 이름 → nemong_get.py 로 굽기, 숫자는 nemong.ohttne.com/links
    /nemong/card-news-app/ · /nemong/make-card-news/ · /nemong/carousel-size/
                       네몽 안내 글(검색·AI 답변용, 2026-12-16) — 글·질문답은 _build/nemong_tips.py, build.py 가 같이 굽는다
    /llms.txt          AI 가 읽는 요약(nemong_tips.llms)
    /c48f61ff7dcd3a365c55608330cf4604.txt   IndexNow 열쇠(Bing·네이버에 새 주소 알리기) — 지우지 말 것
    /about/            소개 · 연락
    /privacy/          앱별 처리방침 고르기 (바닥글·About 의 Privacy 가 여기로, build.py APPS 의 privacy 주소)
    /privacy.html      시오리 처리방침, 그대로 (App Store · Play Console이 참조)
    /sitemap.xml · /robots.txt   build.py가 같이 굽는다 (구글 서치 콘솔에 sitemap.xml 제출)
    /app-ads.txt       AdMob 광고 인증(게시자 pub-7463621618274722, 모든 앱 공용 — 스토어 등록정보의 웹사이트 도메인 루트에 있어야 한다)
    /forband/app-store/ 그대로 (인앱 브라우저 탈출 리다이렉트)
    /bside/            SIDE B — 1인 개발자 모임 소개 + 신청 폼 (손으로 관리, 아래 참고)
    _bside-api/        신청 폼이 호출하는 Cloudflare Worker (배포 안 됨, wrangler로 따로 올린다)
    _drafts/mac-desktop.html   9/16의 맥 바탕화면 버전 보관본 (배포 안 됨)

## 고치는 법

페이지 HTML은 손으로 고치지 않는다. `_build/build.py`의 `APPS`·문구를 고치고 다시 굽는다.

    python3 _build/build.py          # 페이지
    python3 _build/build.py --og     # + og.png · 파비콘

앱 상세 페이지 `<head>`에는 Safari 스마트 앱 배너(`apple-itunes-app`)와 구조화 데이터(schema.org `MobileApplication`)가 들어간다.
평점은 굽는 순간 iTunes lookup API(한국)에서 가져오고, 인터넷이 없으면 평점 없이 굽는다.

모양은 `assets/site.css`, 움직임은 `assets/site.js`.

## SIDE B (/bside/)

1인 개발자 모임 신청 페이지. 별도 브랜드라 Ohtt 뼈대를 쓰지 않고 `bside/index.html`·`bside.css`·`bside.js`를 손으로 관리한다
(build.py는 홈의 `SIDE B` 버튼만 만든다). 공유 카드·파비콘은 `python3 _build/bside_og.py`.

흐름: 소개 → [같이 해볼래요?] → 같은 페이지에서 폼이 펼쳐짐(`#apply`) → 질문 10개 → [신청하기] → 완료 화면.
폼은 `https://bside-apply.ohttangent.workers.dev/apply`(POST JSON)로 보내고, Worker가 검증한 뒤 메일로 전달한다.

Worker(`_bside-api/`): `cd _bside-api && npx wrangler deploy` (wrangler 로그인 필요). 자세한 건 `_bside-api/README.md`.

### 모집 마감 / 재개

세 군데를 같이 바꾼다. 2026-09-30 마감 상태.

1. `bside/index.html` — `<body class="closed">`, 버튼 두 개는 `class="cta off" disabled` + `모집 마감`, 04 제목·문구를 마감 안내로 (재개하면 원래 문구 `같이 해볼래요?`·`신청하기`·`data-open`으로 되돌린다)
2. `_build/build.py` — `BSIDE_CLOSED` → 홈 알약이 회색 `모집 마감`. 다시 굽기
3. `_bside-api/wrangler.toml` — `CLOSED = "1"` 이면 Worker가 410으로 거절. `npx wrangler deploy`
