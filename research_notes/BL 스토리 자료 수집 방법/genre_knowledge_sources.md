# BL 장르 지식을 이미 정리해 둔 자료원과 수집 방법 (기준: 2026년 12월 13일)

조사 메모
- 표기 규칙: "직접 열람"은 2026-12-13에 해당 페이지를 직접 열어 확인한 내용이다. "검색 요약"은 검색 결과 요약에서만 확인했고 원문을 열지 못한 내용이다.
- 접근 방법에 관한 공통 관찰: 자동 수집 도구(WebFetch)로는 ridibooks.com, tvtropes.org, fanlore.org, thewiki.kr, theqoo.net이 모두 HTTP 403으로 막혔다. 같은 페이지를 일반 브라우저(Claude 앱 내 브라우저)로 열면 리디, TV Tropes, Fanlore, 나무위키는 정상 표시되었다. novelupdates.com은 브라우저에서도 Cloudflare 보안 확인 화면(403)이 떴고, ちるちる 상세 검색은 로그인 화면으로 넘어갔다.
- 글자 수는 브라우저에서 `document.body.innerText.length`로 잰 값이다. 나무위키는 사이드바·푸터가 약 590자 포함된다(없는 문서의 404 화면이 587~590자였다). 접힌 영역은 빠질 수 있으므로 대략치로 본다.
- 조사 도중 "한국어 자료 우선" 제약이 해제되어, 영어·일본어·중국어·태국어 자료원도 같은 비중으로 찾았다.

## 1. 한국 BL 플랫폼(특히 리디)의 키워드 분류 체계는 어떻게 구성되어 있고, 전체 목록은 어디에 공개되어 있으며 몇 개인가

### Takeaway
리디의 "BL 키워드 검색" 페이지가 공식 키워드 목록 그 자체이며, 로그인 없이 한 페이지에 전부 나온다. BL 소설 탭은 6개 묶음 163개(판매·가격·평점 필터 19개를 빼면 이야기 관련 144개), BL 웹툰/만화 탭은 5개 묶음 141개다.

### Cited Findings

리디 BL 소설 키워드 (직접 열람, 전체 목록)
- 페이지 제목은 "BL 키워드 검색 - 리디"이고, 상단에 "BL 소설"과 "BL 웹툰/만화" 두 탭이 있다. 소설 탭 주소는 `set_id=15`, 만화 탭은 `set_id=17`이다 — [리디 BL 키워드 검색(소설)](https://ridibooks.com/keyword-finder/bl?set_id=15)
- 소설 탭의 묶음과 개수: 장르 14, 관계 20, 인물(공) 32, 인물(수) 37, 소재 25, 분위기/기타 35. 합계 163개 — [리디 BL 키워드 검색(소설)](https://ridibooks.com/keyword-finder/bl?set_id=15)
- 장르(14): 가이드버스, 헌터물, 현대물, 시대물, SF/미래물, 동양풍, 서양풍, 판타지물, OO버스, 오메가버스, 추리/스릴러, 미스터리/오컬트, 학원/캠퍼스물, 궁정물 — [리디 BL 키워드 검색(소설)](https://ridibooks.com/keyword-finder/bl?set_id=15)
- 관계(20): 소꿉친구, 친구>연인, 동거/배우자, 첫사랑, 재회물, 라이벌/열등감, 배틀연애, 애증, 하극상, 계약, 원나잇, 스폰서, 금단의관계, 사제관계, 신분차이, 나이차이, 다공일수, 서브공있음, 서브수있음, 리버스 — [리디 BL 키워드 검색(소설)](https://ridibooks.com/keyword-finder/bl?set_id=15)
- 인물(공)(32): 미남공, 미인공, 다정공, 울보공, 대형견공, 순진공, 귀염공, 호구공, 헌신공, 강공, 냉혈공, 능욕공, 무심공, 능글공, 까칠공, 츤데레공, 초딩공, 집착공, 광공, 개아가공, 복흑/계략공, 연하공, 재벌공, 황제공, 후회공, 사랑꾼공, 순정공, 짝사랑공, 상처공, 절륜공, 천재공, 존댓말공 — [리디 BL 키워드 검색(소설)](https://ridibooks.com/keyword-finder/bl?set_id=15)
- 인물(수)(37): 미남수, 병약수, 미인수, 다정수, 순진수, 명랑수, 적극수, 소심수, 잔망수, 허당수, 평범수, 호구수, 헌신수, 강수, 냉혈수, 까칠수, 츤데레수, 외유내강수, 단정수, 무심수, 우월수, 군림수, 유혹수, 계략수, 떡대수, 재벌수, 연상수, 중년수, 임신수, 순정수, 짝사랑수, 상처수, 굴림수, 도망수, 후회수, 능력수, 얼빠수 — [리디 BL 키워드 검색(소설)](https://ridibooks.com/keyword-finder/bl?set_id=15)
- 소재(25): 구원, 차원이동/영혼바뀜, 역키잡물, 대학생, 회귀물, 전생/환생, 초능력, 인외존재, 복수, 질투, 오해/착각, 감금, SM, 외국인, 왕족/귀족, 연예계, 조직/암흑가, 스포츠, 리맨물, 사내연애, 전문직물, 정치/사회/재벌, 할리킹, 게임물, 키잡물 — [리디 BL 키워드 검색(소설)](https://ridibooks.com/keyword-finder/bl?set_id=15)
- 분위기/기타(35) 가운데 이야기 관련 16개: 코믹/개그물, 달달물, 삽질물, 일상물, 힐링물, 시리어스물, 피폐물, 사건물, 성장물, 잔잔물, 애절물, 하드코어(분위기 12), 3인칭시점, 공시점, 수시점(시점 3), 해외소설(1). 나머지 19개는 판매·연재 상태(10%할인, 기다리면무료, 단행본, 연재중, 연재완결), 평점·리뷰·별점 구간 7개, 가격 구간 5개, 권수 2개다 — [리디 BL 키워드 검색(소설)](https://ridibooks.com/keyword-finder/bl?set_id=15)
- 과제 예시에 있던 "능력공", "수인물", "오피스물"은 소설 탭 목록에 없다. 가까운 키워드는 능력수, 인외존재, 리맨물·사내연애다 — [리디 BL 키워드 검색(소설)](https://ridibooks.com/keyword-finder/bl?set_id=15)

리디 BL 웹툰/만화 키워드 (직접 열람, 전체 목록)
- 묶음과 개수: 소재/관계 24, 인물(공) 32, 인물(수) 38, 분위기/기타 27, BL브랜드 20. 합계 141개 — [리디 BL 키워드 검색(만화)](https://ridibooks.com/keyword-finder/bl?set_id=17)
- 소재/관계(24): 현대극, 역사/시대, BL판타지/SF, 학원/캠퍼스, 오피스, ㅇㅇ버스, 연예계, 흡혈귀, 리버시블, 친구관계, 금단의관계, 사제관계, 계약/주종관계, 배틀연애, 삼각관계, 원나잇, 짝사랑, 첫사랑, 동거물, 오래된연인, 다공일수, 인외존재, 소꿉친구, 재회물 — [리디 BL 키워드 검색(만화)](https://ridibooks.com/keyword-finder/bl?set_id=17)
- 만화 탭에만 있는 인물 키워드: 공 쪽은 난폭공, 반항공, 연상공, 평범공, 키작공, 헤테로공. 수 쪽은 감자수, 공이었수, 능글수, 문란수, 반항수, 연하수, 햇살수 — [리디 BL 키워드 검색(만화)](https://ridibooks.com/keyword-finder/bl?set_id=17)
- 만화 탭 분위기 키워드: 잔잔함, 피폐함, 달달BL, 진지BL, 개그/코믹BL, 소프트BL, 하드BL, 해외BL, 한국BL, 소설원작, 단편모음, 동인지 — [리디 BL 키워드 검색(만화)](https://ridibooks.com/keyword-finder/bl?set_id=17)

리디 키워드 검색의 구조와 수집 방법
- 리디 고객센터는 키워드 검색을 "장르, 배경, 소재, 관계, 주인공 타입, 전체 분위기" 기준으로 콘텐츠를 찾는 기능이라고 설명하며, 웹툰, BL 웹툰, 로맨스/로판 웹소설, BL 웹소설, 판타지/무협 웹소설과 각 e북에 따로 제공한다 — [리디 고객센터 "키워드 검색"](https://ridihelp.ridibooks.com/support/solutions/articles/154000207730-%ED%82%A4%EC%9B%8C%EB%93%9C-%EA%B2%80%EC%83%89)
- 키워드마다 숫자 ID가 있고 주소 매개변수로 드러난다. 예: 연예계 2818, 키잡물 2828, 떡대수 2899, 수시점 2928, 단행본 3126. 여러 키워드를 `tag_ids`로 겹쳐 고르고 `order=review_cnt` 같은 정렬도 주소로 지정된다 — [리디 키워드 검색(연예계)](https://ridibooks.com/keyword-finder/bl?from=bl-novel&set_id=15&tag_ids%5B%5D=2818), [리디 키워드 검색(키잡물)](https://ridibooks.com/keyword-finder/bl?set_id=15&page=1&tag_ids=2828-%ED%82%A4%EC%9E%A1%EB%AC%BC), [리디 키워드 검색(복수 키워드·정렬)](https://ridibooks.com/keyword-finder/bl?set_id=15&tag_ids=3908-10%25%ED%95%A0%EC%9D%B8&tag_ids=3429-%EB%B3%84%EC%A0%90100%EA%B0%9C%EC%9D%B4%EC%83%81&order=review_cnt&page=2&adult_exclude=n)
- 수집 방법: 무료, 로그인 불필요. 브라우저로 열면 키워드 전체가 한 화면의 글자로 나오므로 "페이지 저장" 한 번이면 끝난다. 자동 수집 도구로는 HTTP 403이 났다. 페이지 하단 표기는 "© RIDI Corp."이며 공개 라이선스 표기는 없다 — [리디 BL 키워드 검색(소설)](https://ridibooks.com/keyword-finder/bl?set_id=15)

키워드 체계를 설명·분석한 2차 자료
- 씨네21 "BL 은어 사전"(2022-03-17, 김아리영)은 세계관 3개(네임버스, 센티넬버스, 오메가버스), 공·수 키워드 8개(대형견공, 후회공, 초딩공, 계략공, 잔망수, 외유내강수, 굴림수, 능력수), 기타(배틀연애, 리버스/리버서블)를 한 줄 정의와 함께 정리했다. 무료 기사 — [씨네21](https://cine21.com/news/view/?mag_id=99755)
- 노희영·박지훈(2024), 「BL콘텐츠 특성에 대한 탐색적 연구 - 리디의 BL웹툰 메타데이터를 중심으로」, 『만화애니메이션연구』 74호, 255~290쪽. 2012~2023년 리디 BL 웹툰의 원작 여부, 발행일, 성인 등급, BL 키워드를 기술통계로 분석했고 최빈 키워드는 현대극, 짝사랑, 달달BL, 다정공, 미인수였다 — [KCI](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003069542)
- 김예지(2024), 「BL 문화에서 키워드가 가지는 정형성: '광공' 키워드를 중심으로」, 『비교문학』 94호(검색 요약) — [KCI](https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART003133989)
- 엄채민(2026), 「한국 BL 웹소설 속 '후회공'물의 서사구조와 멜랑콜리아 연구」, 『대중서사연구』 32권 2호(검색 요약) — [KCI](https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART003357339)
- 「웹소설 키워드를 통한 이용 독자 내적 욕구 및 특성 파악」, 『한국정보통신학회논문지』 24권 2호(2020), 158~165쪽. 리디북스 등의 키워드를 빈도순으로 정리했다(검색 요약). PDF 무료 공개 — [KoreaScience PDF](https://www.koreascience.or.kr/article/JAKO202005653789483.pdf)
- 포스타입 "BL웹소설 작가 길잡이"(비엘자까, 2024-07-09)는 가장 먼저 리디 BL 탭의 "BL키워드 검색"과 인기 키워드를 분석하라고 권하고, 메이저 소재로 회귀·빙의·환생, 오메가버스, 가이드버스, 게임물, 연예계·아이돌물, 헌터물, 서양풍을 든다. 회당 500P 유료 — [포스타입](https://www.postype.com/@bljjakkka/post/17132171)
- 커뮤니티 정리글: 더쿠 BL 게시판의 장르 용어 정리글(리맨물, 스포츠물, 게임물 등. 작성자 스스로 기준은 사람마다 다르다고 밝힘. 검색 요약, 자동 수집은 403), 인스티즈 "BL 키워드&용어 정리"(제목만 확인) — [더쿠](https://theqoo.net/bl/2379415741), [인스티즈](https://www.instiz.net/name/38648184)

### Inferences
- 리디 소설 탭 144개(이야기 관련)와 만화 탭의 고유 키워드 20여 개를 합치면, 한국 상업 BL의 공·수 유형, 관계, 세계관, 분위기 축은 160~170개 안에서 거의 다 잡힌다. 초보자에게는 이 한두 페이지가 가장 값싼 출발점이다.
- 키워드 이름만 있고 정의는 없으므로, 정의는 나무위키 "공수(동인)" 문서(2번 질문)와 씨네21 기사로 채워야 한다.
- 키워드 ID와 정렬 매개변수가 주소에 드러나므로, 키워드별 인기작 목록도 같은 페이지 구조로 볼 수 있다(작품 수집은 다른 조사 범위).

### Gaps
- 리디 이용약관에서 키워드 목록·검색 결과의 자동 수집을 어떻게 규정하는지는 확인하지 못했다.
- 카카오페이지, 네이버 시리즈, 조아라, 봄툰, 레진, 미스터블루의 BL 키워드 체계는 조사하지 못했다. 미스터블루는 작품에 "#오메가버스" 같은 태그를 쓴다는 정도만 검색 요약에서 보았다 — [미스터블루](https://m.mrblue.com/novel/detail/E000114296)
- 리디 키워드 체계가 언제 개편되었는지(연혁)는 찾지 못했다.

## 2. 나무위키의 BL 관련 문서 구성과 분량, 라이선스, 덤프·API, 자동 수집 정책

### Takeaway
나무위키에서 공·수 유형을 가장 많이 정리한 문서는 "공수(동인)"(약 2만 1천 자, 유형 절만 약 1만 3,700자)이고, "BL/클리셰"와 "후회공" 문서는 없다. 라이선스는 CC BY-NC-SA 2.0 KR이지만 공식 덤프는 2021년에 끊겼고 사이트는 봇을 강하게 막으므로, 필요한 문서 10여 개를 브라우저로 직접 저장하는 방법이 현실적이다.

### Cited Findings

문서 구성과 분량 (모두 직접 열람)
- "BL"로 들어가면 "보이즈 러브" 문서로 넘어간다. 목차는 개요, 상세, 호칭, 역사, 양상, 향유층, 남성향 BL, 현실의 동성애와의 관계, 팬덤 양상, 관련 작품, 관련 작가, 관련 문서, 관련 자료의 13개 장이다. 약 21,700자, 최근 수정 2026-11-17 — [나무위키 보이즈 러브](https://namu.wiki/w/BL)
- "보이즈 러브" 문서가 연결하는 관련 문서: 야오이, BL 소설, BL 게임, BL 드라마, 공수(동인), 리버스(동인), 클리셰, 오메가버스, 센티넬버스, 분류:BL, 분류:BL 작가 — [나무위키 보이즈 러브](https://namu.wiki/w/BL)
- "공수(동인)": 목차는 개요, 기준, 실제 동성애와의 차이, 표기, 양상, 세계관, 공 & 수의 유형(7.1 공, 7.2 수), 관련 문서. 약 21,600자, 최근 수정 2026-09-26. "공 & 수의 유형" 절만 약 13,700자이고 비어 있지 않은 줄이 89개다. 총공, 강공, 광공, 개새끼공(리디에서는 순화해 개아가공), 귀축공, 얀데레공 등을 한두 문단씩 정의한다 — [나무위키 공수(동인)](https://namu.wiki/w/%EA%B3%B5%EC%88%98(%EB%8F%99%EC%9D%B8))
- 같은 문서의 "세계관" 절은 오메가버스, 센티넬버스, 케이크버스, 네임버스, 피스틸버스를 들고 자세한 내용은 "동인 세계관" 문서를 보라고 안내한다 — [나무위키 공수(동인)](https://namu.wiki/w/%EA%B3%B5%EC%88%98(%EB%8F%99%EC%9D%B8))
- "오메가버스": 목차는 개요, 유래, 설정(클리셰, 바리에이션), 영향, 작품(소설·만화·게임·애니메이션·드라마). 약 12,900자, 최근 수정 2026-11-22 — [나무위키 오메가버스](https://namu.wiki/w/%EC%98%A4%EB%A9%94%EA%B0%80%EB%B2%84%EC%8A%A4)
- "센티넬버스": 목차는 개요, 유래 및 용어 문제, 설정(클리셰), 작품. 약 3,800자, 최근 수정 2026-12-06. "가이드버스"로 들어가면 이 문서로 넘어간다 — [나무위키 센티넬버스](https://namu.wiki/w/%EC%84%BC%ED%8B%B0%EB%84%AC%EB%B2%84%EC%8A%A4), [나무위키 가이드버스(넘겨주기)](https://namu.wiki/w/%EA%B0%80%EC%9D%B4%EB%93%9C%EB%B2%84%EC%8A%A4)
- "BL 소설": 목차는 개요, 역사(1세대~3세대, 현재), 특징, 사건 사고, 작품 목록(한국·외국), 작가 목록, 기타, 관련 웹사이트. 약 16,600자, 최근 수정 2026-10-14 — [나무위키 BL 소설](https://namu.wiki/w/BL%20%EC%86%8C%EC%84%A4)
- "집착광공": 개요, 설명, 유행어, 관련 문서. 약 3,300자 — [나무위키 집착광공](https://namu.wiki/w/%EC%A7%91%EC%B0%A9%EA%B4%91%EA%B3%B5)
- "회빙환"(회귀·빙의·환생): 개요, 설명, 특징, 빙환트, 번외: 귀환물, 관련 문서. 약 4,700자 — [나무위키 회빙환](https://namu.wiki/w/%ED%9A%8C%EB%B9%99%ED%99%98)
- "BL/클리셰"와 "후회공"은 "해당 문서를 찾을 수 없습니다"(HTTP 404)로 나온다. 즉 BL 클리셰만 모은 독립 문서는 없고, 클리셰는 "공수(동인)"의 유형 절과 "오메가버스"·"센티넬버스"의 클리셰 절에 흩어져 있다 — [나무위키 BL/클리셰(없음)](https://namu.wiki/w/BL/%ED%81%B4%EB%A6%AC%EC%85%B0), [나무위키 후회공(없음)](https://namu.wiki/w/%ED%9B%84%ED%9A%8C%EA%B3%B5)
- "분류:BL"에는 하위 분류 2개(BL 작가, BL 작품)와 문서 25개가 있다. 장르 지식 문서로는 공수(동인), 리맨물, 리버스(동인), 보이즈 러브, 보이즈 러브/팬덤 양상, 부녀자, 브로맨스, 야오이, 집착광공, 헤븐리(OTT) 등이 들어 있다 — [나무위키 분류:BL](https://namu.wiki/w/%EB%B6%84%EB%A5%98:BL)

라이선스
- 문서 하단 표기: "이 저작물은 CC BY-NC-SA 2.0 KR에 따라 이용할 수 있습니다. (단, 라이선스가 명시된 일부 문서 및 삽화 제외) 기여하신 문서의 저작권은 각 기여자에게 있으며, 각 기여자는 기여하신 부분의 저작권을 갖습니다." — [나무위키 분류:BL 하단](https://namu.wiki/w/%EB%B6%84%EB%A5%98:BL)
- 영어 위키백과도 라이선스를 "CC-BY-NC-SA 2.0 KR"로, 운영사를 파라과이 아순시온의 umanle S.R.L., 엔진을 독자 소프트웨어 the seed로 적는다 — [Wikipedia: Namuwiki](https://en.wikipedia.org/wiki/Namuwiki)

덤프와 API
- 나무위키는 2021년까지 위키 전체의 JSON 덤프를 공식 제공했으나 공식 페이지는 사라졌다. 옛 공식 덤프의 미러로 mu-star.net/wikidb가 언급된다. 더위키 운영자가 만든 비공식 덤프(최근 2025년 6월)는 "기여 포인트"가 필요한 비밀번호로 잠겨 있다 — [Archive Team: Namuwiki](https://wiki.archiveteam.org/index.php/Namuwiki)
- 2021년 3월 1일자 덤프를 가공한 데이터가 Hugging Face에 있다. `heegyu/namuwiki`(namuwiki_20210301.parquet), `heegyu/namuwiki-extracted`(namuwiki_20210301_v3.parquet, 약 2.36GB), `Bingsu/namuwiki_20210301_filtered`. 라이선스 태그는 cc-by-nc-sa-2.0이다(검색 요약) — [heegyu/namuwiki](https://huggingface.co/datasets/heegyu/namuwiki/tree/main), [heegyu/namuwiki-extracted](https://huggingface.co/datasets/heegyu/namuwiki-extracted/tree/main), [Bingsu/namuwiki_20210301_filtered](https://huggingface.co/datasets/Bingsu/namuwiki_20210301_filtered/tree/main/data)
- 나무위키 덤프로 만든 한국어 말뭉치 `lovit/namuwikitext`도 같은 CC BY-NC-SA 2.0 KR을 따른다(검색 요약) — [GitHub lovit/namuwikitext](https://github.com/lovit/namuwikitext)
- Archive Team 문서에는 공개 API 언급이 없다. 기계 번역판 en.namu.wiki와 ja.namu.wiki(2023년 개설)는 역사·편집·raw 기능이 없다 — [Archive Team: Namuwiki](https://wiki.archiveteam.org/index.php/Namuwiki)

자동 수집 정책과 차단
- robots.txt는 `User-agent: *`에 `Disallow: /`를 걸고 `/w/`, `/history/`, `/backlink/`, `/Search`, `/RecentChanges`, `/LongestPages`, `/ShortestPages` 등만 허용한다. 원문 텍스트 경로 `/raw/`는 허용 목록에 없다 — [namu.wiki/robots.txt](https://namu.wiki/robots.txt)
- 모든 페이지 하단에 reCAPTCHA와 hCaptcha로 보호된다는 문구가 있다 — [나무위키 분류:BL 하단](https://namu.wiki/w/%EB%B6%84%EB%A5%98:BL)
- Archive Team의 정리: 2020년 무렵부터 봇 차단이 들어갔고, 사이트는 난독화된 동적 렌더링 방식이다. 자동화 브라우저는 분당 약 30쪽을 넘으면 IP가 일시 차단되고, Tor·VPN과 일부 해외 IP가 막히며, 특히 `/raw/`에서 캡차가 잦고, Cloudflare가 켜져 있다. 보존 상태는 "Not saved yet"이다 — [Archive Team: Namuwiki](https://wiki.archiveteam.org/index.php/Namuwiki)
- 미러 namu.moe는 최신판만 보여 주고 새 문법은 깨져 보인다고 한다. thewiki.kr은 자동 수집 도구로 403이 났다 — [Archive Team: Namuwiki](https://wiki.archiveteam.org/index.php/Namuwiki)

### Inferences
- 필요한 문서는 보이즈 러브, 공수(동인), 리버스(동인), 오메가버스, 센티넬버스, 동인 세계관, BL 소설, BL 드라마, 집착광공, 회빙환, 리맨물, 클리셰 등 10~15개이고 합쳐도 10만 자 안팎이다. 덤프나 크롤러를 쓸 이유가 없고, 브라우저에서 한 장씩 저장하면 분당 30쪽 제한에도 걸리지 않는다.
- 2021년 3월 덤프(Hugging Face)는 한 번에 받을 수 있지만 5년 넘게 낡았다. 가이드버스, 회빙환처럼 그 뒤에 커진 항목은 현재 문서와 차이가 클 것이다.
- CC BY-NC-SA 2.0 KR은 비영리와 동일조건변경허락이 붙는다. 수익이 나는 유튜브 영상에 나무위키 문장을 그대로 싣는 것은 조건에 맞지 않을 수 있으므로, 참고 자료로만 읽고 문장을 옮겨 쓰지 않는 편이 안전하다(법률 판단이 아닌 추정).

### Gaps
- 나무위키 이용약관(namu.wiki/Policy)은 페이지를 열었으나 본문이 표시되지 않아 크롤링 관련 조항을 확인하지 못했다.
- "동인 세계관", "리버스(동인)", "BL 드라마", "리맨물", "클리셰" 문서는 링크만 확인했고 분량을 재지 못했다.
- mu-star.net 미러에서 옛 공식 덤프를 지금도 받을 수 있는지 확인하지 못했다.
- 리브레 위키, 한국어 위키백과의 BL 문서 분량은 조사하지 못했다.

## 3. 영어권 TV Tropes, Fanlore, AO3 태그 체계의 트로프 정리 방식과 오메가버스의 기원·설정 자료

### Takeaway
TV Tropes에는 장르 개요, 공·수 유형 노트, 작법 가이드 세 문서가 있고(CC BY-NC-SA 3.0), 오메가버스의 기원과 설정 규칙은 Fanlore의 "Omegaverse" 문서(약 7만 6천 자, CC BY-NC)가 가장 자세하다. AO3는 2021년에 태그 표 전체를 CSV로 한 번 공개했다.

### Cited Findings

TV Tropes (직접 열람)
- "Yaoi Genre"(Main/YaoiGenre): 장르 정의와 역사 요약, "Tropes associated with the Yaoi genre" 40여 개(Bishōnen, Seme, Uke, Crazy Jealous Guy, Gayngst, One Head Taller, Wall Pin of Love, Single-Target Sexuality 등), 매체별 작품 예시 폴더(Anime & Manga, Literature, Live-Action TV, Manhwa, Visual Novels 등 11개), "BL로 자주 오해받는 작품" 폴더로 구성된다. 폴더를 접은 상태의 표시 글자는 약 5천 자다. 중국의 대응 장르 danmei도 함께 다룬다 — [TV Tropes: Yaoi Genre](https://tvtropes.org/pmwiki/pmwiki.php/Main/YaoiGenre)
- "Boys' Love Notes"(MediaNotes/BoysLoveNotes): 캐릭터 유형 모음. 절은 Sex roles(seme, uke, riba, sou-seme, sou-uke), Relationship types, Applicable to both seme and uke, Seme types, Uke types. 약 6,800자 — [TV Tropes: Boys' Love Notes](https://tvtropes.org/pmwiki/pmwiki.php/MediaNotes/BoysLoveNotes)
- "So You Want To: Write a Good Yaoi"(SoYouWantTo/WriteAGoodYaoi): 작법 가이드. 절은 The Characters, Beware Of Homophobic And Transphobic Stereotypes, Porn Is Not Necessary, We're Not 18 Anymore, Avoid Cliches Like The Plague, Be Respectful of Others' Pairings, The Greats 등. 약 34,800자. 성인용 내용 포함 — [TV Tropes: Write a Good Yaoi](https://tvtropes.org/pmwiki/pmwiki.php/SoYouWantTo/WriteAGoodYaoi)
- 오메가버스 전용 문서도 있다 — [TV Tropes: Omegaverse](https://www.tvtropes.org/pmwiki/pmwiki.php/Main/Omegaverse)
- 라이선스: 페이지 하단에 "TVTropes is licensed under a Creative Commons Attribution-NonCommercial-ShareAlike 3.0 Unported License."라고 적혀 있다 — [TV Tropes: Yaoi Genre](https://tvtropes.org/pmwiki/pmwiki.php/Main/YaoiGenre)
- 2008년 4월부터 CC BY-SA였다가 2012년 7월에 CC BY-NC-SA로 바뀌었고, 2013년 말 원래 라이선스의 내용을 가져간 포크 All The Tropes가 생겼다(검색 요약) — [Wikipedia: TV Tropes](https://en.wikipedia.org/wiki/TV_Tropes), [All The Tropes](https://Allthetropes.org)
- 수집 방법: 무료, 로그인 불필요. 자동 수집 도구는 403이었고 브라우저로는 열렸다. 공식 덤프나 API는 찾지 못했다. Hugging Face에 `RyokoExtra/TvTroper`라는 수집 데이터가 있으나 메타데이터의 라이선스가 Apache-2.0으로, 원문(CC BY-NC-SA)과 다르게 표기되어 있어 주의가 필요하다(검색 요약) — [Hugging Face: TvTroper](https://huggingface.co/datasets/RyokoExtra/TvTroper/blob/main/README.md?code=true)

Fanlore (직접 열람)
- "Omegaverse" 문서(Alpha/Beta/Omega에서 넘어옴): 약 76,600자, 최근 수정 2026-12-07. 목차는 Elements(지배 위계/카스트, 2차 성별, 하위 유형, Mate Bonds, 관계 유형, Scents & Scenting, Presentation or Birth, 의료·사회 제도·법, Mating Run/Omega Hunt, Nesting, Mating Cycles(Heat, Rut), 성별 다양성, Pack Terms), "Intersex" 용어 사용, Misceanimalis/Misceverse, Origin(The First Kink Meme Prompts, Context), Trope Spread(F/F, Non-Western Fandoms, Chinese Terminology), 다른 트로프와의 유사점, Statistics(Top Fandoms in 2020), Example Fanworks, Fannish Resources, Fan Comments, Meta/Further Reading(2012~2026 연도별), External Links — [Fanlore: Omegaverse](https://fanlore.org/wiki/Alpha/Beta/Omega)
- 같은 문서의 관련 트로프 목록: Bonding, Pack Dynamics, Nesting, Heat, Knotting, Mating, Claiming, Mpreg, Pistilverse, Cakeverse, Sentinel AU, Kemonomimi, Werewolf, BDSM AU, Dominance Hierarchy 등. 한국어 동의어로 "알오버스AU"를 적는다 — [Fanlore: Omegaverse](https://fanlore.org/wiki/Alpha/Beta/Omega)
- 같은 문서는 알파/베타/오메가 용어가 사육 상태 늑대 두 무리의 낡은 관찰에서 온 통념에서 빌린 것이며 실제 늑대 행동 연구와 맞지 않는다고 설명한다 — [Fanlore: Omegaverse](https://fanlore.org/wiki/Alpha/Beta/Omega)
- 기원: Fanlore는 미국 드라마 Supernatural 팬덤의 실존 배우 커플링(J2) 익명 킹크 밈 프롬프트에서 나왔다고 적는다. 표준 용어가 들어간 프롬프트는 2010년 11월과 2011년 1월에 올라왔고, 초기 작품으로 "Heat"(2010년 11월)와 "No Substitution"(2011년 1월)을 든다(검색 요약) — [Fanlore: ABO](https://fanlore.org:443/wiki/ABO), [Fanlore: The nonnies made them do it!](https://fanlore.org/wiki/The_nonnies_made_them_do_it!_(Fannish_history._SPN._A/B/O))
- 날짜 충돌: Daily Dot 기사는 Fanlore를 인용하며 2010년 5월 프롬프트라고 쓴다. Fanlore 쪽 날짜(2010년 11월)가 더 근거가 많다(검색 요약) — [Daily Dot](https://dailydot.com/irl/omegaverse-abo-fiction)
- 저작권 소송 정리 문서도 있다 — [Fanlore: Omegaverse Litigation](https://fanlore.org/wiki/Omegaverse_Litigation)
- 라이선스: "Text on Fanlore is covered under the Creative Commons Attribution Non-Commercial license." 출처를 밝히고 비상업으로 쓰면 재사용할 수 있다. 인용문과 이미지는 이 라이선스 밖이다 — [Fanlore:Copyright](https://fanlore.org/wiki/Fanlore:Copyright)
- 수집 방법: 무료, 로그인 불필요. 자동 수집 도구는 403, 브라우저는 열림 — [Fanlore: Omegaverse](https://fanlore.org/wiki/Alpha/Beta/Omega)

위키백과
- 영어 위키백과 "Omegaverse"는 기원을 Supernatural 팬덤에 두고, 늑대인간 설정과 남성 임신 팬픽의 결합으로 설명한다. 2011년 10월 무렵 Sherlock 팬픽의 중국어 번역으로 중국 팬덤과 danmei 창작 소설에 퍼졌다고 적는다(검색 요약) — [Wikipedia: Omegaverse](https://en.wikipedia.org/wiki/Omegaverse)
- 위키백과 글은 CC BY-SA 4.0(대부분 GFDL 병행)이고, dumps.wikimedia.org에서 XML·SQL 덤프를 받는다. 대량 수집은 크롤러 대신 덤프를 쓰라고 하며 요청 간격은 1초 이상을 권한다. 낱장은 Special:Export로 XML을 받을 수 있다 — [Wikipedia: Database download](https://en.wikipedia.org/wiki/Wikipedia:Database_download)

AO3 태그 체계와 데이터
- 태그 랭글링 지침: canonical 태그는 동의어 묶음의 대표 태그이며 자동 완성과 필터에 나타난다. 랭글링의 목적은 이용자가 찾기 쉽게 태그를 묶는 것이다 — [AO3 Wrangling Guidelines: Intro](https://secure.ao3.org/wrangling_guidelines/2)
- 오메가버스 관련 추가 태그는 주로 "No Fandom" 태그로 canonical 처리된다. 예: "Omegaverse Alpha Pregnancy", "Omegaverse Beta Pregnancy"(검색 요약) — [AO3 admin post 31561](https://archiveofourown.org/admin_posts/31561)
- Fanlore에 AO3 태그 체계를 설명한 문서가 있다 — [Fanlore: AO3 Tagging System](https://fanlore.org/wiki/AO3_tag)
- 2021-03-21 AO3는 "모든 이용자를 위한 1회성 데이터 공개"로 CSV 두 개를 묶은 zip(약 417MB)을 올렸다. works 파일은 생성일, 언어, 단어 수, 제한 여부, 완결 여부, 태그 ID를 담고, tags 파일은 태그 ID, 유형(Warning, Fandom, Relationship 등), 이름(5회 미만 사용 태그는 이름 생략), canonical 여부, 대략의 사용 횟수, 병합 ID를 담는다. 내려받기 주소는 media.archiveofourown.org/ao3/stats/2021/02/26/20210226-stats.zip이다. 데이터 라이선스는 적혀 있지 않다 — [AO3 admin post 18804](https://archiveofourown.org/admin_posts/18804)
- 이 덤프는 2008-09-13부터 2021-02-26까지 작품 7,269,693건, 태그 약 1,450만 행이라고 제3자 분석 글이 적는다(검색 요약) — [AO3 and Its First Data Release](https://amecreate.github.io/ao3-data-vis/visualization/2021/05/05/AO3-data-release.html)
- Hugging Face의 AO3 수집 데이터 `nyuuzyou/archiveofourown`은 "Access to this dataset has been disabled"로 표시된다(검색 요약) — [Hugging Face](https://huggingface.co/datasets/nyuuzyou/archiveofourown)

### Inferences
- 오메가버스 설정 규칙을 한 문서로 받으려면 Fanlore "Omegaverse"가 가장 좋다. 한국식 변형(각인, 페로몬, 억제제, 우성·열성)은 나무위키 "오메가버스"의 설정·바리에이션 절로 보충한다.
- AO3 2021 덤프의 tags.csv는 "어떤 트로프 태그가 얼마나 쓰였는가"를 한 번에 보여 주는 유일한 공식 표다. 관계 태그와 추가 태그의 사용 횟수 순위만 뽑아도 영어권 슬래시 팬덤의 인기 트로프 목록이 된다(가공은 범위 밖).
- TV Tropes와 Fanlore 모두 비상업 조건이 붙는다. 영상에 문장을 그대로 쓰지 말고 구조와 용어만 참고하는 쪽이 안전하다(추정).

### Gaps
- TV Tropes에 "Boys' Love Tropes"라는 이름의 색인 문서가 따로 있는지는 확인하지 못했다. 확인한 것은 위 세 문서와 Omegaverse 문서다.
- TV Tropes의 Romance Tropes 계열 색인(예: Love Tropes, Romance Novel Tropes)의 주소와 분량은 확인하지 못했다.
- Fanlore가 MediaWiki 기반이라 API나 Special:Export를 쓸 수 있을 것으로 보이나 직접 시험하지 않았다(추정).
- AO3 2021 덤프 파일이 지금도 내려받아지는지 직접 받아 보지 않았다.
- AO3 "Alpha/Beta/Omega Dynamics" 태그의 하위 태그 트리는 확인하지 못했다.

## 4. 한국어 BL 작법서, 로맨스·웹소설 작법서, 온라인 강의와 일본 BL 작법서의 한국어 번역 여부

### Takeaway
정식 출판된 한국어 BL 전용 작법서는 찾지 못했다. BL 전용은 텀블벅 독립 출판물(종료)과 포스타입 유료 연재뿐이고, 서점에서 살 수 있는 것은 로맨스·웹소설 일반 작법서다. 일본의 BL 소설 작법서 『ボーイズラブ小説の書き方』(2004)의 한국어판도 확인되지 않았다.

### Cited Findings

BL 전용 한국어 자료
- 『당신을 BL 웹소설 작가로 만들어 줄 가이드북』, 금수달, 텀블벅 펀딩 2022-11-12~12-13. 후기 기준 내용은 BL의 특징, 신체 묘사 사전, 씬 묘사 사전, 연습 문제 10개. 소개는 200쪽 이상이나 한 후기는 126쪽이었다고 적었다. 프로젝트 종료 — [텀블벅](https://tumblbug.com/blnovel/story)
- 『BL소설 작가로 성공하는 방법과 웹소설 창작노트』, 금수달, 텀블벅 펀딩 2023-11-25~2024-01-24. PDF 126쪽·3만 5천 원이라는 후기가 있다. 프로젝트 종료이며 창작자가 당분간 펀딩 계획이 없다는 후기가 있다 — [텀블벅](https://tumblbug.com/blnovel2)
- 포스타입 "BL웹소설 작가 길잡이"(비엘자까, 2024-07): "0. 길잡이가 되어드립니다", "1. BL웹소설 무엇을 써야 할까?", "2. BL웹소설 피해야 할 키워드는?" 등 연재. 회당 500P 유료 — [포스타입 1화](https://www.postype.com/@bljjakkka/post/17132171), [포스타입 0화](https://www.postype.com/@bljjakkka/post/17131929)
- 포스타입 "BL 웹소설 작가 10인 인터뷰: 작품 구상부터 계약까지"(Pencil Haus Press). 구상, 계약, 출간 뒤 관리까지 다룬 인터뷰집(검색 요약) — [포스타입](https://www.postype.com/@studio-naranja/post/17866297)
- 『웹소설 작가의 일: 웹 환경 이해와 소설 창작을 위한 길잡이』, 김준현, 한티재, 2019-10-07. "웹소설의 규범과 클리셰" 장과 "하위 장르" 장(판타지, 무협, 로맨스, BL/GL, 스포츠, 대체역사, SF/추리)이 있다. 종이책 13,500원, 전자책 10,500원 — [교보문고](https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000002987586)

로맨스 작법서 (한국어, 서점 구매)
- 『나도 로맨스 소설로 대박 작가가 되면 소원이 없겠네』, 제리안 글·냥송이 그림, 앵글북스, 2017-09-28. 1부 로맨스에 끌리는 심리와 연애 심리, 2부 20가지 글쓰기 법칙과 5가지 실패 코드·캐릭터·플롯·묘사·러브신·장면과 대화·5주 집필 체크리스트, 3부 할리퀸·칙릿 등 장르 개관과 웹소설 시장. 종이책 13,500원, 전자책 11,300원. BL은 다루지 않는다 — [교보문고](https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000002978498)
- 『로맨스로 스타 작가』, 리 마이클스(Leigh Michaels) 지음, 김보은 옮김, 다른, 2021-02. 《NOW WRITE 장르 글쓰기 2: 로맨스》의 개정판. 1장 로맨스 필수 요소 4가지, 2장 주인공·갈등·관계와 결말의 구성, 3장 이야기 시작·인물 창작·러브신·시점·대화·플롯·해피엔드·퇴고, 4장 투고와 계약, 부록 "로맨스의 다양한 하위 장르"(423쪽부터). BL 언급 없음 — [교보문고](https://ebook-product.kyobobook.co.kr/dig/epd/sam/E000002920544)
- 같은 책의 국회도서관 서지: 원표제 On writing romance: how to craft a novel that sells — [국회도서관](https://dl.nanet.go.kr/detail/MONO12021000011420)
- 『프로의 장르 글쓰기 특강: 소설·웹툰·영화·드라마, 어디에나 통하는 작법의 기술』, 김선민·김이환·정명섭·조영주 외, 와이즈맵, 2021-07. 4장 로맨스가 구상(첫 문장, 로그라인), 캐릭터, "로맨스다운 플롯 짜기", 로맨스 장르의 대화(밀당 예시 포함), 수정 요령을 다룬다. 종이책 14,400원 — [교보문고](https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000002984587)

웹소설 일반 작법서 (한국어)
- 『웹소설 작가 입문 - 웹소설 작가를 위한 장르 가이드 10』, 김봉석·강상준, 2017-06-09. 시리즈는 장르의 계보, 하위 장르, 트렌드, 국내 작가의 작법을 간추리며 로맨스, 판타지, 미스터리, SF, 팩션, 무협, 호러, 라이트 노벨 권이 나왔다. BL 권은 확인되지 않았다 — [교보문고](https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000002968298), [왓챠피디아](https://pedia.watcha.com/ko/contents/byEdPVj)
- 『웹소설로 대박나고 싶어요』, 한윤설, 2024-08, 정가 21,500원. 웹소설 작법 입문서(검색 요약) — [KOBIC](https://www.kobic.net/book/bookInfo/view.do?isbn=9791160274608)
- 『Save the Cat! 나의 첫 소설 쓰기』, 제시카 브로디 지음, 정지현 옮김, 타인의사유, 2021. 부제 "아이디어를 소설로 빚어내기 위한 15가지 법칙"(검색 요약) — [교보문고](https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000002908934)

온라인 강의
- 클래스101 "잘 팔리는 여성향 웹소설 쓰기! 작가 실전 트레이닝", 크리에이터 북마녀. 검색 요약에 따르면 여성향 웹소설 가운데 로맨스, 로판, BL을 중점으로 키워드 정하기, 캐릭터 설정, 스토리라인 만들기를 훈련한다. 개별 구매 탭이 있고 가격은 페이지에서 확인되지 않았다 — [클래스101](https://class101.net/products/w4aPU5t9U4eaCr0vrL5l)
- 패스트캠퍼스 "웹소설 1타 강사 스텔라" 강의. 편집자 관점의 작법과 로맨스 웹소설 3대 플랫폼 공략을 다루며 BL 태그가 붙어 있으나 BL 전용은 아니다(검색 요약) — [패스트캠퍼스](https://fastcampus.co.kr/biz_online_stella)
- 주의: 지망생에게 과외·강의를 권하며 접근해 과도한 과외료를 받거나 계약금을 가로챈 작가 사례를 경고하는 글이 있다(검색 요약) — [포스타입](https://www.postype.com/@toon-novel-arc/post/19280805)

일본어·영어 자료
- 『ボーイズラブ小説の書き方 「萌え」の伝え方、教えます。』, 小説花丸編集部 엮음, 2004년 8월, 189쪽, 1,429엔(세금 별도), ISBN 9784592732242. 플롯과 문장의 기본, 동인지 만드는 법, 저작권 주의점, 작가 인터뷰, 부록 CD-ROM을 담았다. 출판사는 검색 요약에서 白泉社로 확인된다 — [ライトノベル作法研究所 서평](https://www.raitonoveru.jp/siryou/bl.html), [note 소개글](https://note.com/moonbeetle555/n/n015682065ab6)
- 『BL塾』(三笠書房 王様文庫). 웹 연재를 책으로 낸 독자용 입문서로 BL의 역사, 용어, 작품 고르는 법을 다룬다. 836엔. 작법서는 아니다(검색 요약) — [ダ・ヴィンチWeb](https://ddnavi.com/review/846910/a/)
- 『BLの教科書』(有斐閣, 堀あきこ·守如子 엮음). BL의 역사와 연구 방법을 정리한 연구서이며 대만판이 있다(검색 요약) — [和樂web](https://intojapanwaraku.com/culture/112841/), [誠品(대만판)](https://www.eslite.com/product/10012030392682567800002)
- 영어 무료 가이드: TV Tropes "So You Want To: Write a Good Yaoi"(약 34,800자, CC BY-NC-SA 3.0) — [TV Tropes](https://tvtropes.org/pmwiki/pmwiki.php/SoYouWantTo/WriteAGoodYaoi)

### Inferences
- BL 전용 작법서가 서점에 없으므로, "로맨스 작법서 1권(관계와 갈등 구성) + 리디 키워드 목록 + 나무위키 공수 유형"의 조합이 BL 작법서의 대용이 된다.
- 『로맨스로 스타 작가』는 "로맨스 필수 요소 4가지", "관계와 결말의 구성", 부록 "하위 장르"가 있어 구조를 배우기에 가장 적합해 보인다(목차 기준 판단).
- 일본 BL 작법서는 2004년 책이라 오메가버스 같은 2010년대 이후 설정은 담겨 있지 않을 것이다(추정).

### Gaps
- 검색 요약에만 나오고 서지 페이지를 직접 열지 못한 책: 『웹소설 오늘부터 씁니다』(2026-11-26 전자책·종이책 동시 출간이라고 함), 『절대 막히지 않는 웹소설 작법』(저자 천지혜, 클래스101 강의를 책으로 옮겼다고 함. 다른 검색 요약은 같은 제목 옆에 산경 작가를 언급해 저자 표기가 엇갈림), 『실패 없는 웹소설 작법서』(윤재, 아이생각). 제목과 저자는 서점에서 다시 확인해야 한다 — 단서: [위키독스](https://wikidocs.net/326122), [채널예스](https://m.ch.yes24.com/article/details/48242)
- 『ボーイズラブ小説の書き方』의 한국어 번역판, 『BL진화론』·『BL의 교과서』 한국어판의 서지는 검색으로 확인하지 못했다.
- 『ボーイズラブ小説の書き方』의 절판 여부와 현재 구매 경로를 확인하지 못했다(2004년 책이라 중고 유통일 가능성이 높다는 것은 추정).
- 일본 BL 작가 樋口美沙緒의 연재 칼럼 "小説書こうよ！ BL小説の書き方"(레이블 &arch)가 있다는 언급만 보았고 주소를 찾지 못했다.
- 유튜브의 BL 작법 채널(북마녀 채널 등), 탈잉·인프런의 BL 강의, 플랫폼 공모전 가이드는 확인하지 못했다. 영상 자막 추출 대상 채널 목록은 비어 있다.
- 클래스101 북마녀 강의의 챕터 수와 가격은 페이지에서 확인되지 않았다.

## 5. 로맨스 장르의 일반적 서사 구조 자료(Romancing the Beat, Save the Cat, 기승전결·3막 구조)

### Takeaway
로맨스 전용 구조는 Gwen Hayes의 "Romancing the Beat"(4단계 × 5비트 = 20비트)가 표준 참고 자료이고, 범용 구조는 Save the Cat 15비트다. 둘 다 영어 요약 글이 무료로 공개되어 있다. 기승전결이나 3막을 로맨스에 맞춘 체계적인 한국어 자료는 찾지 못했다.

### Cited Findings

Romancing the Beat (Gwen Hayes)
- 4단계에 비트 5개씩, 모두 20비트다. 주인공이 사랑을 거부하다가 받아들이는 내면 변화를 축으로 한다 — [Plottr 템플릿 해설](https://plottr.com/romancing-the-beat-template/), [StorytellingDB 요약](https://storytellingdb.com/romancing-beat/)
- 1단계 Setup(만남): Introduce H1(첫 주인공과 외적 목표), Introduce H2(두 번째 주인공), Meet Cute(인상적인 첫 만남), No Way 1(이 사람과는 안 된다는 이유), Adhesion(함께할 수밖에 없는 공동 목표·문제) — [Plottr](https://plottr.com/romancing-the-beat-template/)
- 2단계 Falling in Love(끌림): No Way 2(끌리지만 외적 목표가 우선), The Inkling of Desire(작은 순간에 감정 인정), Deepening Desire(욕망이 커지고 본모습 노출), Maybe This Could Work(될 수도 있겠다는 기대), Midpoint of Love(목표와 사랑을 다 가질 수 있다고 믿는 거짓 정점) — [Plottr](https://plottr.com/romancing-the-beat-template/)
- 3단계 Retreating from Love(위기): Inkling of Doubt(잃는 것이 많다는 의심), Deepening Doubt(의심이 행동으로 드러남), The Retreat Beat(가장 두려운 것을 인정), Shields Up(두려움이 확인되어 자기방어), Break Up(가장 어두운 지점, 이별) — [Plottr](https://plottr.com/romancing-the-beat-template/)
- 4단계 Fighting for Love(반전과 결말): Dark Night of the Soul(이별을 후회), Wake Up(두려움 대신 사랑을 택함), The Grand Gesture(큰 희생을 치르는 행동, 상대는 믿을지 결정), What Whole-hearted Looks Like(화해한 두 사람의 달라진 모습), Epilogue(몇 달·몇 년 뒤) — [Plottr](https://plottr.com/romancing-the-beat-template/)
- 수집 방법: 책은 유료(영어 원서, 전자책·오디오북 유통). 20비트 요약은 Plottr, StorytellingDB, 개인 서브스택 글에 무료 공개 — [Goodreads 서지](https://www.goodreads.com/book/show/29954217), [Substack 요약](https://meganbethdavies.substack.com/p/writer-cliff-notes-romancing-the)

Save the Cat 15비트
- 원래 시나리오 작가 블레이크 스나이더의 틀이고, 제시카 브로디가 소설용으로 옮겼다. 3막 구조를 15개 비트로 쪼갠 것이다(검색 요약) — [Reedsy 가이드](https://reedsy.com/blog/guide/story-structure/save-the-cat-beat-sheet), [Save the Cat 공식](https://savethecat.com/how-to-write-a-novel)
- 1막: Opening Image(1%), Theme Stated(5%), Set-Up(1~10%), Catalyst(10%), Debate(10~20%), Break Into Two(Reedsy 표기 30%. 뒤의 B Story 22%와 순서가 어긋나며 Reedsy는 비율을 유연한 기준이라고 밝힘) — [Reedsy 가이드](https://reedsy.com/blog/guide/story-structure/save-the-cat-beat-sheet)
- 2막: B Story(22%), Fun and Games(20~50%), Midpoint(50%, 흔히 거짓 승리), Bad Guys Close In(50~75%), All Is Lost(75%), Dark Night of the Soul(75~80%) — [Reedsy 가이드](https://reedsy.com/blog/guide/story-structure/save-the-cat-beat-sheet)
- 3막: Break Into Three(80%), Finale(80~99%), Final Image(99~100%, 오프닝 이미지의 거울) — [Reedsy 가이드](https://reedsy.com/blog/guide/story-structure/save-the-cat-beat-sheet)
- 한국어판: 『Save the Cat! 나의 첫 소설 쓰기』(제시카 브로디, 정지현 옮김, 타인의사유, 2021) — [교보문고](https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000002908934)

기승전결·3막의 한국어 자료
- 위키독스의 웹소설 작법서 정리 글은 웹소설 업계가 기승전결 구성을 쓰되, 한 작법서는 "전"에 해당하는 사건을 초반에 배치하는 방식을 실전 기법으로 소개한다고 적는다(검색 요약) — [위키독스](https://wikidocs.net/326122)
- 브런치 글 "소설 쓰는 법 - 서사와 스토리"는 3막 구조를 시작, 중간(혼란), 결말로 압축해 설명한다(검색 요약) — [브런치](https://brunch.co.kr/@rionovel/7)
- 로맨스 플롯을 다룬 한국어 책의 해당 장: 『로맨스로 스타 작가』 2장 "갈등, 관계와 결말의 구성"과 3장 "플롯, 해피엔드", 『프로의 장르 글쓰기 특강』 4장 "로맨스다운 플롯 짜기" — [교보문고(로맨스로 스타 작가)](https://ebook-product.kyobobook.co.kr/dig/epd/sam/E000002920544), [교보문고(프로의 장르 글쓰기 특강)](https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000002984587)

### Inferences
- 과제가 물은 5단계와 Romancing the Beat의 대응: 만남 = 1단계(1~5비트), 갈등(끌림과 저항) = 2단계(6~10비트), 위기 = 3단계(11~15비트, 이별에서 바닥), 반전 = 4단계 앞부분(16~18비트, 각성과 그랜드 제스처), 결말 = 19~20비트.
- 4분 영상에는 20비트를 다 넣을 수 없으므로 Meet Cute, Adhesion, Midpoint of Love, Break Up, Grand Gesture, 마지막 장면 정도로 줄여 쓰는 것이 현실적이다(조사자 추정이며 가공 방법은 조사 범위 밖).
- 한국 BL의 "후회공" 서사는 Break Up 이후 4단계(후회, 각성, 속죄 행동)를 길게 늘인 변형으로 읽을 수 있다. 이를 분석한 논문이 엄채민(2026)이다 — [KCI](https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART003357339)

### Gaps
- "Romancing the Beat"의 한국어 번역판은 검색에서 나오지 않았다.
- Plottr 해설에는 비트별 분량 비율(%)이 없다.
- 기승전결을 로맨스(만남-갈등-위기-재회)에 직접 대응시킨 한국어 자료는 찾지 못했다. 검색에 나온 것은 웹소설 일반론뿐이다.
- 한국 드라마 작법(16부작 로맨스 구성) 쪽 자료는 조사하지 않았다.

## 6. 1~5분 숏폼 드라마와 30초 트레일러의 서사 구조 자료(첫 3초 훅, 클리프행어, 반전 배치)

### Takeaway
세로형 숏드라마는 "회당 60~120초, 훅-마찰(고조)-급전-버튼(클리프행어)" 네 박자가 여러 자료에서 공통으로 나온다. 구체적 수치가 가장 많은 한국어 글은 Carat의 제작 가이드(2026-09)이고, 영어로는 StudioBinder(2026-11)와 Filmustage다. 30초 트레일러 전용 지침은 드물고 "훅 하나만 걸고 빠진다"는 티저 원칙이 가장 가깝다.

### Cited Findings

숏드라마 대본 구조
- StudioBinder "How to Write a Micro Drama Script in 6 Steps"(Sara Sioufi, 2026-11-10): 회당 대본 1~2쪽, 60~120초. 시즌은 흔히 60~100화. 회차 구조는 "사건 발생 → 상황 악화 → 시청자가 보고 싶던 순간 → 컷, 결과는 다음 화". 각 화의 끝에서 거꾸로 쓰고, 모든 화의 엔딩을 먼저 표로 정한다. 좋은 클리프행어는 기존 문제를 미루는 것이 아니라 새 문제를 던진다. 가장 큰 전환은 유료 전환 지점(흔히 10화 무렵) 근처에 둔다. "압력이 먼저, 인물은 반응에서 드러난다." 대사는 무언가를 드러내거나 힘의 관계를 바꾸거나 판돈을 올리지 않으면 뺀다. 세로 화면은 얼굴과 손에 맞다 — [StudioBinder](https://www.studiobinder.com/blog/micro-drama-script/)
- Carat "AI 숏드라마 제작 가이드"(2026-09-11, 한국어): Filmustage 기준 한 화의 네 박자는 훅 0~15초, 마찰 15~60초, 급전 60~90초, 버튼 마지막 5~10초다. Real Reel 기준으로 3초 지점에서 화면을 멈췄을 때 배경 설명 없이 상황이 파악되어야 하고, 안전하다고 느끼는 지점보다 2초 먼저 끊으라고 한다 — [Carat](https://carat.im/curated/ai-short-drama-production-guide), [Filmustage 원문](https://filmustage.com/blog/how-to-write-a-vertical-drama-script/)
- 같은 글이 전하는 중국 업계 관행(텐센트뉴스, 훙궈숏극 교재 인용): 15초마다 충돌이나 반전, 30초마다 줄거리 추진, 마지막 10초에 서스펜스. 작은 훅은 매 화 끝, 큰 훅은 30화·60화 같은 결제 유도 지점. 1~10화는 핵심 볼거리를 바로 세우는 황금 구간, 11~30화 본선 전개, 31화 이후 복선 회수. 반전은 예상 밖이되 이치에 맞아야 한다 — [Carat](https://carat.im/curated/ai-short-drama-production-guide)
- 같은 글의 클리프행어 분류: 내용은 충격적 반전, 돌발 사고, 시간 압박, 불가능한 선택의 네 가지. 끊는 자리는 전환점 직전, 여러 겹 전환의 중간, 전환점 직후, 새 갈등을 던진 직후의 네 가지 — [Carat](https://carat.im/curated/ai-short-drama-production-guide)
- 첫 3초 컷의 유형: 반응하는 얼굴, 충격적인 대사, 진행 중인 폭로 장면 가운데 하나로 연다(도구 업체 글, 검색 요약) — [invideo](https://invideo.io/blog/ai-micro-drama-hooks-cliffhangers/)
- 클리프행어는 해결 한 박자 전에 끊고, 유형은 폭로, 위협, 깨달음, 결정으로 나눈다는 정리(도구 업체 글, 검색 요약) — [genra.ai](https://genra.ai/blog/ai-short-drama-script-formula-hooks-cliffhangers), [wavespeed.ai](https://wavespeed.ai/blog/ai-guides/write-a-vertical-ai-short-drama-script-that-ends-on-a-cliffhanger/)
- 결제벽 직전 화는 답이 아니라 질문으로 끝내야 하고, 클리프행어는 회차 사이의 연쇄로 관리해야 한다. "3-7-21 오프닝", "3-15-30 골격"은 이 업체의 자체 틀이다(한국어, 검색 요약) — [jenova.ai](https://www.jenova.ai/ko/resources/microdrama-screenwriter-ai)
- Final Draft는 ReelShort와 함께 만든 "ReelShort Vertical Drama" 대본 템플릿을 제공한다(검색 요약) — [Final Draft](https://www.finaldraft.com/blog/how-to-use-the-final-draft-micro-drama-and-verticals-templates)
- 레이디경향 인터뷰(2024-10-31, 윤수영 작가): 하이라이트인 훅과 엔딩을 두세 줄로 먼저 써 두고 전 회차를 완성한다. 장편과 달리 쉬어 가는 구간이 없고 1분 안에 계속 사건이 터져야 하며, 섬세한 묘사보다 기발한 아이디어와 의외성이 중요하다 — [레이디경향](https://lady.khan.co.kr/culture/article/202410310700011)
- 한 작품은 보통 50~100회이고 초반 일부만 무료이며, 결제 유도는 결정적 순간에 이뤄진다(검색 요약) — [디지털데일리 2026-08-20](https://www.ddaily.co.kr/page/view/2026082007373776369)
- 훅에만 매달리면 전체 기획이 꼬인다는 반론도 있다(검색 요약) — [eopla 매거진](https://eopla.net/magazines/36057)

트레일러 구조
- StudioBinder "How to Make a Movie Trailer"(2020-01-13): 예고편은 압축한 3막(인물 소개 → 갈등 도입 → 판돈을 올리고 결말을 암시)으로 짠다. 여는 장면은 1막의 설정 장면에서 고른다. 줄거리 전체를 보여 주는 "미니 영화"가 되면 안 되고, 누가·왜·무엇을·어떻게 같은 질문을 남기는 순간을 고른다. 티저는 약 1분이며 훅 하나만 있으면 된다. 음악이 톤을 정하고, 자막 카드와 내레이션으로 이야기 층을 하나 더 얹을 수 있다 — [StudioBinder](https://studiobinder.com/blog/how-to-make-a-movie-trailer)
- TV 스폿은 15~60초이고, 예고편은 아무것도 해결하지 않고 질문을 남겨야 한다는 정리(검색 요약) — [MasterClass](https://www.masterclass.com/articles/how-to-make-a-movie-trailer)
- "버튼"은 마지막 제목 화면 뒤에 붙는 짧은 한 컷으로, 유머·액션·궁금증을 한 번 더 남긴다(2차 요약 글, 검색 요약) — [Patreon 글](https://www.patreon.com/ParadeAnimation/posts/what-makes-142960911)
- 미열람 후보: PremiumBeat "3 ingredients every great trailer needs", Filmmaker Magazine "How to Cut a Trailer Redux", Sundance "An Industry Insider's Top Tips on Cutting a Trailer", CapCut "Story Arc in 60 Seconds" — [PremiumBeat](https://www.premiumbeat.com/blog/3-ingredients-every-great-trailer-needs), [Filmmaker Magazine](https://filmmakermagazine.com/?p=110546), [Sundance](https://www.sundance.org/blogs/an-industry-insiders-top-tips-on-cutting-a-trailer-3/), [CapCut](https://www.capcut.com/create/short-form-video-storytelling-60-second-arc)

수집 방법과 조건
- 위 글은 모두 무료 웹 문서이며 페이지 저장으로 수집할 수 있다. 레이디경향, StudioBinder, Carat, Plottr, Reedsy는 자동 수집 도구로도 열렸다. 모두 일반 저작권 대상이며 공개 라이선스 표기는 확인하지 못했다 — [StudioBinder](https://www.studiobinder.com/blog/micro-drama-script/), [Carat](https://carat.im/curated/ai-short-drama-production-guide)

### Inferences
- 사용자의 4분 영상은 "숏드라마 2~3화 분량"에 해당한다. 60~90초 단위로 훅-고조-급전-버튼을 2~3번 되풀이하는 구성이 자료들과 맞는다(추정).
- 30초 트레일러는 TV 스폿 길이다. 3막을 다 넣기보다 "첫 3초 훅 → 관계와 갈등을 암시하는 컷 몇 개 → 질문을 남기는 마지막 한 컷(버튼)"이 자료의 공통분모다(추정).
- 수치가 구체적인 자료는 대부분 도구 업체의 홍보 글이고 서로를 인용한다. 플랫폼 공식 지침은 Final Draft 템플릿 정도다. 수치는 관행으로만 받아들이는 것이 맞다.

### Gaps
- ReelShort·드라마박스의 공식 작가 지침은 찾지 못했다.
- 한국콘텐츠진흥원의 숏폼 드라마 제작 문법 보고서 원문은 찾지 못했다. KOCCA 트렌드 리포트 2026 vol.02 스포트라이트 글에 이용률 통계(숏폼 58.6%, 숏드라마 13.5%, 20대 27.0%)가 있다는 검색 요약만 보았고 원문을 열지 못했다 — 단서: [KOCCA 스포트라이트 1](https://www.kocca.kr/trendott/2026/vol02/spotlight_1.html), [KOCCA 스포트라이트 5](https://www.kocca.kr/trendott/2026/vol02/spotlight_5.html)
- 훙궈숏극 교재, 텐센트뉴스, Real Reel 원문은 Carat 글을 거쳐서만 확인했다.
- 뮤직비디오형 서사 영상의 구조를 다룬 자료, 웹드라마 작법 자료는 찾지 못했다.
- 30초 트레일러의 초 단위 편집 구성을 다룬 권위 있는 자료는 찾지 못했다.

## 7. 유튜브에서 인기 있는 AI BL 스토리 영상의 형식과 소재를 분석한 글

### Takeaway
형식을 정면으로 분석한 언론 기사는 찾지 못했고, 도구 업체 Carat의 정리 글(2026-09)과 집계 사이트 BLGL Flix·BLGL Hub(2026-11)가 현재 가장 구체적이다. 이 글들에 따르면 주류는 1~3분 세로형 연속 회차 드라마(한국어 자막 사실상 필수)이고, 소재는 궁궐·재벌가·오메가버스, 트로프는 신분 차이·짝사랑·재회다.

### Cited Findings
- Carat "AI BL 드라마 완벽 정리"(2026-09-17, 수치는 9월 15일 기준): 한국어 AI BL 연재물 두 편이 눈에 띄며 둘 다 유튜브가 본진이다. 조선 배경 시대극 "침향"(Late Blue Night, 2026년 5월 개설, 구독자 약 6만 2천, 누적 조회 약 750만, 영상 32개, 최고 하이라이트 쇼츠 약 112만 회)과 현대물 "The Dying Crown Prince Is Obsessed"(ODD:ONE STUDIO, 2026년 2월 개설, 구독자 약 1만 6천, 누적 약 362만 회, 영상 66개, 매주 목요일 21시 공개) — [Carat](https://carat.im/en/curated/ai-bl-drama-guide)
- 같은 글의 형식 정리: 한 편은 보통 1~3분, 세로 9:16, 같은 인물이 이어지는 연속 회차형이다. 쇼츠·틱톡·릴스의 1분 안팎 클립이 입구 역할을 하고, 조회수 상위는 본편이 아니라 한 장면을 자른 하이라이트와 티저다. 한국어 자막이 사실상 필수이며 대사는 영상 모델이 직접 생성할 수 있고 배경 음악과 제목은 후반 작업으로 넣는다. OST 모음, 삭제 컷, 캐릭터 코멘터리 같은 부가 영상도 올린다 — [Carat](https://carat.im/en/curated/ai-bl-drama-guide)
- 같은 글의 소재 정리: 궁궐(조선), 재벌가, 오메가버스, 현대 사무실, 학교 옥상. 트로프는 신분 차이, 짝사랑, 재회 — [Carat](https://carat.im/en/curated/ai-bl-drama-guide)
- 같은 글의 유통 정리: 본편 전체는 NovelaPlay(여성향 AI 드라마 스트리밍, BL을 핵심 장르로 표기, 초반 무료 뒤 결제·일일 보상)에서 가로형으로 본다. Heavenly는 BL 전문이지만 한국·태국·일본·대만 실사 드라마를 수급하는 곳이다 — [Carat](https://carat.im/en/curated/ai-bl-drama-guide)
- 같은 글의 제도 정리: AI 기본법이 2026-01-22 시행되어 생성형 AI 결과물 표시 의무가 있고, 유튜브는 실제처럼 보이는 AI 콘텐츠에 공개 표시를 요구한다. 웹소설·웹툰 무단 각색과 실존 인물 초상 사용을 위험 요소로 든다 — [Carat](https://carat.im/en/curated/ai-bl-drama-guide)
- BLGL Flix "Best AI BL & AI GL Series to Watch (2026), by Views"(2026-11-24 게시, 조회수는 11-27 확인): 제작사가 AI 제작이라고 밝힌 공식 유튜브 채널의 최다 조회 영상 기준 순위. BL은 I Took In a Big Man(MORAK STUDIO, 430만), Poisoned Chalice(FANTAMANTIC, 380만), Love, Source Unknown(XEFTLAS, 360만), Earlobe(Nocturne, 350만), The Runaway Hound(BLUEROOM, 290만)이고 모두 한국 작품이다. 글 안에서 "6편"이라는 소개와 표의 9편이 맞지 않는다 — [BLGL Flix](https://blglflix.com/news/best-ai-bl-gl-series/)
- BLGL Hub: 2026-11-18 기준 AI BL·GL 숏츠 352편(BL 270편)을 집계했고 유튜브에 83편, 나머지 269편은 숏드라마 플랫폼(SweetShort, ReelShort, LesPark 등)에 있다(검색 요약) — [BLGL Hub](https://blglhub.com/ai-shorts/)
- Outoons "Best AI BL Dramas of 2026": 한국 중심 소규모 스튜디오가 영어 자막을 붙여 연재하며, "침향"에서 가장 많이 본 장면은 6화의 빗속 포옹으로 140만 회를 넘었다(검색 요약) — [Outoons](https://outoons.com/blog/best-ai-bl-dramas)
- 작품 목록 페이지 — [BLGL Flix 전체 목록](https://blglflix.com/ai-bl-gl-series/)

### Inferences
- 인기 형식은 내레이션형이나 뮤직비디오형이 아니라 "대사와 자막이 있는 세로형 연속 회차 드라마"와 그 하이라이트 클립이다. 사용자가 계획한 4분 단편과 30초 트레일러는 이 주류의 "본편 한두 화"와 "하이라이트 쇼츠"에 대응한다(추정).
- 조회수가 가장 높은 것이 한 장면짜리 하이라이트라는 점은, 30초 트레일러가 줄거리 요약보다 감정이 큰 한 장면 위주여야 한다는 근거가 된다(추정).
- 출처가 도구 업체와 집계 사이트뿐이고 수치가 서로 다른 시점·기준이라 교차 검증이 약하다.

### Gaps
- 내레이션형, 자막형, 뮤직비디오형, 연속 회차형의 비중을 비교한 분석 글은 찾지 못했다.
- 국내 언론의 AI BL 유튜브 분석 기사는 찾지 못했다.
- 위 채널들의 수치를 유튜브 채널 페이지에서 직접 확인하지 않았다.
- 순위 상위작 각각의 소재(궁궐, 오메가버스 등)는 BLGL Flix 글에 없다.

## 8. BL 드라마의 줄거리와 캐릭터 관계를 정리한 데이터베이스와 수집 방법

### Takeaway
가장 큰 것은 MyDramaList이지만 공식 공개 API가 없어 이용자 목록 페이지를 보거나 비공식 API(kuryana, mdlaw)를 써야 한다. BL 드라마만 모은 전문 위키는 이번 조사에서 확인하지 못했다.

### Cited Findings
- MyDramaList에는 이용자가 만든 BL 목록이 많다. 예: "Thai BL Series Since 2014"(2014년 이후 태국 BL 시리즈), "Thai BL/Gay", "BL dramas and movies adapted from comics and novels"(만화·소설 원작 BL) — [MDL 목록: Thai BL Series Since 2014](https://mydramalist.com/list/1NkKGKkL), [MDL 목록: Thai BL/Gay](https://mydramalist.com/list/61Gmjdb3), [MDL 목록: 원작 있는 BL](https://mydramalist.com/list/p1Rzxvm1)
- 목록과 리뷰에 트로프가 적히기도 한다. 예: SOTUS 리뷰의 "Bully romance, Enemies to lovers, Younger seme/older uke, Unrequited love". 다만 이용자마다 표기가 달라 표준화되어 있지 않다(검색 요약) — [MDL 목록](https://mydramalist.com/list/61Gmjdb3)
- MDL 태그는 이용자가 근거 설명과 함께 수정 제안을 내고 승인 담당이 판단해 붙인다. 관련 태그를 묶어 달라는 건의가 있는 것으로 보아 태그 위계는 없다(검색 요약) — [MDL 토론: how the tags work](https://mydramalist.com/discussions/general-discussion/134096-how-the-tags-work), [MDL 건의: tag metadata](https://mydramalist.com/discussions/suggestions/63343-tag-metadata)
- kuryana: MyDramaList의 비공식 JSON API(파이썬 서버리스 스크레이퍼, MIT 라이선스). MDL에 공개 API가 없어서 만들었고 공식 API가 나오면 중단한다고 밝힌다. 기본 주소 https://kuryana.tbdh.app (문서 /docs). 경로: `/v2/search?q=`, `/v2/dramas/{slug}`, `/v2/dramas/{slug}/cast`, `/v2/dramas/{slug}/episodes`, `/v2/dramas/{slug}/reviews`, `/v2/people/{slug}`, `/v2/lists/{id}`, `/v2/users/{username}/dramalist`. 응답은 60초 캐시 — [GitHub tbdsux/kuryana](https://github.com/tbdsux/kuryana)
- mdlaw: 안드로이드 앱의 JSON API를 쓰는 비공식 파이썬 라이브러리. 연구·개인용이라고 밝힌다(검색 요약) — [PyPI mdlaw](https://pypi.org/project/mdlaw/)
- BL 카탈로그를 만들려고 MDL에 API 접근을 문의한 이용자는 이메일로 문의하라는 답을 받았다(검색 요약) — [MDL 토론](https://mydramalist.com/discussions/support/153312-would-like-to-have-a-partenariat-with-you)
- TMDB는 키워드 검색(search/keyword)으로 키워드 ID를 찾고 discover의 `with_keywords`로 작품을 거르는 공식 API 방식을 쓴다(검색 요약) — [TMDB 지원 포럼](https://www.themoviedb.org/talk/628b76ac5cea184d122c137e)
- 나무위키에 "BL 드라마" 문서가 있고(보이즈 러브 문서에서 링크), 분류:BL에 BL 전문 OTT "헤븐리(OTT)" 문서가 있다 — [나무위키 보이즈 러브](https://namu.wiki/w/BL), [나무위키 분류:BL](https://namu.wiki/w/%EB%B6%84%EB%A5%98:BL)
- Heavenly는 한국·태국·일본·대만의 실사 BL 드라마를 수급하는 BL 전문 서비스다 — [Carat](https://carat.im/en/curated/ai-bl-drama-guide)
- 태국 BL 추천 기사 예: PinkNews "13 essential Thai BL shows"(캠퍼스 로맨스, 직장물, 스릴러 등 분류. 검색 요약) — [PinkNews 2026-02-27](https://www.thepinknews.com/2026/02/27/13-essential-thai-bl-shows-to-add-to-watch-list-my-golden-blood-bed-friend)

관련 분류 체계(다국어, 드라마 외)
- AniList: 태그 객체 MediaTag에 설명(description)과 분류(category) 필드가 있고 GraphQL로 태그 전체를 조회할 수 있다. 요청 한도는 공식 문서가 분당 90회, 문서 미러는 임시로 분당 30회라고 적어 서로 다르다(검색 요약) — [AniList 문서: MediaTag](https://anilist.gitbook.io/anilist-apiv2-docs/docs/reference/object/mediatag), [AniList 문서: Rate Limiting](https://docs.anilist.co/guide/rate-limiting)
- ちるちる(일본 BL 만화·소설 리뷰 사이트, 2008년 개설): 작품·작가·성우·뉴스·인터뷰 메뉴와 "詳細検索", "声優カップリング検索"가 있고 화면 언어로 한국어를 고를 수 있다. 상세 검색은 로그인 화면으로 넘어가 회원 가입이 필요하다 — [ちるちる](https://www.chil-chil.net/), [ちるちる 詳細検索(로그인 필요)](https://www.chil-chil.net/searchForm/)
- pixiv百科事典에 BL, 오메가버스 등 용어 문서가 있다(검색 요약) — [pixiv百科事典: omegaverse](https://dic.pixiv.net/a/omegaverse)
- めちゃコミック "知っておきたいBL用語集": 誘い受け, ヘタレ攻め 등 용어 풀이(검색 요약. 기사 주소를 열었을 때는 서점 첫 화면이 나와 본문을 확인하지 못함) — [めちゃコミック](https://mechacomic.jp/free/mechamaga/articles/bl-glossary-for-expert)
- Novel Updates의 태그 목록 페이지는 브라우저에서도 Cloudflare 보안 확인(403)이 떠서 열지 못했다 — [Novel Updates list-tags](https://www.novelupdates.com/list-tags/)
- 태국: 마티촌 기사가 Y 소설의 흔한 갈래로 중국 고대풍, 오메가버스, 직장물, 판타지를 든다(검색 요약) — [Matichon](https://www.matichon.co.th/publicize/news_5298052)
- 영어 위키백과 "Danmei" 문서(중국 BL의 개요, 晋江文学城 설명. 검색 요약) — [Wikipedia: Danmei](https://wikipedia.com/wiki/Danmei)

### Inferences
- "시맨틱 에러"나 태국 BL처럼 특정 드라마의 줄거리와 인물 관계가 필요하면, MDL 작품 페이지를 브라우저로 저장하거나 kuryana의 `/v2/dramas/{slug}`와 `/v2/lists/{id}`를 쓰는 것이 가장 빠르다. kuryana가 줄거리와 태그 필드를 돌려주는지는 README만으로는 확인되지 않았다.
- 비공식 API는 MDL 약관과 충돌할 수 있고 사이트가 바뀌면 깨진다. 수십 편 규모라면 이용자 BL 목록 2~3개를 직접 저장하는 편이 안전하다(추정).
- 라이선스가 열려 있고 덤프·API가 공식 제공되는 곳은 위키백과뿐이다. 한국어·영어·태국어 위키백과의 개별 드라마 문서(줄거리, 등장인물 절)는 CC BY-SA 4.0으로 가장 자유롭게 쓸 수 있다(위키백과 라이선스 근거는 3번 질문 참조).

### Gaps
- MyDramaList의 BL 태그 페이지 주소, 태그가 붙은 작품 수, 이용약관의 자동 수집 조항은 확인하지 못했다.
- BL 드라마 전문 위키(예: Fandom의 BL 드라마 위키)와 전문 사이트(World of BL, BL Watcher 등)는 검색 결과에 나오지 않아 존재와 규모를 확인하지 못했다.
- TMDB의 BL 키워드 ID와 해당 작품 수는 확인하지 못했다.
- 晋江文学城의 태그 목록, 중국 萌娘百科의 耽美 용어 문서, 태국어 Y 용어집은 찾지 못했다.
- ちるちる의 공·수 속성 태그 목록과 등록 작품 수는 로그인 장벽 때문에 확인하지 못했다. 첫 화면의 "total:322432"라는 숫자는 의미를 확인하지 못했다.
- AniList와 Novel Updates의 BL 관련 태그 수는 확인하지 못했다.
