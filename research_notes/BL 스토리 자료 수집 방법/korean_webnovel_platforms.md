# 한국 웹소설·BL 연재 플랫폼의 무료 공개 정보 수집 방법

- 조사일: 2026-12-13. "직접 확인"이라고 적은 항목은 이날 해당 URL을 로그인 없이 한 번씩 요청해 응답을 본 결과다.
- 약관 문구는 저작권을 고려해 요지로 옮겼다. 원문 그대로 옮긴 인용은 리디 약관의 한 구절뿐이다. robots.txt는 지시문 경로를 그대로 적었다.
- 로그인 우회, 성인 인증 우회, CAPTCHA·봇 차단 우회, 유료 회차 열람 방법은 조사하지 않았다. 그런 장벽이 있다는 사실만 적었다.

## 1. BL 작품이 많이 공개된 플랫폼과 플랫폼별 규모

### Takeaway
작품 수를 숫자로 확인할 수 있었던 곳은 리디뿐이다. 리디의 BL 분류 네 곳에 약 3만 9,800건(BL 소설 e북 21,897, 만화 e북 9,100, 웹툰 6,191, 웹소설 2,580)이 올라 있다. 블라이스(2026-06-30)와 글리프(2025-03-31 예정)는 종료됐고, 조아라·포스타입·카카오페이지·투비컨티뉴드·봄툰은 BL을 취급하지만 BL만 따로 센 숫자는 확인하지 못했다.

### Cited Findings

플랫폼별 규모와 상태

| 플랫폼 | 2026-12 상태 | 확인한 규모 | 출처 |
|---|---|---|---|
| 리디 | 운영 중 | BL 웹소설 2,580 / BL 소설 e북 21,897 / BL 웹툰 6,191 / BL 만화 e북 9,100 (분류 페이지에 내장된 `category/detailCount` 값) | [4150](https://ridibooks.com/category/books/4150), [4100](https://ridibooks.com/category/books/4100), [4250](https://ridibooks.com/category/books/4250), [4200](https://ridibooks.com/category/books/4200) |
| 조아라 | 운영 중 | BL 작품 수 미확인. 홈 메타 설명은 매일 올라오는 무료 웹소설·웹툰을 내세운다 | [조아라 홈](https://www.joara.com/) |
| 문피아 | 운영 중 | 연재작 사이트맵에 작품 상세 URL 10,751개(전 장르). BL 분류 존재 여부 미확인 | [sitemap_pl_serial.xml](https://www.munpia.com/sitemap/sitemap_pl_serial.xml) |
| 네이버 시리즈 | 운영 중 | 비로그인 웹소설 홈 HTML에서 확인된 장르 링크는 로맨스(201)·판타지(202)·로판(207)이고, "BL" 문자열은 0회 | [시리즈 웹소설 홈](https://series.naver.com/novel/home.series) |
| 네이버 웹소설(챌린지·베스트리그) | 운영 중 | robots.txt가 모든 경로를 막고 있어 페이지를 요청하지 않았다. BL 규모 미확인 | [robots.txt](https://novel.naver.com/robots.txt) |
| 카카오페이지 | 운영 중 | "오늘 신작" 목록의 탭이 전체·판타지·드라마·로맨스·로판·무협·액션·BL 순으로 나온다(검색 결과 요약 기준, 웹툰·웹소설 중 어느 쪽인지 불명확). 작품 수 미확인 | [today-new/10/122](https://page.kakao.com/landing/today-new/10/122) |
| 포스타입 | 운영 중 | 크리에이터 45만 명, 누적 거래액 2,000억 원, 최대 월간 유료 독자 47만 명(집계 시점 표시 없음). BL 비중 미확인 | [포스타입 소개](https://postype.com/about) |
| 글리프 | 종료 | 경영난으로 2025-03-31 종료 예정이라고 기록됨. 운영팀 계정은 '타이피'로 바뀌어 종료 사전 안내와 '미니 글리프' 안내를 냈다 | [나무위키 글리프(플랫폼)](https://namu.wiki/w/%EA%B8%80%EB%A6%AC%ED%94%84(%ED%94%8C%EB%9E%AB%ED%8F%BC)), [종료 사전 안내](https://x.com/typieofficial/status/1873021066496647266), [미니 글리프 안내](https://x.com/typieofficial/status/1896465942424731861) |
| 투비컨티뉴드(알라딘) | 운영 중 | 시리즈 사이트맵에 시리즈 URL 25,385개(전 장르). 메타 키워드에 BL·GL·팬창작·로판 포함 | [sitemap_tobelogseries_1.xml](https://tobe.aladin.co.kr/ucl_editor/sitemap/sitemap_tobelogseries_1.xml), [투비컨티뉴드 홈](https://tobe.aladin.co.kr/) |
| 노벨피아 | 운영 중 | BL 규모 미확인 | [robots.txt](https://novelpia.com/robots.txt) |
| 디리토 | 미확인 | 2022-10-01 리디에 흡수합병, 당시 서비스는 유지한다고 보도. 이후 상태를 확인하지 못했다 | [디지털데일리 2022-08-30](https://www.ddaily.co.kr/page/view/2022083010541159824) |
| 블라이스 | 종료 | 2026-06-30 서비스 종료. 4월 1일 캐시 충전·작품 등록 중단, 5월 6일 이용권 구매·사용 중단, 환불 신청 5월 6일~7월 31일 | [MTN 2026-03-10](https://news.mtn.co.kr/news-detail/2026031016110152682) |
| 북팔 | 운영 중 | React 단일 페이지 앱. BL 규모 미확인 | [북팔](https://www.bookpal.co.kr/) |
| 봄툰 | 운영 중 | 사이트맵의 작품 상세 URL이 comic 8,989개, novel 27,127개(전 장르). 사이트 제목이 순정·로맨스·BL 중심의 여성향 서비스라고 밝힌다 | [comic 사이트맵](https://www.bomtoon.com/sitemap-detail-alias-comic.xml), [novel 사이트맵](https://www.bomtoon.com/sitemap-detail-alias-novel.xml), [봄툰 홈](https://www.bomtoon.com/) |
| 레진코믹스 | 운영 중 | BL 작품 수 미확인 | [레진코믹스](https://www.lezhin.com/ko) |

그 밖의 사실
- 리디의 BL 분류는 BL 소설 e북(4100), BL 웹소설(4150), BL 만화 e북(4200), BL 웹툰(4250) 네 개다 — [리디 분류 목록](https://ridibooks.com/category/list)
- 리디 BL 웹소설 인기순 첫 페이지 60건 중 59건, BL 웹소설 일간 베스트 60건 중 58건이 성인 전용(`isAdultOnly`/`adultsOnly: true`)이다 — [분류 4150](https://ridibooks.com/category/books/4150), [BL 웹소설 베스트](https://ridibooks.com/bestsellers/bl-webnovel)
- 블라이스는 서비스 종료 뒤 플랫폼의 모든 작품이 삭제된다고 안내했다 — [Anime News Network](https://www.animenewsnetwork.com/cms/.235346)
- 블라이스는 KT가 2018년에 출시했고 스토리위즈가 운영하다가 KT밀리의서재로 영업이 양도됐다 — [MTN](https://news.mtn.co.kr/news-detail/2026031016110152682)
- 문체부·한국출판문화산업진흥원의 '2024년 웹소설 산업 현황 실태조사'는 웹소설 시장 규모를 약 1조 3,500억 원으로 추정했다(2022년 추정치 1조 390억 원) — [아시아경제](https://www.asiae.co.kr/en/article/2025041615154772318), [이코노미스트](https://economist.co.kr/article/view/ecn202504160028)
- 웹툰 통계 서비스 워즈(WAS)가 플랫폼별 BL 연재 비율을 분석했고 봄툰이 BL 비율 1위였다는 기사가 있다(본문은 403으로 열지 못해 수치는 미확인) — [웹툰가이드](https://www.webtoonguide.com/en/board/news04_generalnews/7206)

### Inferences
- BL 메타데이터를 가장 많이 모을 수 있는 곳은 리디다. 분류가 BL 전용으로 나뉘어 있고 건수가 페이지에 그대로 실려 있다.
- 리디 BL 상위작은 거의 전부 성인 전용이므로, 성인 인증 없이 볼 수 있는 "작품 상세"는 전체의 극히 일부로 보인다.
- 시리즈 웹소설 홈에 BL 문자열이 없다는 점에서, 네이버 쪽은 BL을 비로그인 화면에 내놓지 않거나 따로 분류하지 않는 것으로 추정된다(추정).
- 문피아·노벨피아는 남성향 중심으로 알려져 있어 BL 자료원으로서 가치는 낮을 것으로 추정된다(확인하지 못한 추정).
- 봄툰 사이트맵의 novel 27,127건은 회차가 아니라 작품 상세 주소 형식이지만, BL만 센 숫자가 아니고 단행본 분권이 섞였을 가능성이 있다(추정).

### Gaps
- 조아라, 포스타입, 카카오페이지, 투비컨티뉴드, 북팔, 레진코믹스의 BL 작품 수를 확인하지 못했다. 조아라·북팔·카카오페이지는 화면을 자바스크립트로 그리는 구조라 HTML에 숫자가 없었다.
- 디리토의 현재 상태를 확인하지 못했다. 추정 도메인(dirito.co.kr 등)이 조회되지 않았고 종료 공지도 찾지 못했다.
- 글리프의 후속 서비스(미니 글리프, 글리터)가 2026-12 현재 운영 중인지 확인하지 못했다.
- 웹소설 실태조사의 장르별(BL) 비중과 작품 수는 기사에서 찾지 못했다. 보고서 원문 확인이 필요하다.
- 리디의 건수가 시리즈 단위인지 권 단위인지 확인하지 못했다.

## 2. 로그인이나 성인 인증 없이 열람할 수 있는 범위

### Takeaway
리디는 로그인 없이 목록·베스트 페이지에서 제목, 작가, 출판사, 하위 장르, 소개글, 별점 분포, 총 회차 수, 무료 회차 수를 성인 전용 작품까지 포함해 받을 수 있다. 다만 키워드와 리뷰가 실린 상세 페이지는 성인 전용 작품이면 로그인 안내 화면으로 바뀐다. 다른 플랫폼은 본문 뷰어를 robots.txt로 막고 있고, 카카오페이지·조아라·북팔은 HTML에 데이터가 없다.

### Cited Findings

리디(직접 확인)
- BL 웹소설 베스트 페이지는 로그인 없이 60건씩 내려주며 전체 200건이다. 항목마다 작가, 하위 장르(예: 현대물), 소개글, 성인 여부, 출판사, 별점별 개수, 총 회차 수, 무료 회차 수(예: 3화), 완결 여부, 표지 주소가 들어 있다 — [BL 웹소설 베스트](https://ridibooks.com/bestsellers/bl-webnovel)
- 분류 목록 페이지도 60건씩이며 항목 필드는 `adultsOnly`, `authors`, `bookId`, `categories`, `introduction`, `publisher`, `ratings`, `serial`, `publicationDate`, `title` 등이다 — [분류 4150](https://ridibooks.com/category/books/4150)
- 성인 전용이 아닌 작품의 상세 페이지에는 키워드 배열, 평점(4.8), 구매자 별점 수(6,062), 별점 분포, 전체 리뷰 수(5,597), 리뷰 본문 일부가 서버에서 만든 JSON에 들어 있다 — [마교 교주를 애지중지 키웠다](https://ridibooks.com/books/945059008)
- 성인 전용 작품의 상세 페이지는 작품 데이터 대신 로그인 안내(`adultBridge`, `isLoggedIn: false`)만 내려준다 — [성인 전용 작품 예](https://ridibooks.com/books/845012587)
- BL 웹소설 홈이 쓰는 화면 구성 API는 로그인 없이 JSON을 돌려준다. 17개 구역에 실시간 랭킹, 베스트, 기다리면 무료, 최신 업데이트, 키워드 검색이 들어 있다 — [api.ridibooks.com/v2/views/33](https://api.ridibooks.com/v2/views/33?platform=web)
- 키워드 검색 화면은 자동 요청에 Cloudflare 확인 화면(HTTP 403)을 돌려줬다 — [키워드 검색](https://ridibooks.com/keyword-finder/bl)
- 쿠키 없이 받을 수 있는 본문은 무료 미리보기 회차뿐이고, 일반 자동화 브라우저는 Cloudflare에 막힌다고 공개 저장소 README가 적고 있다 — [bizneskind-droid/ridibooks-epub](https://github.com/bizneskind-droid/ridibooks-epub)

그 밖의 플랫폼
- 조아라: 홈은 React 앱 껍데기(약 11KB)라 HTML에 작품 정보가 없다. 비공식 SDK는 비로그인 게스트 토큰으로 검색, 베스트 랭킹, 상세(제목·작가·총 편수·줄거리), 회차 목록을 조회한다고 밝힌다 — [조아라 홈](https://www.joara.com/), [re0nyaa/joara-sdk](https://github.com/re0nyaa/joara-sdk)
- 조아라: 본문 수집 도구가 CAPTCHA를 만나면 사람이 직접 풀도록 멈추는 기능을 두고 있다. 본문 열람에 CAPTCHA가 걸릴 수 있다는 뜻이다 — [Kamikadashi/joara_scraper](https://github.com/Kamikadashi/joara_scraper)
- 문피아: robots.txt가 작품 상세(`/novel/detail/`)와 검색은 허용하고 뷰어(`/novel/viewer/`)는 막는다. 본문은 캔버스 뷰어로 그려진다는 저장소 설명이 있다 — [robots.txt](https://www.munpia.com/robots.txt), [soshimee/munpia-cvbp](https://github.com/soshimee/munpia-cvbp)
- 문피아: 비공식 SDK가 검색, 실시간 TOP 100, 월간 랭킹, 작품 상세, 회차 메타데이터를 조회한다. 공개 통계 저장소는 투데이 베스트 순위, 누적 조회수, 선호작 수, 태그별 작품 수를 모은다 — [re0nyaa/munpia-sdk](https://github.com/re0nyaa/munpia-sdk), [sonjinho/munpia-watch-data](https://github.com/sonjinho/munpia-watch-data)
- 카카오페이지: 목록 페이지 HTML은 빈 껍데기(`pageProps`가 비어 있고 화면은 브라우저에서 그림)라 HTML 수집으로는 얻을 것이 없다. 사이트맵은 series 3개, single 8개 파일로 나뉘어 있다 — [카카오페이지 메뉴](https://page.kakao.com/menu/10011/screen/84), [sitemapindex.xml](https://page.kakao.com/sitemap/sitemapindex.xml)
- 네이버 시리즈: 홈은 서버에서 HTML을 만들어 준다. 뷰어, 검색, 장르별 목록(`categoryProductList.series`)은 robots.txt로 막혀 있다 — [robots.txt](https://series.naver.com/robots.txt)
- 노벨피아: 무료 회차 본문과 작품평, 회차별 조회수를 가져오는 비공식 클라이언트가 있으나 인증 엔드포인트는 로그인 쿠키(`LOGINKEY`)를 요구하고, 뷰어 응답의 본문 필드는 암호화돼 있다고 README가 밝힌다 — [rumor-thrower/novelpia_api](https://github.com/rumor-thrower/novelpia_api)
- 투비컨티뉴드: robots.txt가 뷰어(`/ViewReact/*`), 서재, API를 막고 나머지는 허용한다. 시리즈 주소는 `https://tobe.aladin.co.kr/s/{번호}` 형식이다 — [robots.txt](https://tobe.aladin.co.kr/robots.txt)
- 포스타입: 홈에서 `/explore`, `/channels` 같은 탐색 경로가 로그인 없이 연결된다. 개별 포스트 주소(`/@채널/post/번호`)는 검색엔진에 노출돼 있다 — [포스타입 홈](https://www.postype.com/), [포스트 예](https://www.postype.com/@tdbehind/post/17158445)

### Inferences
- 리디에서 성인 인증 없이 모을 수 있는 최대 범위는 "목록 단계의 메타데이터 전부 + 비성인 작품의 키워드·리뷰"로 정리된다. BL 상위작의 97% 안팎이 성인 전용이라 키워드와 리뷰는 대부분 인증 뒤에 있다.
- 성인 전용 작품이라도 소개글에 작가가 직접 적은 키워드 줄(예: "* 작품 키워드: …", "#역키잡 …")이 들어 있는 경우가 있어, 목록 단계의 소개글만으로 키워드 일부를 얻을 수 있다(비성인 작품 한 건에서 관찰한 형식을 일반화한 추정).
- 무료 회차 본문은 모든 플랫폼에서 뷰어 경로가 robots.txt 차단 대상이므로, 자동 수집보다 사람이 직접 읽는 용도로 보는 편이 맞다.

### Gaps
- 포스타입, 투비컨티뉴드, 북팔, 봄툰, 레진코믹스의 작품 상세 화면에서 로그인 없이 보이는 항목(태그, 조회수, 댓글)을 직접 확인하지 못했다.
- 조아라의 조회수·선호작 수·댓글이 비로그인으로 보이는지 확인하지 못했다. robots.txt는 댓글 경로(`/book/comment/`)를 막고 있다.
- 카카오페이지의 작품 소개·키워드·댓글이 비로그인 API로 내려오는지 확인하지 못했다.

## 3. 리디의 BL 키워드 체계와 수집 경로

### Takeaway
리디는 작품마다 수십 개의 표준 키워드를 붙이고, 키워드는 `set_id`(BL 웹소설은 15)와 `tag_id`로 관리된다. 비성인 작품의 상세 페이지 JSON에서 키워드, 소개글, 평점, 리뷰를 한 번에 얻을 수 있다. 키워드 검색 화면 자체는 봇 차단에 걸려, 공식 분류 묶음 이름은 확인하지 못했다.

### Cited Findings
- BL 웹소설 홈의 "BL 키워드 검색" 구역은 `set_id=15`를 쓰고, 대표 태그 8개를 내려준다: 차원이동/영혼바뀜(2806), 연예계(2818), 게임물(2826), 집착공(2402), 후회공(2400), 다정수(2410), 도망수(2908), 연재중(3051) — [api.ridibooks.com/v2/views/33](https://api.ridibooks.com/v2/views/33?platform=web)
- 키워드 검색 주소 형식은 `/keyword-finder/bl?set_id=15&tag_ids={tag_id}&adult_exclude=n`이다 — [api.ridibooks.com/v2/views/33](https://api.ridibooks.com/v2/views/33?platform=web)
- `set_id=17`을 쓰는 BL 주소도 검색 결과에 나온다 — [ridibooks.com/bl?set_id=17](https://ridibooks.com/bl?set_id=17)
- 비성인 BL 웹소설 한 건에 붙은 키워드는 45개 안팎이다. 순서대로 판타지물, ~200화, 미남공, 동양풍, 시대물, 역키잡물, 피폐물, 사건물, 3인칭시점, 공시점, 수시점, 강공, 집착공, 연하공, 헌신공, 광공, 짝사랑공, 상처공, 존댓말공, 무심수, 미인수, 다정수, 연상수, 헌신수, 강수, 외유내강수, 우월수, 능력수, 차원이동/영혼바뀜, 오해/착각, 하극상, 사제관계, 나이차이, 서브공있음, 기다리면무료, 별점1000개이상, 리뷰1000개이상, 연재중, 평점4점이상, 그리고 출판사·레이블 이름이다 — [마교 교주를 애지중지 키웠다](https://ridibooks.com/books/945059008)
- 같은 페이지 JSON에 구매자 별점 분포(1~5점: 126, 65, 128, 391, 5,352), 구매자 평점 4.8, 구매자 리뷰 수 2,674, 전체 별점 수 10,912, 전체 리뷰 수 5,597, 리뷰 목록(별점, 구매자 여부, 공감 수, 스포일러 표시)이 들어 있다 — [같은 페이지](https://ridibooks.com/books/945059008)
- 소개글 안에 작가가 따로 적은 키워드 줄과 해시태그 줄(#무협빙의 #역키잡 #착각계 #능력다정수 #집착내숭공)이 있다 — [같은 페이지](https://ridibooks.com/books/945059008)
- 베스트 목록은 분류 번호 4150~4153, 기간(DAILY), 성인 옵션, 페이지당 60건을 조건으로 받는다 — [BL 웹소설 베스트](https://ridibooks.com/bestsellers/bl-webnovel)
- 리디 페이지는 Next.js로 만들어져 `<script id="__NEXT_DATA__">` 안에 화면 데이터 전체가 JSON으로 들어 있고, 검색 결과 페이지에서 제목·작가·출판사·소개글 전문·분류·성인 여부를 읽는 플러그인이 공개돼 있다 — [yume-script/ridi_book](https://github.com/yume-script/ridi_book)
- 리디 키워드를 BeautifulSoup으로 모아 분석한 학습용 저장소가 있다(2023-02 이후 갱신 없음) — [hunnypooh/analysis-ridibooks-keywords](https://github.com/hunnypooh/analysis-ridibooks-keywords)
- 리디 사이트맵은 책 주소를 `sitemap-books-1~10.xml.gz`로 나눠 제공하고 2026-12-06에 갱신됐다 — [sitemap.xml](https://ridibooks.com/sitemap.xml)
- 키워드 검색 화면 주소를 그대로 API 호스트에 붙인 요청은 404였다 — [시도한 주소](https://api.ridibooks.com/v2/keyword-finder/bl?set_id=15&adult_exclude=n)

### Inferences
- 한 작품의 키워드가 나열되는 순서를 보면 묶음은 대략 장르·배경(판타지물, 동양풍, 시대물) → 분량(~200화) → 전개·분위기(역키잡물, 피폐물, 사건물) → 시점 → 공 유형(…공) → 수 유형(…수) → 소재·관계(차원이동, 오해/착각, 하극상, 사제관계, 나이차이, 서브공있음) → 판매·평가 상태(기다리면무료, 별점·리뷰 수, 연재중, 평점) → 출판사·레이블로 보인다. 묶음 이름은 관찰 순서에서 짐작한 것이고 리디의 공식 이름이 아니다(추정).
- `set_id=15`가 BL 웹소설, `set_id=17`이 BL 소설 e북 묶음일 가능성이 높다(추정).
- 수집 경로는 "분류 목록 페이지 43쪽(BL 웹소설 2,580건) → 비성인 작품만 상세 페이지"가 가장 단순하다. 상세 페이지 한 번에 키워드·소개글·평점·리뷰 일부가 모두 들어 있다.
- "별점1000개이상", "리뷰1000개이상" 같은 키워드는 인기작을 고르는 필터로 쓸 수 있다.

### Gaps
- 키워드 검색 화면의 공식 분류 묶음 이름과 전체 태그 목록을 확인하지 못했다. 화면이 봇 차단에 걸렸고, 묶음 이름을 적은 2차 자료도 찾지 못했다. 사용자가 브라우저로 직접 열어 보면 바로 확인된다.
- 리뷰 전체를 페이지 단위로 내려주는 엔드포인트 주소와 로그인 필요 여부를 확인하지 못했다.
- 키워드 검색 결과 목록을 내려주는 API 주소를 확인하지 못했다.

## 4. 공개된 크롤러, 다운로더, 비공식 API 래퍼

### Takeaway
공식 콘텐츠 API를 공개한 플랫폼은 찾지 못했다. GitHub에는 조아라·문피아·노벨피아·리디용 비공식 도구가 2026년 하반기까지 갱신되고 있고, 카카오페이지·네이버 시리즈·포스타입·봄툰용은 소규모이거나 오래됐다.

### Cited Findings

| 플랫폼 | 저장소 | 수집 항목 | 마지막 push | 비고 |
|---|---|---|---|---|
| 조아라 | [re0nyaa/joara-sdk](https://github.com/re0nyaa/joara-sdk) | 검색, 베스트 랭킹, 상세(제목·작가·총 편수·줄거리), 회차 목록 | 2026-10-01 | 비로그인 게스트 토큰 자동 발급, 60초 캐시, 재시도 내장. npm 배포 |
| 조아라 | [Kamikadashi/joara_scraper](https://github.com/Kamikadashi/joara_scraper) | 회차 본문을 TXT·EPUB로 저장 | 2025-01-11 | Puppeteer. 기본 회차 간 대기 5초, CAPTCHA는 수동 처리 |
| 조아라 | [jaehoon-sim/joaraCrawler](https://github.com/jaehoon-sim/joaraCrawler) | 미확인(README 없음) | 2023-07-13 | 방치 |
| 문피아 | [re0nyaa/munpia-sdk](https://github.com/re0nyaa/munpia-sdk) | 검색, 실시간 TOP 100, 월간 랭킹, 작품 상세, 회차 메타데이터 | 2026-10-01 | REST 엔드포인트 직접 호출 |
| 문피아 | [sonjinho/munpia-watch-data](https://github.com/sonjinho/munpia-watch-data) | 투데이 베스트 순위(약 4시간마다), 누적 조회수, 선호작 수, 태그별 작품 수 | 2026-12-13 | 수집 결과 JSON을 저장소에 공개 |
| 문피아 | [show-um/munpia-cutline-tracker](https://github.com/show-um/munpia-cutline-tracker) | 투데이·신규 베스트 커트라인 | 2026-11-24 | 시간별 자동 수집 |
| 문피아 | [solv-dev/munpia-utility-extension](https://github.com/solv-dev/munpia-utility-extension) | 회차별 반응률·이탈률 등 분석 | 2026-10-15 | 크롬 확장 |
| 문피아 | [endells/munpia_free](https://github.com/endells/munpia_free) | 회차를 TXT·EPUB로 저장(릴리스 노트 기준) | 2026-10-28 | |
| 문피아 | [aubecompany/Munpia_Crawling](https://github.com/aubecompany/Munpia_Crawling) | 소설 정보 | 2025-06-27 | 설명 한 줄 |
| 노벨피아 | [CjangCjengh/NovelpiaDownloader](https://github.com/CjangCjengh/NovelpiaDownloader) | 소설을 EPUB·TXT로 저장 | 2026-06-27 | 별 87개. 로그인(이메일 또는 LOGINKEY) 필요 |
| 노벨피아 | [rumor-thrower/novelpia_api](https://github.com/rumor-thrower/novelpia_api) | 작품평, 회차별 조회수, 회차 목록, 무료 회차 본문, 일괄 내보내기 | 2026-07-08 | Rust. 비공개 엔드포인트를 역분석한 명세 포함. 기본 요청 간격 1~3초 |
| 노벨피아 | [re0nyaa/novelpia-sdk](https://github.com/re0nyaa/novelpia-sdk) | 검색(장르 태그, 조회순·추천순, 완결 여부), 큐레이션 | 2026-10-01 | 기본 주소 `https://novelpia.com/proc` |
| 노벨피아 | [zephirumwest/novelpia-tracker](https://github.com/zephirumwest/novelpia-tracker) | 첫 화·최신 화 조회수 | 2026-11-04 | |
| 노벨피아 | [mbayue/pia-scrap](https://github.com/mbayue/pia-scrap) | 글로벌판 작품을 EPUB로 | 2026-12-05 | 별 16개. global.novelpia.com 대상 |
| 리디 | [yume-script/ridi_book](https://github.com/yume-script/ridi_book) | 검색 결과의 제목·작가·출판사·소개글 전문·분류·성인 여부 | 2026-08-18 | `__NEXT_DATA__` JSON 파싱 |
| 리디 | [minhyungk/ridi_discount_db](https://github.com/minhyungk/ridi_discount_db) | 세트 도서 가격·할인 기간 | 2026-11-05 | 목록·상세 페이지를 매일 수집 |
| 리디 | [hunnypooh/analysis-ridibooks-keywords](https://github.com/hunnypooh/analysis-ridibooks-keywords) | 작품 키워드 | 2023-02-19 | 방치. BeautifulSoup |
| 리디 | [bizneskind-droid/ridibooks-epub](https://github.com/bizneskind-droid/ridibooks-epub) | 회차 본문을 EPUB로 | 2026-07-18 | 쿠키 없이는 무료 미리보기만. Cloudflare 보호가 있다고 밝힘 |
| 카카오페이지 | [kanga-ga/kakaopage-best-genre](https://github.com/kanga-ga/kakaopage-best-genre) | 실시간 인기 장르, 태그 | 2026-05-22 | Playwright |
| 카카오페이지 | [ehgowjd1-afk/kakaopage-tracker](https://github.com/ehgowjd1-afk/kakaopage-tracker) | 미확인(설명 없음) | 2026-12-13 | |
| 카카오페이지 | [hostkimjang/KakaoPage_Webtoon_Info_Crawling](https://github.com/hostkimjang/KakaoPage_Webtoon_Info_Crawling) | 웹툰 정보 | 2023-08-27 | 방치 |
| 네이버 시리즈 | [hanulis/Naver_Series_Novel_Info_Crawling](https://github.com/hanulis/Naver_Series_Novel_Info_Crawling) | 소설 정보 | 2025-03-30 | 설명 한 줄 |
| 네이버 시리즈 | [Daniel-923/Naver_Series_Info_HashTag](https://github.com/Daniel-923/Naver_Series_Info_HashTag) | 제목·줄거리(해시태그 추천 모델용) | 2022-12-20 | 방치 |
| 포스타입 | [yitiaokw/postype-reader](https://github.com/yitiaokw/postype-reader) | 개별 포스트를 기기 안에 보관 | 2026-11-29 | 해외 독자용 개인 보관 도구 |
| 레진코믹스 | [ImSejin/lezhin-comics-downloader](https://github.com/ImSejin/lezhin-comics-downloader) | 웹툰 회차 이미지 | 2026-12-11 | 별 68개 |
| 레진코믹스 | [ErnestoArtigas/lezhin-api](https://github.com/ErnestoArtigas/lezhin-api) | 내 서재 작품의 회차 수 등 | 2026-08-16 | 로그인 서재 대상. 내부 API가 일부만 돌려줘 Selenium 병행 |
| 봄툰 | [mamome2021/bomtoontwext](https://github.com/mamome2021/bomtoontwext) | 대만판(bomtoon.tw) 만화 | 2025-06-29 | 한국판 아님 |

- 카카오페이지 웹은 BFF(프런트엔드 전용 백엔드) 구조를 적용했다고 카카오엔터테인먼트 기술 블로그가 2022-03-10에 소개했다 — [카카오엔터 기술 블로그](https://tech.kakaoent.com/front-end/2022/220310-kakaopage-bff/)
- 카카오 개발자 포럼의 담당자는 작품 주소의 OG 태그(제목·이미지·설명)만 다루는 것은 일반적으로 문제가 없어 보인다고 답했고, 운영 정책은 카카오페이지 고객센터에 물으라고 안내했다(2026-05-28) — [Kakao DevTalk](https://devtalk.kakao.com/t/og/149959)

### Inferences
- 메타데이터 수집용으로 바로 쓸 만한 것은 조아라·문피아·노벨피아의 SDK 세 개(같은 작성자, 2026-10 갱신)와 리디의 `__NEXT_DATA__` 파싱 방식이다. BL 자료가 목적이면 조아라 SDK와 리디 방식이 우선이다.
- 본문 다운로더는 대부분 로그인 쿠키를 요구하거나 CAPTCHA·암호화·캔버스 렌더링 같은 장벽을 만난다. 본문 대량 수집은 기술적으로도 약관상으로도 부담이 크다.
- 카카오페이지의 데이터 통신은 GraphQL 방식으로 알려져 있으나, 이번 조사에서 엔드포인트 주소와 질의 형식은 확인하지 못했다(추정).

### Gaps
- 조아라 SDK가 BL 장르를 어떤 분류 코드로 조회하는지, 실제로 지금 동작하는지 실행해 보지 않았다.
- 포스타입·투비컨티뉴드·북팔용 수집 도구는 찾지 못했다. 포스타입 저장소 몇 개(HQ-POSTYPE-SEARCH, hq-postype-archive)는 README가 없어 내용을 알 수 없었다.
- 공식 개발자 문서나 RSS를 제공하는 플랫폼은 찾지 못했다. 포스타입 robots.txt는 `/feed` 경로를 막고 있다.
- velog·tistory의 플랫폼별 크롤링 글은 검색에서 쓸 만한 것이 나오지 않았다.

## 5. robots.txt와 이용약관의 자동 수집 규정

### Takeaway
거의 모든 플랫폼이 뷰어(본문)와 API 경로를 robots.txt로 막고, 작품 상세·목록은 열어 둔다. 네이버 웹소설과 노벨피아는 일반 봇에 전체를 막는다. 약관에서 자동 수집 금지를 명시한 것을 확인한 곳은 리디, 네이버, 포스타입이다.

### Cited Findings

robots.txt(2026-12-13 직접 확인)

| 플랫폼 | 일반 봇(`User-agent: *`) 규정 | 사이트맵 | 출처 |
|---|---|---|---|
| 리디 | `/api/`, `/sections/`, `/payment/`, `/account/`, `/order/`, `/shop/api/` 등 차단. Bytespider는 전체 차단, meta-externalagent는 `/keyword-finder/`도 차단 | `sitemap.xml` | [robots.txt](https://ridibooks.com/robots.txt) |
| 조아라 | `/viewer/`, `/sviewer/`, `/book/comment/`, `/freeboard/`, `/mypage/`, `/policy/` 등 26개 경로 차단 | `sitemap.xml`(정적 페이지 95개뿐, 작품 주소 없음) | [robots.txt](https://www.joara.com/robots.txt), [sitemap.xml](https://www.joara.com/sitemap.xml) |
| 문피아 | `/`, `/search`, `/novel/detail/` 허용, `/novel/viewer/` 차단 | `sitemap/sitemap-index.xml`(연재·전자책·EPUB) | [robots.txt](https://www.munpia.com/robots.txt) |
| 네이버 시리즈 | `/` 허용. `/viewer`, `/search`, `/novel/categoryProductList.series`, `/my/*`, `/cart` 차단 | 없음 | [robots.txt](https://series.naver.com/robots.txt) |
| 네이버 웹소설 | `Disallow: /`(전체 차단) | 없음 | [robots.txt](https://novel.naver.com/robots.txt) |
| 카카오페이지 | `/viewer`, `/store/kakaopage/webseries/viewer` 차단 | `sitemap/sitemapindex.xml` | [robots.txt](https://page.kakao.com/robots.txt) |
| 포스타입 | `/api/`, `/feed`, `/*/feed`, `/content`, `/editor/`, `/auth/` 등 차단. GPTBot, ClaudeBot, anthropic-ai, Google-Extended, CCBot, Bytespider 등 AI 수집 봇 30여 종은 전체 차단 | `sitemap-recent.xml`, `sitemap-promoted.xml`(전자는 요청 시 404) | [robots.txt](https://www.postype.com/robots.txt) |
| 투비컨티뉴드 | `/ViewReact/*`, `/library`, `/mypage`, `/api`, `/auth` 등 차단, 나머지 허용 | `ucl_editor/sitemap/sitemap.xml` | [robots.txt](https://tobe.aladin.co.kr/robots.txt) |
| 노벨피아 | `Disallow: /`(전체 차단). Googlebot·Yeti·Daum 등 검색 봇만 허용하되 `/proc/`, `/json/`, `/api/`, `/viewer/` 차단 | 없음 | [robots.txt](https://novelpia.com/robots.txt) |
| 북팔 | `/view`, `/mypage` 차단, 나머지 허용 | 없음 | [robots.txt](https://www.bookpal.co.kr/robots.txt) |
| 봄툰 | `/api/`, `/viewer/`, `/my/`, `/payment/`, `/comment/my` 등 차단 | `sitemap.xml` | [robots.txt](https://www.bomtoon.com/robots.txt) |
| 레진코믹스 | `/*/login`, `/*/payment`, `/*/library`, `/*/tags`, `/*/challenge/comics` 등 차단 | 없음 | [robots.txt](https://www.lezhin.com/robots.txt) |

이용약관
- 리디 이용약관 v5.1은 회사가 명시적으로 허용하지 않은 "매크로, 스크립트, 봇, 스크래핑 등 자동화된 수단"으로 특정 행위를 반복하는 것을 금지 행위로 든다 — [리디 이용약관](https://policy.ridi.com/legal/terms/)
- 네이버 이용약관은 사전 허락 없이 매크로·로봇·스파이더·스크래퍼 같은 자동화 수단으로 서비스에 게재된 게시물 등을 수집하는 행위와, 이를 막는 기술적 조치를 무력화하는 행위를 금지한다 — [네이버 이용약관](https://policy.naver.com/policy/service.html)
- 포스타입 이용약관은 사이트·앱의 콘텐츠와 회원 정보, 화면 구성 일체의 무단 복제·전송·배포·스크래핑을 저작권법과 콘텐츠산업 진흥법에 따라 금지한다고 적고, 사전 승인 없이 에이전트·스크립트·스파이더 등 자동화 수단으로 서비스를 이용하거나 서버에 과도한 부하를 주는 행위도 금지한다 — [포스타입 이용약관](https://www.postype.com/tos)
- 레진코믹스 이용약관에서는 크롤링·스크래핑·로봇·자동화·매크로 낱말이 검색되지 않았고, 다른 회원의 개인정보를 무단 수집하는 행위를 금지하는 조항만 확인됐다 — [레진코믹스 이용약관](https://www.lezhin.com/ko/policy/terms)
- 약관을 어긴 수집은 데이터 자체의 적법성과 별개로 서비스 제공자에 대한 계약 위반(민사 책임)이 될 수 있다는 법률 해설이 있다 — [혁신의숲 리포트](https://www.innoforest.co.kr/report/NS00000366/)
- 호출 한도를 공개한 플랫폼은 찾지 못했다. 비공식 도구들이 스스로 둔 기본값은 요청 간격 1~3초(노벨피아), 회차 간 5초(조아라), 응답 캐시 60초(SDK)다 — [rumor-thrower/novelpia_api](https://github.com/rumor-thrower/novelpia_api), [Kamikadashi/joara_scraper](https://github.com/Kamikadashi/joara_scraper), [re0nyaa/joara-sdk](https://github.com/re0nyaa/joara-sdk)

### Inferences
- 리디의 분류·베스트·작품 상세 페이지는 robots.txt 차단 대상이 아니지만, 약관이 허용받지 않은 자동화 반복을 금지하므로 대량 자동 수집은 약관 위반 소지가 있다. 소량을 천천히, 개인 학습용으로 읽는 수준에 머무는 편이 안전하다.
- 리디의 `api.ridibooks.com`에는 robots.txt가 없다(404). 본 사이트의 `/api/` 차단 취지를 고려하면 API를 직접 두드리는 방식은 피하는 편이 맞다.
- 포스타입은 AI 수집 봇을 이름으로 막고 약관에 스크래핑 금지를 적어 둔, 가장 방어적인 곳이다. AI 영상 제작용 참고 자료를 여기서 자동으로 모으는 것은 권하기 어렵다.
- 수집한 소개글·본문을 그대로 영상이나 대본에 옮기면 약관과 별개로 저작권 문제가 된다. 구조와 유형을 배우는 용도로만 쓰는 것이 전제다.

### Gaps
- 조아라, 문피아, 카카오페이지, 투비컨티뉴드, 노벨피아, 북팔, 봄툰의 약관 문구를 확인하지 못했다. 약관 화면이 자바스크립트로 그려지거나 주소를 찾지 못했다. 카카오페이지 약관 주소는 [page.kakao.com/policy/terms/2022-11-11](https://page.kakao.com/policy/terms/2022-11-11)이나 본문을 받지 못했다.
- 각 플랫폼의 실제 요청 차단 기준(분당 횟수 등)은 공개 자료가 없다.

## 6. 본문 대신 메타데이터만 대량 수집하는 방법의 현실성

### Takeaway
리디에서는 현실적이다. 로그인 없이 목록 페이지 수백 쪽만 읽어도 BL 작품 수천~수만 건의 소개글, 하위 장르, 별점 분포, 회차 수를 얻는다. 키워드와 리뷰는 비성인 작품에서만 얻을 수 있어, 기승전결 학습에는 소개글이 주 재료가 된다.

### Cited Findings
- 리디 BL 웹소설 분류는 2,580건이 60건씩 43쪽으로 끝난다 — [분류 4150](https://ridibooks.com/category/books/4150)
- BL 소설 e북(21,897건), BL 웹툰(6,191건), BL 만화 e북(9,100건) 분류는 `maxPage`가 100으로 표시된다. 60건씩이면 한 정렬 기준으로 6,000건까지만 넘겨 볼 수 있다는 뜻이다 — [분류 4100](https://ridibooks.com/category/books/4100), [분류 4250](https://ridibooks.com/category/books/4250), [분류 4200](https://ridibooks.com/category/books/4200)
- 목록 한 쪽의 JSON에 성인 전용 작품까지 소개글과 별점 분포가 들어 있다 — [BL 웹소설 베스트](https://ridibooks.com/bestsellers/bl-webnovel)
- BL 웹소설 베스트는 200위까지, 정렬 기준은 일간 등 기간별로 제공된다 — [BL 웹소설 베스트](https://ridibooks.com/bestsellers/bl-webnovel)
- 리디 홈 API에는 실시간 랭킹, 기다리면 무료, 완결 추천작, 신작 구역이 따로 있어 "많이 읽히는 작품" 목록을 여러 각도로 얻을 수 있다 — [api.ridibooks.com/v2/views/33](https://api.ridibooks.com/v2/views/33?platform=web)
- 문피아는 순위·조회수·선호작 수·태그 통계를 매일 모아 공개하는 저장소가 있어, 내려받기만 해도 랭킹 추이를 볼 수 있다 — [sonjinho/munpia-watch-data](https://github.com/sonjinho/munpia-watch-data)
- 조아라는 비공식 SDK로 검색 결과를 차례로 훑으며 제목·작가·총 편수·줄거리를 받을 수 있다고 한다 — [re0nyaa/joara-sdk](https://github.com/re0nyaa/joara-sdk)
- 문피아(10,751건), 투비컨티뉴드(25,385건), 봄툰(comic 8,989건, novel 27,127건), 리디, 카카오페이지는 사이트맵으로 작품 주소 전체 목록을 공개한다 — [문피아](https://www.munpia.com/sitemap/sitemap_pl_serial.xml), [투비컨티뉴드](https://tobe.aladin.co.kr/ucl_editor/sitemap/sitemap_tobelogseries_1.xml), [봄툰](https://www.bomtoon.com/sitemap.xml), [리디](https://ridibooks.com/sitemap.xml), [카카오페이지](https://page.kakao.com/sitemap/sitemapindex.xml)

### Inferences
- 리디 BL 웹소설 전체(2,580건)의 메타데이터는 목록 43쪽, BL 네 분류에서 넘겨 볼 수 있는 최대치(2,580 + 6,000 × 3 = 약 2만 건)는 약 350쪽 요청이면 된다. 쪽당 몇 초씩 쉬어도 한 시간 안쪽이다(목록 구조에서 계산한 추정).
- 6,000건 한도를 넘는 분류는 하위 분류(예: BL 웹소설의 4151~4153)나 정렬 기준을 바꿔 가며 나눠 읽으면 더 채울 수 있을 것으로 보인다(확인하지 않은 추정).
- 스토리 구조 학습이 목적이라면 2만 건 전부보다 "베스트 200위 + 별점·리뷰 1,000개 이상 작품"처럼 인기작 수백 건을 고르는 편이 효율적이다. 별점 분포가 목록에 있어 이 선별을 목록 단계에서 끝낼 수 있다.
- 소개글에는 설정·인물 관계·갈등의 출발점이 압축돼 있고 작가가 적은 키워드 줄이 섞여 있어, 본문 없이도 캐릭터 유형과 도입부 구도를 배우는 데 쓸 수 있다. 반전·결말은 소개글에 없으므로 리뷰(스포일러 표시 리뷰 포함)나 플랫폼 밖 줄거리 정리로 보완해야 한다.
- 사이트맵은 주소 목록일 뿐 장르 정보가 없어, BL만 고르려면 결국 각 주소를 열어야 한다. BL 전용 분류가 있는 리디와 달리 문피아·투비컨티뉴드·봄툰은 효율이 떨어진다.

### Gaps
- 리디 하위 분류별 건수와, 정렬·필터 조합으로 6,000건 한도를 실제로 넘길 수 있는지 확인하지 못했다.
- 조아라·카카오페이지·포스타입에서 BL만 골라 메타데이터를 받는 구체적 경로(분류 코드, 요청 형식)를 확인하지 못했다.
- 성인 전용 작품의 키워드를 로그인 없이 얻는 경로는 찾지 못했다(목록 JSON에는 키워드 필드가 없다).

## 7. 플랫폼 밖에서 줄거리와 캐릭터 정보를 얻을 수 있는 한국어 자료원

### Takeaway
나무위키 작품 문서, 더쿠 BL 게시판, 디시인사이드 갤러리, 다음 카페 추천글, 리디 자체의 추천 글과 어워즈, 알라딘 BL 분류의 책 소개가 후보다. 나무위키·더쿠·디미토리는 자동 요청을 403으로 막고 있어, 사람이 브라우저로 읽는 자료로 봐야 한다.

### Cited Findings
- 나무위키 robots.txt는 일반 봇에 문서 경로(`/w/`), 검색, 역링크 등을 허용하고 그 밖은 막는다. 다만 자동 요청으로 문서를 열자 403이 돌아왔다 — [robots.txt](https://namu.wiki/robots.txt), [요청한 문서](https://namu.wiki/w/디리토)
- 나무위키에는 플랫폼 문서(글리프, 포스타입)와 장르 문서(야오이)가 있다. 야오이 문서는 한국에서 '야오이 소설'이라는 이름이 BL로 대체됐다고 설명한다 — [글리프(플랫폼)](https://namu.wiki/w/%EA%B8%80%EB%A6%AC%ED%94%84(%ED%94%8C%EB%9E%AB%ED%8F%BC)), [포스타입](https://namu.wiki/w/%ED%8F%AC%EC%8A%A4%ED%83%80%EC%9E%85), [야오이](https://namu.wiki/w/%EC%95%BC%EC%98%A4%EC%9D%B4)
- 나무위키 내용을 옮긴 미러 사이트에 BL 장르 개요 문서가 있다 — [thewiki.kr BL](https://thewiki.kr/w/BL), [thewiki.kr BL물](https://thewiki.kr/w/BL물)
- 더쿠에는 BL 게시판(`theqoo.net/bl`)이 있고 개별 글 주소가 검색엔진에 노출된다. 상업 BL 작품을 다루는 말머리와 장문 추천·리뷰 글, 리맨물·스포츠물·게임물 같은 소재 구분을 소개하는 글이 있다(검색 결과 요약 기준) — [더쿠 BL 글 1](https://theqoo.net/bl/4431159192), [더쿠 BL 글 2](https://theqoo.net/bl/2379415741), [더쿠 BL 글 3](https://theqoo.net/bl/487219219)
- 더쿠 robots.txt는 검색 색인은 허용하고 AI 학습은 불허한다는 신호(`search=yes, ai-train=no`)를 걸고, GPTBot·ClaudeBot 등 AI 수집 봇을 차단한다. 자동 요청으로 글을 열자 403이 돌아왔다 — [robots.txt](https://theqoo.net/robots.txt)
- 디미토리는 robots.txt 요청부터 Cloudflare 차단 화면(403)을 돌려준다 — [디미토리 robots.txt](https://www.dmitory.com/robots.txt)
- 디시인사이드 robots.txt(v2.1.2)는 AI 학습용 크롤러(GPTBot, ClaudeBot, anthropic-ai, CCBot 등)를 전체 차단하고, 그 밖의 봇에는 일부 갤러리를 빼고 허용하며 갤러리 목록 사이트맵을 제공한다 — [robots.txt](https://gall.dcinside.com/robots.txt)
- 다음 카페에 덜 알려진 BL 작품을 모아 소개한 추천글이 공개돼 있다(2017년 무렵) — [다음 카페 추천글](https://m.cafe.daum.net/ok1221/9fQk/58495)
- 리디는 자체 블로그 추천 글, 연간 어워즈(BL 소설·BL 만화 부문), BL 라인업 이벤트 페이지를 공개한다 — [리디 블로그 추천](https://ridibooks.com/blog/recommendation/52), [리디 어워즈](https://ridibooks.com/awards/vote/47), [BL소설 라인업](https://ridibooks.com/event/76128)
- 알라딘은 BL 분류에 종이책·전자책을 올려 두고 있으나 줄거리 정리는 거의 없다(검색 결과 요약 기준) — [알라딘 BL 분류](https://www.aladin.co.kr/shop/wbrowse.aspx?CID=193377)
- 웹툰가이드에는 BL 웹툰 추천 게시판이 있다 — [웹툰가이드 BL 추천](https://www.webtoonguide.com/en/board/toonga_bl/1000)
- 장르 배경을 설명하는 기사로 주간경향의 여성향 BL 해설(2021), W코리아의 BL 대중화 기사, 코리아타임스의 BL 드라마화 기사(2022)가 있다 — [주간경향](https://weekly.khan.co.kr/article/202101181053301), [W코리아](https://www.wkorea.com/?p=198800), [코리아타임스](https://www.koreatimes.co.kr/www/art/2022/04/688_326792.html)
- '시맨틱 에러' 흥행 뒤 원작 웹소설·웹툰 정주행이 늘고 BL이 대중적 관심을 받았다는 보도가 있다 — [아이뉴스24](https://www.inews24.com/view/1461675)

### Inferences
- 기승전결과 반전 지점을 배우려면 나무위키의 개별 작품 문서(줄거리·등장인물·설정 항목)가 가장 직접적이다. 리디 베스트에서 뽑은 인기작 제목으로 나무위키를 검색하는 순서가 효율적이다. 드라마·웹툰으로 옮겨진 작품일수록 문서가 자세할 가능성이 높다(추정).
- 더쿠 BL 게시판의 추천·리뷰 글은 독자가 무엇을 재미로 꼽는지(관계성, 캐릭터 유형, 전개)를 보여 주는 반응 자료로 쓸 수 있다.
- 세 커뮤니티 모두 자동 수집을 막거나 AI 학습용 수집을 거부한다고 밝히고 있으므로, 자동 수집 대상이 아니라 사람이 골라 읽는 자료로 다뤄야 한다.

### Gaps
- 나무위키의 한국 BL 소설 분류 문서 주소와 문서 수를 확인하지 못했다(자동 요청 403, 검색에서도 분류 페이지가 나오지 않음).
- 디미토리 BL 관련 게시판의 구성과 비로그인 열람 범위를 확인하지 못했다(Cloudflare 차단).
- 디시인사이드에서 BL을 다루는 갤러리 이름과 주소를 특정하지 못했다.
- 더쿠 BL 게시판의 말머리 구성과 비로그인 열람 범위는 검색 결과 요약으로만 확인했고 직접 열어 보지 못했다.
