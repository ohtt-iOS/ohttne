"""네몽 안내 글(/nemong/<이름>/) — 검색·AI 답변에 쓰이라고 만든 글 세 편(2026-12-16).

build.py 가 불러 같이 굽는다. HTML 을 손으로 고치지 않는다.
생김새는 nemong.ohttne.com/guide/ 와 같은 결(흰 바탕·먹색·하늘색), 글은 짧은 해요체.
- 질문에 대한 답을 맨 앞에 둔다(AI 가 그 문단을 그대로 인용한다).
- 화면에 보이는 질문·답과 구조화 데이터(FAQPage)는 같은 FAQ 목록에서 나온다.
- 우리가 만든 앱이라는 것을 글에 밝힌다. 다른 회사 앱 이름은 적지 않고 종류로만 견준다.
- 요금·기능 사실은 textbox 저장소 docs/정책.md 와 사용 가이드에서 — 바뀌면 여기와 nemong/llms 글도 고친다.
- 고치면 UPDATED 를 그날로.
"""
import html, json

SITE = "https://www.ohttne.com"
PUBLISHED = "2026-12-16"
UPDATED = "2026-12-16"
IMG = "/assets/nemong-tips/"
GUIDE = "https://nemong.ohttne.com/guide/"
MAC = "https://nemong.ohttne.com/mac/"
e = html.escape


def stores(code):
    """스토어 주소에 글 이름을 싣는다 — App Store Connect 캠페인, Play 유입 경로에서 글마다 센다."""
    return (f"https://apps.apple.com/kr/app/id6817196863?pt=128766441&ct=tips-{code}&mt=8",
            f"https://play.google.com/store/apps/details?id=com.ohtt.nemong&referrer=utm_source%3Dtips-{code}%26utm_medium%3Dweb%26utm_campaign%3Dtips")


# 네몽 소개 페이지(/nemong/)에 보이는 질문·답
APP_FAQ = [
    ("네몽은 어떤 앱인가요?",
     "네몽은 휴대폰에서 인스타그램 카드뉴스와 캐러셀을 만드는 앱이에요. 사진을 여러 장 고르면 한 장이 한 페이지가 되고, 글과 템플릿을 넣어 바로 저장할 수 있어요."),
    ("무료로 쓸 수 있나요?",
     "네. 글 넣기, 사진 편집, 저장과 공유는 무료예요. 저장한 이미지에 워터마크가 없어요. 템플릿 저장과 적용, 스티커 팩, 배경 지우기 같은 기능은 네몽 플러스에서 쓸 수 있고, 국내 요금은 월 3,300원 또는 연 27,000원이에요."),
    ("어떤 기기에서 쓸 수 있나요?",
     "아이폰과 아이패드(iOS·iPadOS 17 이상), 안드로이드(9 이상), 맥(macOS 14 이상)에서 쓸 수 있어요."),
    ("회원가입을 해야 하나요?",
     "아니요. 만들고 저장하는 데는 가입이 필요 없어요. 커뮤니티에서 템플릿을 저장하거나 올릴 때, 다른 기기에서 이어서 작업할 때만 로그인해요."),
    ("사진 편집도 되나요?",
     "네. 자르기, 밝기와 색 조정, 필터 22종, 사진 2~8장을 한 페이지에 나눠 넣기, 얼굴이나 번호판 흐리게 가리기를 할 수 있어요. 얼굴 보정 기능은 없어요."),
]

TIPS = [
    dict(
        slug="card-news-app",
        nav="앱 고르기",
        title="카드뉴스 만들기 앱 추천: 휴대폰으로 만들 때 고르는 법",
        h1="카드뉴스 만들기 앱,<br>어떤 걸 쓰면 될까요?",
        desc="휴대폰으로 인스타 카드뉴스를 만들 때 쓰는 앱을 세 종류로 나눠 비교했어요. 카드뉴스 전용 앱, 디자인 툴, 사진 편집 앱이 각각 언제 맞는지 정리했어요.",
        img=("hero.webp", "네몽 편집 화면. 사진 위에 제목을 넣은 카드뉴스 표지와 페이지 3개가 보인다"),
        answer="휴대폰에서 인스타 카드뉴스를 자주 만든다면 <b>카드뉴스 전용 앱</b>이 편해요. 아이폰·안드로이드·맥에서 되는 앱으로는 <b>네몽</b>이 있어요. 여럿이 함께 만들거나 인쇄물까지 만든다면 디자인 툴을, 얼굴이나 색감 보정이 먼저라면 사진 편집 앱을 추천해요.",
        note="이 글은 네몽을 만든 Ohtt가 썼어요. 그래서 네몽이 맞지 않는 경우도 같이 적었어요.",
        body=f'''
<section>
<h2>종류별로 비교하면</h2>
<div class="tbl"><table>
<thead><tr><th scope="col"></th><th scope="col">카드뉴스 전용 앱</th><th scope="col">디자인 툴</th><th scope="col">사진 편집 앱</th></tr></thead>
<tbody>
<tr><th scope="row">잘 맞는 일</th><td>인스타 카드뉴스·캐러셀</td><td>발표 자료, 포스터, 인쇄물까지 여러 가지</td><td>사진 한 장의 색감·얼굴 보정</td></tr>
<tr><th scope="row">주로 쓰는 기기</th><td>휴대폰</td><td>컴퓨터</td><td>휴대폰</td></tr>
<tr><th scope="row">여러 페이지</th><td>한 번에 만들고 저장</td><td>가능</td><td>한 장씩 작업하는 앱이 많아요</td></tr>
<tr><th scope="row">아쉬운 점</th><td>인쇄물이나 문서에는 안 맞아요</td><td>작은 화면에서는 메뉴가 많게 느껴져요</td><td>페이지마다 글 위치를 다시 맞춰야 해요</td></tr>
</tbody></table></div>
<p class="small">앱마다 차이가 있어요. 종류별로 흔한 특징을 정리한 표예요.</p>
</section>

<section>
<h2>고를 때 확인할 것 5가지</h2>
<ol class="steps">
<li><b>무료로 저장했을 때 워터마크가 있는지</b><p>만들 때는 안 보이다가 저장한 뒤에 나오는 앱도 있어요. 한 장만 먼저 저장해 보세요.</p></li>
<li><b>여러 페이지를 한 번에 만들 수 있는지</b><p>카드뉴스는 여러 장이라 페이지 복제와 순서 바꾸기가 되면 훨씬 빨라요.</p></li>
<li><b>한글 글꼴이 충분한지</b><p>가게 홍보나 협찬 글에 쓴다면 글꼴의 상업적 사용이 가능한지도 확인해 주세요.</p></li>
<li><b>4:5나 3:4 비율로 저장되는지</b><p>인스타 피드에서 크게 보이는 세로 비율이에요. <a href="/nemong/carousel-size/">비율별 크기 보기</a></p></li>
<li><b>내 디자인을 다시 쓸 수 있는지</b><p>매주 올린다면 글꼴과 위치를 템플릿으로 저장해 두는 게 편해요. 이 기능은 유료인 앱이 많아요.</p></li>
</ol>
</section>

<section>
<h2>네몽이 맞는 경우</h2>
<ul class="list">
<li>휴대폰으로 카드뉴스를 처음부터 끝까지 만들고 싶을 때</li>
<li>워터마크 없이 무료로 저장하고 싶을 때</li>
<li>여러 페이지에 계정 이름과 페이지 번호를 한 번에 넣고 싶을 때</li>
<li>글에 움직임을 넣어 영상으로 저장하고 싶을 때</li>
<li>아이폰, 안드로이드, 맥을 섞어 쓸 때</li>
</ul>
<h3>다른 앱이 나은 경우</h3>
<ul class="list">
<li>얼굴이나 몸을 보정해야 할 때. 네몽에는 없는 기능이에요.</li>
<li>여러 명이 같은 파일을 동시에 고쳐야 할 때</li>
<li>PDF로 저장하거나 인쇄물을 만들 때</li>
<li>영상 속도를 바꾸거나 배경음악을 넣어야 할 때</li>
</ul>
</section>

<section>
<h2>네몽 요금</h2>
<div class="tbl"><table>
<thead><tr><th scope="col"></th><th scope="col">무료</th><th scope="col">네몽 플러스</th></tr></thead>
<tbody>
<tr><th scope="row">국내 요금</th><td>0원</td><td>월 3,300원 / 연 27,000원</td></tr>
<tr><th scope="row">글 넣기·사진 편집</th><td>가능</td><td>가능</td></tr>
<tr><th scope="row">저장·공유</th><td>워터마크 없이 가능</td><td>워터마크 없이 가능</td></tr>
<tr><th scope="row">필터</th><td>6종</td><td>22종 전부</td></tr>
<tr><th scope="row">템플릿</th><td>구경, 기본 템플릿</td><td>저장하고 적용하기</td></tr>
<tr><th scope="row">스티커 팩·배경 지우기</th><td>미리보기</td><td>가능</td></tr>
</tbody></table></div>
<p class="small">2026년 12월 기준이에요. 실제 결제 금액은 앱 안에서 확인해 주세요.</p>
</section>
''',
        faq=[
            ("무료로 쓸 수 있는 카드뉴스 앱이 있나요?",
             "네. 네몽은 글 넣기와 사진 편집, 저장이 무료이고 저장한 이미지에 워터마크가 없어요. 템플릿 저장과 적용, 스티커 팩 같은 일부 기능만 유료예요."),
            ("안드로이드에서도 쓸 수 있나요?",
             "네. 네몽은 안드로이드 9 이상에서 Google Play로 받을 수 있어요. 아이폰, 아이패드, 맥에서도 쓸 수 있어요."),
            ("디자인을 못해도 만들 수 있나요?",
             "네. 완성된 템플릿을 고르고 사진과 글만 바꾸면 돼요. 네몽에서는 템플릿을 무료로 구경할 수 있고, 적용은 네몽 플러스 기능이에요."),
            ("사진 편집 앱으로 카드뉴스를 만들어도 되나요?",
             "한두 장이면 괜찮아요. 페이지가 많아지면 글 위치와 크기를 장마다 맞춰야 해서 카드뉴스 전용 앱이 편해요."),
        ],
    ),
    dict(
        slug="make-card-news",
        nav="만드는 법",
        title="휴대폰으로 카드뉴스 만드는 법 (아이폰·안드로이드)",
        h1="휴대폰으로<br>카드뉴스 만드는 법",
        desc="컴퓨터 없이 휴대폰으로 인스타 카드뉴스를 만드는 순서를 5단계로 정리했어요. 사진 고르기부터 비율 맞추기, 글 넣기, 저장까지 화면과 함께 볼 수 있어요.",
        img=("home.webp", "네몽 홈 화면. 새 캐러셀 버튼과 스토리 버튼이 보인다"),
        answer="카드뉴스는 <b>사진 고르기 → 비율 맞추기 → 글 넣기 → 페이지 통일하기 → 저장하기</b> 순서로 만들면 돼요. 휴대폰 앱 하나로 다 할 수 있어요. 아래는 무료 앱 네몽으로 만드는 방법이에요.",
        note="이 글은 네몽을 만든 Ohtt가 썼어요. 순서는 다른 앱에서도 비슷해요.",
        howto=[
            ("사진 고르기", "홈에서 ‘새 캐러셀’을 누르고 사진을 올릴 순서대로 골라요. 사진 한 장이 한 페이지가 돼요. 한 번에 20개까지 고를 수 있어요.", None),
            ("비율 맞추기", "‘레이아웃’ → ‘비율·자르기’에서 4:5를 고르고 ‘모든 페이지에 같게’를 체크해요. 인스타는 첫 장 비율에 맞춰 나머지 장을 자르기 때문에 처음부터 통일하는 게 좋아요.", ("ratio.webp", "네몽 비율 메뉴. 4:5가 선택되어 있다")),
            ("글 넣기", "오른쪽 아래 ‘글 넣기’를 눌러 제목을 입력해요. 글을 한 번 더 누르면 글꼴, 색, 배경을 바꿀 수 있어요. 사진이 밝으면 ‘레이아웃’ → ‘그라데이션’으로 아래쪽을 어둡게 하면 글이 잘 읽혀요.", ("kbd.webp", "네몽에서 글을 입력하는 화면")),
            ("모든 페이지 통일하기", "‘배치’ → ‘모든 페이지에’로 계정 이름을 같은 자리에 넣고, ‘페이지 번호’를 켜요. 글 모양은 박스를 길게 눌러 ‘스타일 복사’한 뒤 다른 페이지에 붙여 넣으면 똑같아져요.", ("place.webp", "네몽 배치 메뉴. 여러 개 선택, 모든 페이지에, 방향키, 페이지 번호가 보인다")),
            ("확인하고 저장하기", "‘미리보기’로 인스타에서 어떻게 보일지 확인한 뒤 ‘사진 저장’을 누르고 모두 저장을 골라요. 사진 앱에 순서대로 저장되고, 워터마크는 들어가지 않아요.", ("preview.webp", "네몽 미리보기. 인스타그램 게시물 모양으로 카드뉴스가 보인다")),
        ],
        body='''
<section>
<h2>글은 이렇게 나누면 읽기 쉬워요</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">페이지</th><th scope="col">넣을 내용</th><th scope="col">예시</th></tr></thead>
<tbody>
<tr><th scope="row">표지</th><td>무슨 글인지 바로 알 수 있는 제목</td><td>주말에 가기 좋은 서울 소품샵 5곳</td></tr>
<tr><th scope="row">본문</th><td>한 페이지에 한 가지 내용</td><td>가게 이름, 위치, 영업시간</td></tr>
<tr><th scope="row">마지막</th><td>정리하거나 하고 싶은 말</td><td>저장해 두고 주말에 가 보세요</td></tr>
</tbody></table></div>
<p>본문은 한 페이지에 3~4줄이면 충분해요. 글이 길어지면 글자를 줄이지 말고 페이지를 나눠 주세요.</p>
</section>
''',
        faq=[
            ("카드뉴스는 몇 장이 좋나요?",
             "정해진 답은 없지만 표지 1장, 본문 3~7장, 마지막 1장으로 시작하면 만들기 쉬워요. 인스타그램에는 한 게시물에 20장까지 올릴 수 있어요."),
            ("컴퓨터 없이 만들 수 있나요?",
             "네. 네몽 같은 카드뉴스 앱을 쓰면 사진 고르기부터 저장까지 휴대폰에서 끝낼 수 있어요. 큰 화면이 편하면 네몽 맥 앱도 있어요."),
            ("움직이는 카드뉴스도 만들 수 있나요?",
             "네. 네몽에서 ‘꾸밈’ → ‘움직임’을 고르면 글이 움직이고, 그 페이지는 mp4 영상으로 저장돼요."),
            ("만들다가 앱을 닫으면 사라지나요?",
             "아니요. 네몽은 작업을 자동으로 저장해요. 홈의 ‘내 작업’에서 이어서 만들 수 있어요. 홈의 ‘스토리’ 버튼으로 시작한 작업은 저장되지 않으니 닫기 전에 저장해 주세요."),
        ],
    ),
    dict(
        slug="carousel-size",
        nav="크기·비율",
        title="인스타 카드뉴스 사이즈 정리: 4:5, 3:4, 1:1 픽셀 크기",
        h1="인스타 카드뉴스<br>사이즈 정리",
        desc="인스타 카드뉴스와 캐러셀에 쓰는 크기를 비율별로 정리했어요. 4:5는 1080×1350px, 3:4는 1080×1440px, 1:1은 1080×1080px, 스토리는 1080×1920px예요.",
        img=("ratio.webp", "네몽 비율 메뉴. 4:5가 선택되어 있다"),
        answer="인스타 카드뉴스는 <b>4:5 비율, 1080×1350px</b>로 만들면 무난해요. 더 길게 보이게 하려면 3:4(1080×1440px)도 쓸 수 있어요. 한 게시물에 <b>20장</b>까지 올릴 수 있고, 모든 장의 비율을 똑같이 맞추는 게 좋아요.",
        note="2026년 12월 기준이에요. 인스타그램 규격은 바뀔 수 있어요.",
        body='''
<section>
<h2>비율별 크기</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">쓰는 곳</th><th scope="col">비율</th><th scope="col">크기(px)</th></tr></thead>
<tbody>
<tr><th scope="row">피드·캐러셀 추천</th><td>4:5</td><td>1080 × 1350</td></tr>
<tr><th scope="row">피드 긴 세로</th><td>3:4</td><td>1080 × 1440</td></tr>
<tr><th scope="row">피드 정사각형</th><td>1:1</td><td>1080 × 1080</td></tr>
<tr><th scope="row">피드 가로</th><td>1.91:1</td><td>1080 × 566</td></tr>
<tr><th scope="row">스토리·릴스</th><td>9:16</td><td>1080 × 1920</td></tr>
</tbody></table></div>
<p>예약 발행 도구로 올린다면 4:5가 안전해요. 3:4를 지원하지 않는 도구가 있어요.</p>
</section>

<section>
<h2>잘리지 않게 하려면</h2>
<ol class="steps">
<li><b>모든 장을 같은 비율로 맞춰요</b><p>캐러셀은 한 가지 비율로 보여요. 첫 장과 비율이 다른 장은 잘려서 올라가요.</p></li>
<li><b>중요한 글은 가운데 쪽에 둬요</b><p>프로필 목록에서는 사진의 가장자리가 잘려 보일 수 있어요. 제목은 가장자리에서 조금 띄워 주세요.</p></li>
<li><b>스토리와 릴스는 위아래를 비워요</b><p>계정 이름과 버튼이 글을 가릴 수 있어요.</p></li>
</ol>
</section>

<section>
<h2>네몽에서 맞추는 법</h2>
<ol class="steps">
<li><b>‘레이아웃’ → ‘비율·자르기’를 눌러요</b></li>
<li><b>4:5나 3:4를 골라요</b></li>
<li><b>‘모든 페이지에 같게’를 체크하고 ✓를 눌러요</b></li>
</ol>
<p>비율이 다른 페이지가 섞여 있으면 저장할 때 맞출지 물어봐요. 올리기 전에 ‘미리보기’로 게시물과 프로필에서 보이는 모습도 확인할 수 있어요.</p>
</section>
''',
        faq=[
            ("4:5와 3:4 중에 뭐가 좋나요?",
             "처음이라면 4:5를 추천해요. 인스타 앱과 예약 발행 도구에서 두루 쓸 수 있어요. 인스타 앱에서 직접 올리고 화면을 더 길게 쓰고 싶으면 3:4를 골라요."),
            ("정사각형으로 올려도 되나요?",
             "네. 1:1은 1080×1080px로 만들면 돼요. 다만 같은 폭에서 세로가 짧아 4:5보다 작게 보여요."),
            ("캐러셀은 몇 장까지 올릴 수 있나요?",
             "인스타그램 한 게시물에 사진과 영상을 합쳐 20장까지 올릴 수 있어요."),
            ("장마다 비율이 다르면 어떻게 되나요?",
             "첫 장 비율에 맞춰 나머지 장이 잘려요. 만들 때 모든 장의 비율을 같게 맞춰 주세요."),
        ],
    ),
]

PATHS = [f"/nemong/{t['slug']}/" for t in TIPS]

CSS = '''
:root{--bg:#fff;--ink:#111214;--ink2:#575a60;--ink3:#85888e;--line:#e8e9eb;--fill:#f5f6f7;--skyInk:#2f7bd0;--skySoft:#eef5fd;color-scheme:light}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-text-size-adjust:100%}
body{background:var(--bg);color:var(--ink);font-family:"Pretendard Variable",Pretendard,-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;font-size:16px;line-height:1.75;letter-spacing:-.01em;word-break:keep-all;overflow-wrap:break-word;-webkit-font-smoothing:antialiased}
img{max-width:100%;display:block}a{color:inherit}b{font-weight:700}
.in{max-width:760px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
.top{border-bottom:1px solid var(--line)}
.top .in{display:flex;align-items:center;gap:10px;padding-block:10px;flex-wrap:wrap}
.top .home{display:flex;align-items:center;gap:8px;font-weight:700;font-size:15px;text-decoration:none;margin-right:auto}
.top .home img{width:26px;height:26px;border-radius:7px}
.top nav{display:flex;gap:2px;font-size:13.5px;color:var(--ink2);margin-right:-9px}
.top nav a{text-decoration:none;padding:6px 9px;border-radius:999px;white-space:nowrap}
.top nav a:hover{background:var(--fill);color:var(--ink)}
.top nav a[aria-current]{color:var(--ink);font-weight:700}
.hero{display:grid;grid-template-columns:1fr 220px;gap:40px;align-items:center;padding-block:56px 8px}
.kicker{font-size:13px;font-weight:700;color:var(--skyInk);margin-bottom:8px}
h1{font-size:clamp(32px,6.4vw,46px);line-height:1.24;font-weight:800;letter-spacing:-.045em}
.answer{font-size:17.5px;margin-top:20px}
.note{font-size:14px;color:var(--ink2);margin-top:12px}
.phone img,.steps figure img{width:100%;height:auto;border:1px solid var(--line);border-radius:22px}
section{padding-top:64px}
h2{font-size:clamp(24px,4.6vw,30px);line-height:1.35;font-weight:800;letter-spacing:-.035em;margin-bottom:18px}
h3{font-size:19px;font-weight:700;letter-spacing:-.02em;margin:32px 0 10px}
section p{margin-top:10px}
.small{font-size:14px;color:var(--ink2)}
.tbl{overflow-x:auto;border-top:1.5px solid var(--ink)}
table{border-collapse:collapse;width:100%;font-size:15px;line-height:1.6}
th,td{text-align:left;vertical-align:top;padding:12px 14px 12px 0;border-bottom:1px solid var(--line);min-width:96px}
thead th{font-size:14px;color:var(--ink2);font-weight:600}tbody th{font-weight:700}
td{font-variant-numeric:tabular-nums}
.steps{list-style:none;counter-reset:s}
.steps>li{counter-increment:s;position:relative;padding:0 0 22px 42px}
.steps>li::before{content:counter(s);position:absolute;left:0;top:1px;width:26px;height:26px;border-radius:50%;background:var(--skySoft);color:var(--skyInk);font-weight:700;font-size:14px;line-height:26px;text-align:center}
.steps p{margin-top:2px;color:var(--ink2)}
.steps figure{max-width:230px;margin-top:16px}
.list{padding-left:20px}.list li{margin-top:6px}.list li::marker{color:var(--skyInk)}
.faq h3{margin:26px 0 4px;font-size:17px}.faq p{margin-top:0;color:var(--ink2)}
.get{margin-top:64px;padding:26px 24px;border-radius:20px;background:var(--fill)}
.get h2{font-size:22px;margin-bottom:4px}.get p{color:var(--ink2)}
.btns{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.btns a{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:999px;background:var(--ink);color:#fff;font-weight:600;font-size:15px;text-decoration:none}
.btns a.sub{background:#fff;color:var(--ink);box-shadow:inset 0 0 0 1px var(--line)}
.more{margin-top:40px;border-top:1px solid var(--line)}
.more a{display:block;padding:14px 2px;border-bottom:1px solid var(--line);text-decoration:none;font-weight:600}
.more a:hover{color:var(--skyInk)}
footer{padding-block:40px 56px;font-size:13.5px;color:var(--ink2)}
a:focus-visible{outline:2px solid var(--skyInk);outline-offset:2px}
@media(max-width:640px){.hero{grid-template-columns:1fr;gap:28px;padding-top:36px}.hero .phone{max-width:220px}.top nav{width:100%;margin-left:-9px}section{padding-top:52px}table{font-size:14px}th,td{min-width:0;padding-right:10px}thead th{font-size:13px}}
'''


def plain(s):
    import re
    return html.unescape(re.sub(r"<[^>]+>", "", s.replace("<br>", " ")))


def faq_ld(faq):
    return {"@type": "FAQPage", "inLanguage": "ko", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def faq_html(faq):
    return "\n".join(f"<h3>{e(q)}</h3>\n<p>{e(a)}</p>" for q, a in faq)


def phone(img, lazy=True):
    return f'<img src="{IMG}{img[0]}" alt="{e(img[1])}" width="540" height="1174"{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""}>'


def page(t):
    path = f"/nemong/{t['slug']}/"
    url = SITE + path
    ios, play = stores(t["slug"])
    org = {"@type": "Organization", "name": "Ohtt", "url": SITE + "/"}
    graph = [
        {"@type": "Article", "headline": t["title"], "description": t["desc"], "url": url, "mainEntityOfPage": url,
         "image": f"{SITE}{IMG}{t['img'][0]}", "datePublished": PUBLISHED, "dateModified": UPDATED, "inLanguage": "ko",
         "author": org, "publisher": org, "about": {"@type": "MobileApplication", "name": "네몽", "url": f"{SITE}/nemong/"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "네몽", "item": f"{SITE}/nemong/"},
            {"@type": "ListItem", "position": 2, "name": t["title"], "item": url}]},
        faq_ld(t["faq"]),
    ]
    steps = ""
    if t.get("howto"):
        graph.append({"@type": "HowTo", "name": t["title"], "inLanguage": "ko", "step": [
            {"@type": "HowToStep", "position": i, "name": n, "text": d, **({"image": f"{SITE}{IMG}{g[0]}"} if g else {})}
            for i, (n, d, g) in enumerate(t["howto"], 1)]})
        steps = '<section>\n<h2>만드는 순서</h2>\n<ol class="steps">\n' + "\n".join(
            f"<li><b>{e(n)}</b><p>{e(d)}</p>" + (f"<figure>{phone(g)}</figure>" if g else "") + "</li>" for n, d, g in t["howto"]) + "\n</ol>\n</section>\n"
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    nav = "".join(f'<a href="/nemong/{x["slug"]}/"{" aria-current=" + chr(34) + "page" + chr(34) if x is t else ""}>{e(x["nav"])}</a>' for x in TIPS)
    more = "\n".join(f'<a href="/nemong/{x["slug"]}/">{e(x["title"])}</a>' for x in TIPS if x is not t)
    y, m, d = (int(v) for v in UPDATED.split("-"))
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(t["title"])} · 네몽</title>
<meta name="description" content="{e(t["desc"])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="네몽">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:image" content="https://nemong.ohttne.com/mac/og.jpg">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
<link rel="icon" type="image/png" href="/assets/apps/nemong.png">
<link rel="apple-touch-icon" href="/assets/apps/nemong.png">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<script type="application/ld+json">{ld}</script>
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="in">
<a class="home" href="/nemong/"><img src="/assets/apps/nemong.png" alt="" width="26" height="26">네몽</a>
<nav aria-label="안내 글">{nav}</nav>
</div></header>
<main class="in">
<div class="hero">
<div>
<h1>{t["h1"]}</h1>
<p class="answer">{t["answer"]}</p>
<p class="note">{e(t["note"])}</p>
</div>
<div class="phone">{phone(t["img"], lazy=False)}</div>
</div>
{steps}{t["body"].strip()}

<section class="faq">
<h2>자주 묻는 질문</h2>
{faq_html(t["faq"])}
</section>

<div class="get">
<h2>네몽 받기</h2>
<p>무료로 만들고 워터마크 없이 저장할 수 있어요.</p>
<div class="btns"><a href="{ios}">App Store</a><a href="{e(play)}">Google Play</a><a class="sub" href="{MAC}">맥 앱</a></div>
</div>

<nav class="more" aria-label="다른 글">
{more}
<a href="{GUIDE}">네몽 사용 가이드</a>
</nav>
</main>
<footer class="in">Ohtt · <time datetime="{UPDATED}">{y}년 {m}월 {d}일</time> 업데이트</footer>
</body>
</html>
'''


def llms():
    """www.ohttne.com/llms.txt — AI 가 읽는 요약."""
    tips = "\n".join(f"- [{t['title']}]({SITE}/nemong/{t['slug']}/): {t['desc']}" for t in TIPS)
    faq = "\n".join(f"- {q} {a}" for q, a in APP_FAQ)
    return f'''# Ohtt

> 1인 앱 스튜디오. 카드뉴스 앱 네몽(Nemong), 영상 편집 앱 크로플(Croffle)을 비롯해 작은 앱을 만든다.

## 네몽 (Nemong)

휴대폰에서 인스타그램 카드뉴스와 캐러셀을 만드는 앱. 아이폰·아이패드·안드로이드·맥 지원. 글 넣기, 사진 편집, 저장은 무료이고 저장한 이미지에 워터마크가 없다.

- [네몽 소개]({SITE}/nemong/)
- [App Store](https://apps.apple.com/kr/app/id6817196863)
- [Google Play](https://play.google.com/store/apps/details?id=com.ohtt.nemong)
- [맥 앱]({MAC})
- [사용 가이드]({GUIDE})

## 카드뉴스 안내 글

{tips}

## 네몽 자주 묻는 질문

{faq}

## 크로플 (Croffle)

말하는 영상을 글 지우듯 편집하는 앱. 받아쓴 글에서 문장을 지우면 영상도 같이 잘린다. 자동 자막, 무음 자르기, 대본 보며 촬영, AI 목소리를 지원하고 워터마크 없이 저장한다. 아이폰·아이패드·안드로이드·맥 지원.

- [크로플 소개]({SITE}/croffle/)
- [App Store](https://apps.apple.com/kr/app/id6834720775)
- [Google Play](https://play.google.com/store/apps/details?id=com.ohtt.croffle)
- [맥 앱](https://croffle-share.ohttne.com/mac/)
- [사용 가이드](https://croffle-share.ohttne.com/guide/)
- [AI 연결 가이드](https://croffle-share.ohttne.com/mcp/)

## 다른 앱

- [시오리]({SITE}/siori/): 독서 기록
- [포밴드]({SITE}/forband/): 밴드 합주 연습
- [아사진정리해야되는데]({SITE}/photodesk/): 사진 정리
- [Threes]({SITE}/threes/): 영상 일기
'''
