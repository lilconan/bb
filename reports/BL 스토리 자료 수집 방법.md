# BL 자료는 공식 API와 공개 파일에서 가장 많이 나온다

허용된 경로로 BL 참고 자료를 가장 많이 모으는 방법은 한국 플랫폼을 긁는 것이 아니라, 일본·영어권 서비스가 직접 열어 둔 공식 API(프로그램이 자료를 받아 가도록 서비스가 열어 둔 창구)를 스크립트로 호출하고 이미 공개된 데이터 파일을 내려받는 것이다. 小説家になろう, ムーンライトノベルズ, MangaDex 세 곳의 공식 API만으로 BL 작품의 **줄거리와 태그 81,478건**을 받을 수 있고, AO3 작품 **약 1,300만 건의 제목·관계·태그**는 7.36GB 파일 하나에, 캐릭터 설정 전문은 **캐릭터 카드 19만 건** 묶음과 Chub.ai 공개 API에 있다. 경쟁 유튜브 채널은 YouTube Data API(하루 10,000유닛)로 영상 목록·설명·댓글을 받고, Gemini API에 영상 주소를 넣어 줄거리·캐릭터·세계관을 묻는 방식이 무료로 **하루 영상 8시간 분량**(4분 영상이면 약 120편, 계산값)까지 된다. 사용자가 떠올린 영상 하단의 제미나이 버튼(공식 이름 "시청하면서 YouTube에 물어보기")은 한국과 한국어가 지원 목록에 있지만, 일부 영상에만 뜨고 Shorts는 아직 지원 전이며 스크립트로 호출할 공식 방법이 없어 손으로 몇 편 확인하는 용도에 머문다. 한국어 자료는 사정이 반대다. 리디(BL 약 3만 9,800건), 제타(`#bl` 검색 "9,999+개"), 크랙, 나무위키는 약관이나 봇 차단이 자동 수집을 막거나 제한하고 있어 브라우저로 직접 열어 읽어야 한다. 대신 리디 BL 키워드 163개, 나무위키 "공수(동인)" 문서처럼 장르 문법을 한두 쪽에 압축한 자료가 있어 양이 아니라 밀도로 쓸 수 있다. 결국 "대량은 해외 공식 경로에서 스크립트로, 한국어는 소량을 손으로"가 규모와 안전을 함께 얻는 구성이다.

> **표기와 한계.** 기준 시점은 2026년 12월이고, 수치 대부분은 조사 노트가 2026-12-13에 확인한 값이다. 본문에서 "(추정)"은 근거에서 끌어낸 판단이나 실측하지 않은 값, "(계산값)"은 확인된 수치로 셈한 값, "(확인하지 못함)"은 조사에서 원문이나 수치를 얻지 못한 항목, "(검색 요약)"은 원문을 열지 못하고 검색 결과 요약으로만 본 내용이다. 표의 난이도는 "개발 경험은 없지만 Claude Code로 스크립트를 만들어 실행할 수 있는 사람"을 기준으로 이 보고서가 매긴 평가이며 측정값이 아니다. 로그인·성인 인증·CAPTCHA·봇 차단을 우회하는 방법은 조사하지 않았고 이 보고서도 다루지 않는다. **법률 관련 내용은 일반적인 정보이며 법률 자문이 아니다.**

## 공식 API 세 곳이 BL 줄거리 8만 건을 하루 안에 내준다

소설 본문은 거의 모든 사이트가 약관, 로그인, 봇 차단으로 막아 두었다. 반면 "어떤 인물이 어떤 관계로, 어떤 설정에서 출발하는가"가 압축된 줄거리와 태그는 운영자가 API나 파일로 직접 내주는 곳이 있고, "최대한 많이"라는 조건에 가장 잘 맞는 것이 이 경로다. 조사에서 수치를 확인한 경로를 한 표에 놓으면 다음과 같다.

| 경로 | 얻는 것 | 규모 | 절차 | 무료 한도 | 난이도 | 약관·법률 제약 |
|---|---|---|---|---|---|---|
| [なろう小説API](https://dev.syosetu.com/man/api/) | 일본어 줄거리, 키워드, 포인트 | BL 24,307건 | `isbl=1`로 500건씩, 구간을 나눠 호출 | 제한 없음(도입 가능성 명시) | 낮음 | 캐시는 2주 안에 갱신·삭제, 본문 없음 |
| [なろうR18小説API](https://dev.syosetu.com/xman/api/) | 같은 항목(성인 구역) | BL 41,131건 | `nocgenre=3`으로 500건씩, 17구간 이상(계산값) | 같음 | 낮음 | 18세 미만에게 보여 주면 안 됨 |
| [MangaDex API](https://api.mangadex.org/docs/2-limitations/) | 영어 줄거리, 태그, 원작 언어 | BL 16,040건 | 태그 ID로 100건씩, 언어·연도로 나눠 호출 | IP당 초당 약 5회 | 낮음 | User-Agent 필수, 1만 번째 이후 거절 |
| [AniList GraphQL](https://docs.anilist.co/guide/rate-limiting) | 영어 줄거리, 순위가 붙은 태그 | 소설 323건, 애니메이션 406건, 만화 3,150건 초과 | GraphQL 질의, 연도·국가로 나눠 호출 | 분당 30회(현재) | 중간 | 5,000번째 이후 거절 |
| [AO3 메타데이터 파일](https://huggingface.co/datasets/trentmkelly/archiveofourown-meta) | 제목, 관계·캐릭터·추가 태그, 등급 | 약 1,300만 건(M/M만 추리면 수백만 건, 추정) | 7.36GB 파일 내려받기 | 한도 없음 | 낮음 | CC BY-NC 4.0 표시, 요약문·인기 지표 없음 |
| [AO3 직접 수집](https://archiveofourown.org/tags/M*s*M/works) | 요약문, 태그, kudos | M/M 7,792,904건 | 검색 결과 스크래핑 | 5초 지연이면 약 22.5일(계산값) | 높음 | 상업용 생성형 AI 목적 스크래핑 금지, 429 응답 잦음. 권하지 않음 |
| [리디 BL 분류](https://ridibooks.com/category/list) | 소개글, 하위 장르, 별점 분포, 회차 수 | 4개 분류 39,768건 | 브라우저로 목록·베스트 열람 | 해당 없음 | 낮음(손으로) | 약관이 자동화 수단의 반복 행위 금지 |
| [조아라 비공식 SDK](https://github.com/re0nyaa/joara-sdk) | 제목, 작가, 총 편수, 줄거리 | BL 수 확인하지 못함 | 게스트 토큰으로 검색·랭킹 조회 | 미공개 | 중간 | 비공식 도구, 동작 미검증 |

### 일본 투고 사이트 두 곳과 MangaDex는 키 없이 열려 있다

小説家になろう의 공식 API는 `https://api.syosetu.com/novelapi/api/`에 GET 요청을 보내면 한 번에 최대 500건씩 제목, 작가, 줄거리(story), 키워드, 장르, 글자 수, 포인트, 북마크 수를 돌려준다. 본문 항목은 없다. `isbl=1`을 붙이면 "ボーイズラブ" 키워드가 든 작품만 나오고, 조사일에 직접 호출한 총건수는 **24,307건**(전체 1,281,280건 가운데)이었다 ([なろう小説API](https://dev.syosetu.com/man/api/), [호출 결과](https://api.syosetu.com/novelapi/api/?out=json&lim=1&isbl=1&of=t-n-k)). 성인 사이트용 なろうR18小説API는 구조가 같고, `nocgenre=3`이 ムーンライトノベルズ의 BL 구역으로 **41,131건**이다 ([なろうR18小説API](https://dev.syosetu.com/xman/api/), [호출 결과](https://api.syosetu.com/novel18api/api/?out=json&lim=1&nocgenre=3&of=t-n-k-ng-s)). 두 문서 모두 인증이나 API 키를 요구하지 않는다. 일반 API 문서는 이용 제한을 지금은 두지 않지만 부하에 따라 도입할 수 있다고 적고, 캐시는 길어도 2주 안에 갱신하거나 지우라고 한다. R18 API로 얻은 정보는 18세 미만에게 보여 주면 안 된다는 조건이 붙는다.

절차는 단순하다. Claude Code에 "`out=json`, `isbl=1`(R18은 `nocgenre=3`), `lim=500`으로 두고 시작 위치 `st`를 올려 가며 응답을 JSONL 파일로 저장하는 스크립트"를 요청한다. 다만 `st`의 상한이 2,000이라 조건 하나로는 2,499건까지만 넘길 수 있다. 갱신일 범위나 글자 수 같은 조건으로 구간을 나눠야 하고, ムーンライト BL은 17구간 이상이 필요하다(계산값). 조사에서는 총건수만 확인했고 구간을 나눠 전량을 끝까지 받아 보지는 않았다(확인하지 못함).

MangaDex도 공식 API가 무료이고 읽기에는 인증이 필요 없다. 태그 77개 가운데 "Boys' Love"(ID `5920b825-4181-4a17-beeb-9918b0ff7a30`)가 붙은 작품은 **16,040건**이고, 원작 언어는 일본어 12,429건, 한국어 2,334건, 중국어 984건, 영어 212건이다. 항목마다 제목, 다른 제목, 줄거리(description), 원작 언어, 연재 상태, 연도, 수위, 태그가 들어 있다 ([MangaDex API /manga/tag](https://api.mangadex.org/manga/tag), [BL 태그 조회](https://api.mangadex.org/manga?limit=1&includedTags%5B%5D=5920b825-4181-4a17-beeb-9918b0ff7a30&contentRating%5B%5D=safe&contentRating%5B%5D=suggestive&contentRating%5B%5D=erotica&contentRating%5B%5D=pornographic)). 영어 번역이 있는 BL은 11,944건이지만 한국어 번역이 있는 것은 8건뿐이어서 영어 줄거리를 읽는다고 생각해야 한다. 제한은 IP당 초당 약 5회, 모든 요청에 실제 User-Agent 필수, 한 번에 100건, 그리고 시작 위치와 건수의 합이 10,000을 넘으면 거절이다 ([MangaDex docs: limitations](https://api.mangadex.org/docs/2-limitations/)). 16,040건은 이 한도를 넘으므로 원작 언어로 나누고, 일본어 12,429건은 연도나 연재 상태로 한 번 더 나눈다. 100건씩 약 161회 요청이면 몇 분 안에 끝난다(계산값).

AniList는 공개 데이터를 인증 없이 조회하는 GraphQL API다. 문서상 분당 90회지만 현재는 분당 30회로 묶여 있고 응답 헤더에서도 30이 확인됐다. "Boys' Love" 태그가 붙은 항목은 애니메이션 406건, 소설 323건이고, 만화 유형은 3,150건이 넘는다는 것까지만 확인됐다. 5,000번째 이후 항목은 API가 거절하므로 연도나 국가로 나눠야 한다 ([AniList docs: rate limiting](https://docs.anilist.co/guide/rate-limiting), [AniList GraphQL endpoint](https://graphql.anilist.co)). 태그 검색이 BL 비중이 낮은 작품도 함께 돌려주므로 태그 순위 조건을 걸어야 한다(추정). 질의문을 따로 써야 해서 앞의 세 API보다 한 단계 어렵다.

なろう, ムーンライト, MangaDex를 합친 81,478건은 요청 300회 안팎이면 받는 양이어서 하루 안에 끝난다(계산값이며 실제로 끝까지 실행해 보지는 않음). 언어는 일본어와 영어지만 줄거리와 태그는 짧아 나중에 번역하기 쉽다.

### AO3는 긁지 않고 1,300만 건짜리 파일을 받는다

AO3는 단일 자료원으로 가장 크다. M/M 카테고리가 **7,792,904건**이고 작품마다 팬덤·관계·캐릭터·추가 태그가 붙는다 ([AO3 M/M works](https://archiveofourown.org/tags/M*s*M/works)). 그러나 직접 긁는 길은 닫혀 있다고 보는 편이 맞다. 공식 API가 없고, 조사 중 AO3에 보낸 요청 6건 가운데 4건이 429·503으로 막혔다. 수집 도구 AO3Scraper가 지키라고 하는 5초 지연으로 M/M 목록 389,646쪽을 넘기면 쉬지 않고 돌려도 약 22.5일이 걸린다(계산값) ([GitHub: radiolarian/AO3Scraper](https://github.com/radiolarian/AO3Scraper)). 2024년 11월 시행된 약관의 FAQ는 상업용 생성형 AI의 재료를 얻으려는 스크래핑을 금지하고, 서버에 부담을 주는 스크래핑 계정을 정지한다고 한다. 이 내용은 2차 자료가 인용한 것이고 공식 FAQ 원문은 429로 열지 못했다 ([roborhythms: AO3 AI Policy](https://www.roborhythms.com/?p=36310)). 2025년 4월에는 작품 약 1,260만 건의 전문을 올린 Hugging Face 데이터셋이 팬 작가들과 운영 단체의 DMCA 삭제 요청으로 비활성화됐다 ([GIGAZINE 2025-06-27](https://gigazine.net/gsc_news/en/20250627-fanfiction-battle-against-ai)).

대신 메타데이터만 담은 파일이 남아 있다. Hugging Face의 `trentmkelly/archiveofourown-meta`는 공개 작품 **약 1,300만 건**의 id, 제목, 작가, 팬덤, 등급, 카테고리, 관계, 캐릭터, 경고, 추가 태그, 언어, 게시일, 완결 여부, 챕터 수, 단어 수를 JSONL 한 파일(7.36GB)에 담았고 라이선스 표시는 CC BY-NC 4.0이다 ([Hugging Face: trentmkelly/archiveofourown-meta](https://huggingface.co/datasets/trentmkelly/archiveofourown-meta)). 내려받은 뒤 카테고리에 M/M이 든 행만 고르면 수백만 건의 "제목 + 관계 + 캐릭터 + 추가 태그"가 남는다(추정, 실제 행 수는 세어 보지 않음). 요약문과 kudos(인기 지표)는 이 파일에 없다. 인기 기준으로 고르려면 kudos와 조회수가 함께 든 작은 자료를 덧붙인다. 학술 논문용으로 공개된 Zenodo 자료(203MB, CC BY 4.0, 본문 없이 작품 URL과 kudos·조회수·태그), 본문까지 든 `ao3_random_subset` 64,000건(라이선스 표시 없음), 요약·태그·본문이 한 열에 합쳐진 347,887건짜리 데이터셋이 있다 ([Zenodo 15330747](https://zenodo.org/records/15330747), [Hugging Face: ao3_random_subset](https://huggingface.co/datasets/midwestern-simulation-active/ao3_random_subset/blob/main/README.md), [Hugging Face: mid-training-40b-fixed-ao3](https://huggingface.co/datasets/storagestuffnobody/mid-training-40b-fixed-ao3)). 뒤의 둘은 출처와 작가 동의가 불분명하고, 삭제된 전문 묶음의 파생물일 가능성이 있다(추정). 본문이 든 데이터셋은 언제든 내려갈 수 있다는 점도 감안해야 한다.

AO3의 요약문을 대량으로, 접근 제한 없이 얻는 기성 경로는 찾지 못했다(확인하지 못함). 인기작 몇백 편의 요약은 kudos순 정렬 페이지를 사람이 읽거나, 사이트가 제공하는 작품별 내려받기 기능(EPUB·HTML·PDF 등)으로 소량 받는 정도가 한계다(추정) ([PyPI: ao3-api](https://pypi.org/project/ao3-api/)). 한국어로 쓰인 AO3 작품 수는 언어 필터가 429·503으로 막혀 확인하지 못했다.

### Wattpad·pixiv·晋江은 대량 수집 대상에서 뺀다

나머지 대형 사이트는 길이 좁다. Wattpad는 약관에 "Don't scrape Wattpad."라는 항목을 두고 수동·자동 수집을 모두 금지한다 ([Wattpad Terms of Service](https://policies.wattpad.com/terms/)). pixiv는 2023년 5월 31일 약관 개정으로, 투고 작품을 AI 학습 같은 정보 해석에 써서 투고자에게 불이익을 주는 행위를 금지했다 ([pixiv 공지 9640](https://www.pixiv.net/info.php?id=9640)). 중국의 晋江文学城과 长佩는 줄거리·태그를 대량으로 받는 공개 경로를 찾지 못했다(확인하지 못함). 중국 원작은 MangaDex의 중국어 원작 BL 984건으로 우회하는 편이 현실적이다(추정). Hugging Face에서 "danmei", "boys love", "jjwxc"를 검색하면 0건이고, BL만 골라 정리한 공개 데이터셋은 찾지 못했다 ([Hugging Face datasets search](https://huggingface.co/api/datasets?search=danmei)). 영어 본문 표본이 필요하면 BL 장르가 따로 있는 ScribbleHub의 약 17,500개 시리즈·373,000개 챕터를 장르·태그와 함께 담은 데이터셋이 있다 ([Hugging Face: RyokoAI/ScribbleHub17K](https://huggingface.co/datasets/RyokoAI/ScribbleHub17K)). Hugging Face의 라이선스 표시(MIT, Apache-2.0 등)는 올린 사람이 붙인 것이어서 원작자의 허락을 뜻하지 않는다.

### 한국 플랫폼은 리디 목록까지가 한계이고 약관이 자동화를 막는다

한국 플랫폼 가운데 BL 작품 수를 숫자로 확인할 수 있었던 곳은 리디뿐이다. BL 웹소설 2,580건, BL 소설 e북 21,897건, BL 웹툰 6,191건, BL 만화 e북 9,100건으로 **약 3만 9,800건**이다 ([리디 분류 목록](https://ridibooks.com/category/list), [BL 웹소설 분류](https://ridibooks.com/category/books/4150), [BL 소설 e북 분류](https://ridibooks.com/category/books/4100)). 이 건수가 시리즈 단위인지 권 단위인지는 확인하지 못했다. 로그인 없이 열리는 목록·베스트 페이지에는 성인 전용 작품까지 포함해 제목, 작가, 하위 장르, 소개글, 별점 분포, 총 회차 수, 무료 회차 수가 60건씩 실려 있고, BL 웹소설 베스트는 200위까지 나온다 ([BL 웹소설 베스트](https://ridibooks.com/bestsellers/bl-webnovel)). 키워드와 리뷰는 상세 페이지에 있는데 성인 전용 작품은 상세 페이지가 로그인 안내로 바뀐다. BL 웹소설 인기순 첫 쪽 60건 가운데 59건이 성인 전용이었으므로 키워드와 리뷰는 대부분 인증 뒤에 있다. e북·웹툰·만화 분류는 한 정렬 기준으로 100쪽(6,000건)까지만 넘겨진다.

문제는 약관이다. 리디 이용약관 v5.1은 회사가 허용하지 않은 매크로·스크립트·봇·스크래핑 같은 자동화 수단으로 특정 행위를 반복하는 것을 금지 행위로 든다 ([리디 이용약관](https://policy.ridi.com/legal/terms/)). 목록 페이지는 robots.txt 차단 대상이 아니지만 약관이 앞선다. 그래서 리디는 스크립트 대상이 아니라 사람이 읽는 자료로 두는 편이 안전하다. BL 웹소설 베스트 200위와 "별점1000개이상" 키워드가 붙은 작품의 소개글을 브라우저로 읽으면 된다. 소개글에는 작가가 직접 적은 키워드 줄(예: `#역키잡 #착각계`)이 섞여 있는 경우가 있어 인물 유형과 도입 구도를 익히는 데 쓸 수 있다(비성인 작품 한 건에서 본 형식을 일반화한 추정) ([리디 작품 예](https://ridibooks.com/books/945059008)).

나머지 한국 플랫폼은 BL 규모를 확인하지 못했다. 조아라는 화면을 자바스크립트로 그려 HTML에 정보가 없고, 비로그인 게스트 토큰으로 검색·베스트 랭킹·줄거리를 조회한다는 비공식 SDK가 있으나 BL 분류 코드와 실제 동작은 시험하지 않았다 ([re0nyaa/joara-sdk](https://github.com/re0nyaa/joara-sdk)). 네이버는 약관으로 자동화 수단 수집을 금지하고 네이버 웹소설은 robots.txt로 전체를 막는다 ([네이버 이용약관](https://policy.naver.com/policy/service.html), [네이버 웹소설 robots.txt](https://novel.naver.com/robots.txt)). 포스타입은 약관에 스크래핑 금지를 적고 AI 수집 봇 30여 종을 이름으로 차단한다 ([포스타입 이용약관](https://www.postype.com/tos), [포스타입 robots.txt](https://www.postype.com/robots.txt)). 블라이스는 2026년 6월 30일 종료됐다 ([MTN 2026-03-10](https://news.mtn.co.kr/news-detail/2026031016110152682)). 카카오페이지·봄툰·투비컨티뉴드는 BL만 센 숫자가 없고, 사이트맵은 주소 목록일 뿐 장르 정보가 없어 BL을 고르려면 주소를 하나씩 열어야 한다 ([봄툰 사이트맵](https://www.bomtoon.com/sitemap.xml), [투비컨티뉴드 사이트맵](https://tobe.aladin.co.kr/ucl_editor/sitemap/sitemap_tobelogseries_1.xml)). 줄거리와 결말까지 정리된 한국어 자료는 플랫폼 밖의 나무위키 작품 문서와 더쿠 BL 게시판 추천 글인데, 둘 다 자동 요청에 403을 돌려주므로 리디 베스트에서 고른 제목을 브라우저로 찾아 읽는 순서가 맞다 ([나무위키 robots.txt](https://namu.wiki/robots.txt), [더쿠 robots.txt](https://theqoo.net/robots.txt)).

## 캐릭터 설정 전문은 해외 카드 저장소에, 한국어 유행은 제타에 있다

AI 캐릭터 채팅 플랫폼의 공개 설정은 소설 줄거리와 다른 재료다. 인물의 성격·외형·말투, 세계관, 대화가 시작되는 첫 장면이 따로 적혀 있어 캐릭터 시트와 도입부의 견본이 된다. 사용자가 꼽은 크랙과 제타는 로그인 없이 볼 수 있지만 내려받기 기능이 없고 약관이 자동 수집을 제한한다. 반대로 해외에는 설정 전문을 표준 파일로 내려받게 만든 저장소와 이미 묶인 파일이 있다.

| 경로 | 공개 범위 | 규모 | 절차 | 무료 한도 | 난이도 | 약관·법률 제약 |
|---|---|---|---|---|---|---|
| [Hugging Face `AUTOMATIC/jaicards`](https://huggingface.co/datasets/AUTOMATIC/jaicards) | 카드 전체(표준 V2 형식) | 19만 건(BL 건수는 세지 않음) | 압축 파일을 받고 내장 탐색 페이지에서 태그로 거름 | 한도 없음 | 낮음 | 2024년 2월 자료, 출처 익명, 제작자 동의 불명 |
| [Chub.ai 공개 API](https://api.chub.ai/search?first=2&page=1&namespace=characters&nsfw=true&nsfl=false&count=true&sort=star_count&topics=Gay) | 카드 전체(성격, 시나리오, 첫 메시지, 예시 대화, 로어북) | 전체 표시 100,000건(상한 추정). 태그별 Gay 2,526 / mlm 937 / Yaoi 185 / BL 51 | 검색 API로 목록, 카드 단건 API로 전문 | 미공개 | 중간 | 약관 원문 확인하지 못함, 본 사이트는 자동 접근 403, 성인 수위 많음 |
| [RisuRealm API](https://risurealm-site.pages.dev/help/api) | 카드 전체 | 색인 9,551건, `tag:BL` 4건 | 문서화된 내려받기 API | 속도 제한 있음(수치 미공개) | 낮음 | 문서에 없는 엔드포인트 사용 금지, 비상업 카드는 비상업 이용만 |
| [`raincandy-u/chub-ai-cards`](https://huggingface.co/datasets/raincandy-u/chub-ai-cards) | 카드 주요 필드 | 6,448건 | 파일 1개 내려받기 | 한도 없음 | 낮음 | 제작자 동의 불명 |
| [`Gryphe/CharcardCodex`](https://huggingface.co/datasets/Gryphe/CharcardCodex) | 이름, 성별, 나이, 외형, 성격, 배경 | 5만 건 이상 | 내려받기 | 한도 없음 | 낮음 | 라이선스 unknown, 성인 수위 경고 |
| [제타](https://zeta-ai.io/ko/search?keyword=%23bl) | 소개(세계관), 캐릭터 설정, 도입부, 태그, 대화 수 | `#bl` "9,999+개", 누적 플롯 약 300만 개(전 장르) | 브라우저로 검색·랭킹을 내려 읽고 프로필 페이지 저장 | 해당 없음 | 낮음(손으로) | 약관이 스크립트·에이전트·봇 접속 금지 |
| [크랙](https://crack.wrtn.ai/) | 상세 설명, 프롤로그, 태그, 수치 | BL 탭(총수 미공개) | 브라우저로 BL 탭에서 상세 페이지 열람 | 해당 없음 | 낮음(손으로) | 얻은 정보의 무단 복제·유통·상업 이용 금지 |
| [로판AI](https://rofan.ai/) | 세계관, 캐릭터 소개, 첫 메시지 | 확인하지 못함 | 브라우저 열람 | 해당 없음 | 낮음(손으로) | 크롤링 금지 명문 없음, 서비스 무단 복제 금지 |

### 표준 카드 한 장이 캐릭터·도입부·세계관을 나눠 담는다

해외 자료의 공통 형식은 캐릭터 카드 V2·V3다. 설정을 JSON으로 적어 PNG 이미지 안에 넣는 커뮤니티 표준이고, 핵심 필드는 `description`과 `personality`(캐릭터 설정), `scenario`와 `first_mes`(도입 상황과 첫 대사), `mes_example`(예시 대화), `character_book`(카드에 내장된 세계관 사전), `tags`다 ([character-card-spec-v2](https://github.com/malfoyslastname/character-card-spec-v2), [character-card-spec-v3](https://github.com/kwaroran/character-card-spec-v3/blob/main/SPEC_V3.md)). 제타의 "소개·캐릭터·에피소드"와 크랙의 "상세 설명·시작설정"을 이 필드 이름에 맞춰 적어 두면 국내외 자료가 한 표로 합쳐진다(추정).

가장 빠른 길은 Hugging Face의 `AUTOMATIC/jaicards`다. JanitorAI 카드 **19만 건**을 V2 형식으로 바꾼 묶음이고, 이미지 없는 JSON 묶음(`cards-js.7z`)과 태그 필터·인기순 정렬이 되는 로컬 탐색 페이지가 들어 있다. 2024년 2월 자료이고 "익명을 원한 출처에게서 받았다"고만 적혀 있어 제작자 동의 여부는 알 수 없다 ([Hugging Face AUTOMATIC/jaicards](https://huggingface.co/datasets/AUTOMATIC/jaicards)). 이 밖에 Chub 카드 6,448건을 표 하나로 담은 파일과, 여러 출처의 카드 5만 건 이상에서 이름·성별·나이·외형·성격·배경을 뽑은 파생 자료가 있다. 이 파일들 안에 BL 계열 카드가 몇 건인지는 내려받아 세어 보지 않았다(확인하지 못함).

최신 자료가 필요하면 Chub.ai의 공개 API를 쓴다. 검색 API(`https://api.chub.ai/search`)는 인증 없이 응답했고 이름, 경로, 한 줄 소개, 태그, 토큰 수, 별 수, 대화 수를 쪽 단위로 돌려준다. 태그별 결과 수는 Gay 2,526건, mlm 937건, Yaoi 185건, BL 51건이며 표기가 통일되지 않아 서로 겹친다. 카드 단건 API(`https://api.chub.ai/api/characters/{제작자}/{카드}?full=true`)는 성격, 시나리오, 첫 메시지, 예시 대화, 내장 로어북까지 돌려주고, 카드 가져오기 기능이 있는 프로그램 SillyTavern도 이 주소를 인증 헤더 없이 쓴다 ([Chub 검색 API](https://api.chub.ai/search?first=2&page=1&namespace=characters&nsfw=true&nsfl=false&count=true&sort=star_count&topics=Yaoi), [SillyTavern content-manager.js](https://github.com/SillyTavern/SillyTavern/blob/release/src/endpoints/content-manager.js)). 주의할 점이 셋 있다. Chub의 이용약관 원문은 열지 못해 카드 소유권과 자동 접근 조항을 확인하지 못했다. `chub.ai` 본 사이트는 자동 요청에 403을 돌려준다. 남남 로맨스 계열 태그는 성인 수위 비중이 높다. RisuRealm은 내려받기 API를 문서로 공개하고 한국어 카드가 섞여 있지만, 색인 9,551건 가운데 `tag:BL`이 4건뿐이라 BL 자료원으로는 작다 ([RisuRealm API 문서](https://risurealm-site.pages.dev/help/api), [RisuRealm tag:BL](https://realm.risuai.net/?q=tag%3ABL), [risurealm_search](https://github.com/deveworld/risurealm_search)).

빼야 할 경로도 분명하다. JanitorAI는 캐릭터의 절반가량이 정의를 숨기는데, 숨겨진 정의를 복원한다고 설명되는 도구(DataCat 등)는 비공개 프롬프트 추출이므로 수집 대상에서 제외한다 ([SillyTavern-CharacterLibrary](https://github.com/Sillyanonymous/SillyTavern-CharacterLibrary)). Character.AI는 학술 연구가 수집한 약 300만 캐릭터 가운데 정의가 공개된 것이 약 4%여서 설정 자료로 쓰기 어렵다 ([arXiv 2505.13354](https://arxiv.org/html/2505.13354v1)).

### 제타는 세계관·인물·도입부를 다 보여 주고, 크랙은 독자용 소개만 보여 준다

한국어 BL 설정을 가장 풍부한 항목으로 볼 수 있는 곳은 제타다. 플롯 프로필 페이지(`https://zeta-ai.io/ko/plots/{id}/profile`)는 로그인 없이 열리고, 한 줄 소개, 해시태그 8~10개, 대화 수, 세계관 소개, 등장인물별 이름·성별·나이·성격·외형, 도입 지문과 첫 대사, 제작자 코멘트를 한 쪽에 보여 준다. `#bl` 플롯 3건을 열어 보니 소개 475~878자, 캐릭터 1,049~1,539자, 에피소드 585~805자였다 ([제타 플롯 프로필 예시](https://zeta-ai.io/ko/plots/27371e35-dddb-48ac-a870-ef813da2a063/profile)). 규모는 누적 플롯 약 300만 개(전 장르)이고 ([전자신문 2026-07-30](https://v.daum.net/v/pQXxAsrNEz)), `#bl` 검색 결과는 "9,999+개의 플롯"으로만 표시돼 실제 수를 알 수 없다 ([제타 검색 #bl](https://zeta-ai.io/ko/search?keyword=%23bl)). BL 비중을 밝힌 공식 수치는 찾지 못했다. BL은 랭킹의 독립 장르 필터이고, 트렌딩 상위에서 태그까지 읽힌 12개 가운데 7개에 `#bl`이 붙어 있었다 ([제타 랭킹](https://zeta-ai.io/ko?tab=ranking)). 다만 그중 6개는 `#hl`을 함께 달아 이용자가 성별을 정하는 방식이므로, BL 전용 설정을 고르려면 `#다공일수`, `#오메가버스`처럼 장르 고유 태그를 함께 봐야 한다(추정). 이용자 규모는 조사 기관마다 달라 제타가 월 129만 명(모바일인덱스, 2026년 상반기 평균)에서 402만 명(와이즈앱, 2026년 2월), 크랙이 53만 명에서 98만 명으로 나온다 ([바이라인네트워크 2026-09-18](https://byline.network/2026/09/17-608/), [딜사이트 2026-08-25](https://dealsite.co.kr/articles/167500)).

크랙은 공개 범위가 좁다. 스토리 상세 페이지(`https://crack.wrtn.ai/detail/{id}`)에 한 줄 소개, 해시태그, 상세 설명(예시 1,644자), 시작설정(프롤로그 지문과 첫 대사), 대화 수와 좋아요 수가 나오고, 제작자의 프롬프트 본문은 공개 데이터에 없다 ([크랙 상세 예시](https://crack.wrtn.ai/detail/6b06a5f2583c1f292ac6109d)). 독자에게 보여 주려고 다듬은 글이어서 트레일러 문구나 도입부 연출을 참고하기에는 오히려 맞다(추정). BL 탭은 "BL 크랙 오리지널", "BL 인기 신작", "BL 모아보기"로 나뉘고, 목록에는 제목·대화 수·제작자만 있어 소개와 태그는 상세 페이지에 들어가야 보인다 ([크랙 홈](https://crack.wrtn.ai/)). 로판AI는 세계관(예시 1,723자), 캐릭터 소개(2,907자), 첫 메시지를 화면에 그대로 보여 준다 ([로판AI 캐릭터 예시](https://rofan.ai/character/8c31b063-2ffa-479b-82b9-6e4331cea66d)). 성인 전용으로 표시된 작품이 비로그인 목록에서 어떻게 가려지는지는 두 서비스 모두 확인하지 못했다.

세 서비스 모두 자동 수집은 권하기 어렵다. 제타 약관은 회사의 사전 승낙 없이 에이전트·스크립트·스파이더 같은 자동화 수단으로 접속하는 행위와 자동화 프로그램·매크로·봇의 반복 이용을 금지한다 ([제타 이용약관](https://zeta-ai.io/ko/policy/terms)). 크랙을 운영하는 뤼튼의 약관에는 크롤링·스크래핑이라는 낱말이 없지만, 서비스에서 얻은 정보를 무단으로 복제·유통하거나 상업적으로 이용하는 행위를 금지한다 ([뤼튼 서비스 이용약관](https://login.wrtn.ai/policy/service)). 바베챗은 스크래핑과 자동화된 데이터 수집을 명문으로 금지한다 ([바베챗 이용약관](https://babechat.ai/policy/terms-of-service)). 내부 API를 감싼 비공식 도구가 GitHub에 있으나 두 작성자 모두 약관 위반과 계정 정지 가능성을 스스로 경고한다 ([zetapi](https://github.com/amane1201/zetapi), [crack-mcp](https://github.com/parkjaehyeon12354/crack-mcp)). 약관의 "자동화된 수단"에는 AI 에이전트가 브라우저를 대신 조작하는 방식도 들어간다고 보는 편이 안전하다(추정).

그래서 국내 플랫폼은 사람이 브라우저로 읽는다. 제타는 검색·랭킹 목록에 이미 제목, 한 줄 소개, 태그, 대화 수가 있어 목록만 내려 읽어도 유행 소재와 관계 구도가 보인다. 실측하지 않은 추정이지만 목록은 10분에 300~500건, 프로필 상세는 한 시간에 90~180건, 크랙 상세는 한 시간에 60~120건을 읽고 저장할 수 있고, 정렬 기준을 바꿔 가며 모아도 중복을 뺀 1,000~3,000건이 현실적인 상한이다. 조사 노트는 4분 영상 한 편을 기획하는 데 제타 BL 랭킹 상위 100~300건의 상세와 태그 검색 목록 1,000건 안팎이면 충분하다고 본다(추정). 확인한 네 서비스(크랙, 제타, 바베챗, 로판AI) 모두 캐릭터 설정의 권리가 제작자 개인에게 있다고 약관에 적으므로, 읽은 설정은 관계 구도와 도입 상황의 유형을 파악하는 데 쓰고 문장과 고유 명칭은 가져오지 않는다.

## 유튜브는 Data API로 목록을, Gemini API로 줄거리를 받는다

경쟁 채널 영상은 이 프로젝트에서 유일하게 "완성된 결과물"을 보여 주는 자료다. 모을 것은 두 가지다. 영상 겉의 정보(제목, 설명, 태그, 조회수, 댓글)와 영상 속의 이야기(줄거리, 인물, 세계관)다. 앞의 것은 YouTube Data API가, 뒤의 것은 Gemini API가 맡고, 사용자가 생각한 영상 하단 버튼은 그 사이에서 손으로 확인하는 도구가 된다.

| 경로 | 얻는 것 | 규모·무료 한도 | 절차 | 난이도 | 약관·법률 제약 |
|---|---|---|---|---|---|
| [시청하면서 YouTube에 물어보기](https://support.google.com/youtube/answer/14110396?hl=ko) 버튼 | 영상별 요약과 질의응답 | 한 편씩 손으로. 일부 영상만, Shorts 미지원. 횟수 제한 미공개 | 영상 아래 아이콘을 눌러 질문 | 매우 낮음 | 자동 호출 방법 없음, 대화는 45일 뒤 삭제 |
| [Gemini API 유튜브 주소 입력](https://aistudio.google.com/docs/video-understanding) | 화면과 음성을 읽은 줄거리·캐릭터·세계관 | 무료 하루 영상 8시간(4분 영상 120편, 계산값), 요청당 영상 10개 | 주소마다 같은 프롬프트를 보내고 응답 저장 | 낮음~중간 | 공개 영상만, 미리보기 기능, 하루 요청 수 미공개, 무료 등급 데이터는 제품 개선에 쓰임 |
| [Gemini Notebook(NotebookLM)](https://support.google.com/gemininotebook/answer/16215270?hl=en) | 자막 텍스트 기반 질의응답 | 노트북 100개 × 소스 50개 | 웹 화면에서 주소 추가 | 매우 낮음 | 자막 있는 공개 영상만, 말소리 없는 영상 불가 |
| [YouTube Data API v3](https://developers.google.com/youtube/v3/determine_quota_cost) | 제목, 설명, 태그, 조회수, 좋아요 수, 댓글 | 하루 10,000유닛(메타데이터 50만 편 또는 댓글 100만 스레드, 이론값), 검색은 하루 100회 | 채널 → 재생목록 → 영상 → 댓글 순으로 호출 | 낮음 | 통계는 30일 넘게 저장 금지, 개인 식별 정보 수집 금지 |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp/releases/latest), [youtube-transcript-api](https://pypi.org/project/youtube-transcript-api/) | 자막 텍스트 | 한도 미공개 | 가정용 회선에서 간격을 두고 실행 | 중간 | 약관의 자동화 수단 금지에 걸릴 소지, 클라우드 IP 차단 |
| 영상 내려받기 뒤 OCR·음성 인식 | 화면 자막, 음성 | 해당 없음 | 해당 없음 | 높음 | 다운로드 금지 조항. 제외 |

### 영상 하단 제미나이 버튼은 손으로 몇 편만 쓴다

영상 아래 제미나이 버튼의 공식 이름은 "시청하면서 YouTube에 물어보기(Ask YouTube)"다. YouTube 고객센터의 지원 목록에 대한민국과 한국어가 들어 있고, 조건은 로그인과 최소 연령 충족뿐이며 Premium 가입 조건은 적혀 있지 않다 ([YouTube 고객센터](https://support.google.com/youtube/answer/14110396?hl=ko)). 그러나 대량 수집 수단은 아니다. 버튼은 "일부 동영상과 라이브 스트림"에만 표시되고 그 기준은 공개되지 않았다. Shorts에서 쓰는 기능은 2026년 10월 12일 공식 블로그가 "곧" 제공한다고만 밝혔는데 ([YouTube Blog 2026-10-12](https://blog.youtube/news-and-events/ask-youtube-web-mobile-tv/)), AI BL 드라마는 회당 1~3분짜리 세로 영상이 주류다 ([carat.im](https://carat.im/ai-web/curated/ai-bl-drama-guide)). 하루 질문 횟수 제한은 문서에 없고(확인하지 못함), 대화는 45일 뒤 자동 삭제되므로 답변은 받는 즉시 복사해 둔다. 답변 근거도 "YouTube와 웹의 정보"라고만 적혀 있어 화면까지 읽는지는 알 수 없다. YouTube Data API에 이 기능의 엔드포인트가 없고 서비스 약관이 자동화 수단 접근을 금지하므로, 스크립트로 버튼을 반복해 누르는 공식 방법은 없다고 조사 노트는 판단한다. 한국 계정에서 실제로 버튼이 보인다는 사용자 보고는 찾지 못했다. 근거는 고객센터 목록뿐이니 경쟁 영상 몇 편에서 버튼이 뜨는지부터 직접 확인해야 한다.

### Gemini API가 같은 질문을 프로그램으로 반복한다

같은 질문을 대량으로 던지는 공식 경로는 Gemini API다. 유튜브 주소를 그대로 영상 입력으로 받는 기능이 미리보기로 제공되고, 문서는 이 기능이 "at no charge"라고 적는다. 무료 등급은 **하루 유튜브 영상 8시간**까지, 공개 영상만(비공개·일부 공개 불가), Gemini 2.5 이후 모델은 요청 한 건에 영상 10개까지다. 기본 처리는 초당 1프레임의 화면과 음성을 함께 읽으며 초당 약 100토큰, 고해상도는 약 300토큰을 쓴다 ([Gemini API 영상 이해 문서](https://aistudio.google.com/docs/video-understanding)). 4분 영상이면 하루 120편, 2분 영상이면 240편, 30초 영상이면 960편이 길이 기준 상한이고(계산값), 실제 건수는 이 값과 모델별 하루 요청 수 가운데 작은 쪽이다. 하루 요청 수는 공식 문서에 수치가 없어 AI Studio의 프로젝트별 한도 화면에서 확인해야 한다(확인하지 못함) ([Gemini API 한도 문서](https://aistudio.google.com/docs/rate-limits)).

절차는 Data API로 만든 영상 주소 목록을 돌면서 주소마다 같은 프롬프트("줄거리, 등장인물, 세계관, 기승전결, 반전 지점을 한국어로 정리")를 보내고 응답을 저장하는 스크립트를 Claude Code에 요청하는 것이다. 음악과 화면 자막만 있는 영상에는 화면 글자를 더 잘 읽는 고해상도 설정이 유리하고, 5분 미만 클립과 전체 요약형 질문에는 문서가 기본(정적) 처리를 권한다. 외국어 영상도 프롬프트에서 한국어 답변을 지시하면 된다고 조사 노트는 보지만 지원 언어 목록은 문서에 없다(추정). 요금표에는 무료 등급이 있는 모델로 `gemini-4-hydrogen`, `gemini-3.8-flash`, `gemini-3.5-flash-lite` 등이 올라 있는데 ([Gemini API 요금 문서](https://aistudio.google.com/docs/pricing)), 조사 노트는 모델 ID를 호출 전에 AI Studio의 모델 목록에서 다시 확인하라고 적었다. 그 밖에 `youtube.com/shorts/` 형식 주소의 지원 여부, 연령 제한 영상 처리, 영상 10개를 한 요청에 넣었을 때의 답변 품질, Gemini API의 한국 제공 여부(지역 목록 문서)는 확인하지 못했다. 무료 등급에서 보낸 데이터가 Google 제품 개선에 쓰인다는 점도 알아 둔다.

NotebookLM(고객센터 표기는 Gemini Notebook)은 요금제 없는 계정으로 노트북 100개, 노트북당 소스 50개까지 넣을 수 있어 이론상 유튜브 영상 5,000편이 들어간다(계산값) ([Gemini Notebook 업그레이드 안내](https://support.google.com/notebooklm/answer/16213268?hl=en)). 하지만 자막이 있는 공개 영상의 텍스트 스크립트만 가져오고 말소리 없는 영상은 지원하지 않는다 ([Gemini Notebook 소스 추가 안내](https://support.google.com/gemininotebook/answer/16215270?hl=en)). 대사 음성이 있는 채널의 영상 여러 편을 한 노트북에 넣고 "이 채널이 반복해서 쓰는 설정은?"처럼 묻는 용도에 맞고, 웹 화면에서 손으로 넣는 방식이다.

### Data API 10,000유닛은 채널 수십 곳을 받고도 남는다

영상 겉의 정보는 YouTube Data API v3가 맡는다. 프로젝트당 하루 10,000유닛이 무료이고 channels.list, playlistItems.list, videos.list, commentThreads.list가 모두 호출당 1유닛이다. search.list는 별도 버킷으로 하루 100회다 ([YouTube Data API 할당량 비용](https://developers.google.com/youtube/v3/determine_quota_cost)). 순서는 네 단계다. channels.list에 채널 핸들(`forHandle`)을 넣어 업로드 재생목록 ID를 얻고, playlistItems.list로 그 재생목록의 영상 ID를 50개씩 받고, videos.list에 ID를 50개씩 넣어 제목·설명·태그·조회수·좋아요 수·길이를 받고, commentThreads.list로 영상별 댓글을 100개씩 받는다 ([channels.list](https://developers.google.com/youtube/v3/docs/channels/list), [playlistItems.list](https://developers.google.com/youtube/v3/docs/playlistItems/list), [videos.list](https://developers.google.com/youtube/v3/docs/videos/list), [commentThreads.list](https://developers.google.com/youtube/v3/docs/commentThreads/list)). 공개 재생목록 조회는 OAuth 없이 API 키만으로 된다. 영상 300편짜리 채널은 메타데이터 13유닛, 영상마다 댓글 200개씩 더 받으면 약 613유닛이어서 하루에 16개 채널을 댓글까지 받을 수 있다(계산값). 경쟁 채널 수십 곳 규모에서는 할당량이 남는다. 댓글은 `order=relevance`로 인기 댓글 상위 100~200개를 받으면 시청자가 반응한 장면을 가려낼 수 있고(추정), `allThreadsRelatedToChannelId`로 채널 전체 댓글을 한 번에 훑을 수도 있다.

제약은 세 가지다. 승인 없이 받은 통계 데이터는 30일 넘게 저장할 수 없어, 조회수와 좋아요 수는 주기적으로 다시 받는 자료로 다뤄야 한다 ([YouTube API Services Developer Policies](https://developers.google.com/youtube/terms/developer-policies)). 서비스 약관이 개인 식별 정보 수집을 금지하므로 댓글 작성자 이름과 채널 ID는 저장하지 않는다. 남의 영상 자막은 이 API로 받을 수 없다. captions.download는 자막 편집 권한이 있어야 한다 ([captions.download](https://developers.google.com/youtube/v3/docs/captions/download)). 영상의 줄거리 자체도 이 API에는 없고, 설명란에 회차 요약을 적는 채널이라면 설명 텍스트가 줄거리 자료가 된다.

### 자막 도구와 영상 내려받기는 약관 밖에 있다

자막 추출 도구는 동작하지만 약관 밖이다. yt-dlp(2026.12.12)와 youtube-transcript-api(1.2.6)는 2026년 12월에도 갱신되고 있고 자동 생성 자막까지 받는다 ([yt-dlp 최신 릴리스](https://github.com/yt-dlp/yt-dlp/releases/latest), [youtube-transcript-api PyPI](https://pypi.org/project/youtube-transcript-api/)). 다만 유튜브가 클라우드 사업자 IP 대부분을 차단하고 일부 요청에 PO 토큰과 자바스크립트 런타임을 요구해, 가정용 회선에서 간격을 두고 돌릴 때만 안정적이다 ([youtube-transcript-api README](https://github.com/jdepoix/youtube-transcript-api), [yt-dlp PO Token Guide](https://github.com/yt-dlp/yt-dlp/wiki/PO-Token-Guide)). 유튜브 서비스 약관은 사전 서면 승인 없는 자동화 수단(로봇, 스크래퍼) 접근과 콘텐츠 다운로드를 금지한다 ([YouTube 서비스 약관](https://www.youtube.com/static?template=terms)). 조사 노트의 판단으로는 Data API, Gemini API의 유튜브 주소 입력, 사람이 직접 쓰는 물어보기 버튼과 Gemini Notebook이 약관 안이고, 자막 도구는 위반 소지가 있으며, 영상 파일을 내려받아 화면 자막을 OCR하거나 음성을 받아 적는 방식은 위반 소지가 가장 크다. 내레이션 없는 영상의 화면 자막을 내려받기 없이 읽는 방법은 Gemini API뿐이므로 자막 도구를 쓸 이유도 크지 않다.

### 확인된 AI BL 채널은 한국에 몰려 있다

수집 대상 채널은 한국 채널부터 잡힌다. 확인된 곳은 조선 배경 시대극 「침향」의 Late Blue Night(2026년 5월 개설, 9월 15일 기준 구독자 약 6만 2천 명, 누적 조회 약 750만 회, 영상 32개), 현대물을 매주 연재하는 ODD:ONE STUDIO(구독자 약 1만 6천 명, 영상 66개), MOVENDstudios(구독자 3.12만 명)다 ([carat.im](https://carat.im/ai-web/curated/ai-bl-drama-guide), [Vling 채널 정보](https://vling.net/en/channel/UCiuKOzDfFKupxojUDA1o6pg/channel-info)). 조회수 순위 글에는 MORAK STUDIO, FANTAMANTIC, XEFTLAS, Nocturne, BLUEROOM 같은 한국 제작 채널의 작품이 최다 조회 290만~430만 회로 올라 있다 ([BLGL Flix](https://blglflix.com/news/best-ai-bl-gl-series/)). 집계 사이트 BLGL Hub는 2026년 11월 18일 기준 AI BL·GL 숏츠 352편(BL 270편)을 모았고 그중 83편이 유튜브에 있다고 한다(검색 요약) ([BLGL Hub](https://blglhub.com/ai-shorts/)). 이 수치들은 도구 업체와 집계 사이트의 것이고 유튜브 채널 페이지에서 직접 확인하지는 않았다.

채널을 넓히는 순서로 조사 노트가 제안하는 것은 다음과 같다(추정). 위 목록 페이지와 MyDramaList의 AI BL 목록에서 작품명을 얻어 채널을 역추적하고([BLGL Flix 전체 목록](https://blglflix.com/ai-bl-gl-series/), [MyDramaList 목록](https://mydramalist.com/list/4vGOb751)), search.list를 `order=viewCount`와 언어별 `relevanceLanguage`로 불러 결과의 채널 ID를 모으고, 확인된 채널을 Vling의 "유사 채널" 탭에 넣어 넓힌다. MyDramaList 목록은 403으로 읽지 못해 브라우저로 직접 열어야 한다. 일본어·중국어·태국어·스페인어권의 AI BL 유튜브 채널은 하나도 확인하지 못했고, 언어별 검색어("AI BL drama", "AI BLドラマ", "AI 耽美", "ซีรีส์วาย AI" 등)는 실제 사용량을 확인하지 않은 후보다.

## 장르 문법은 리디 키워드 163개와 20비트 구조에 이미 정리돼 있다

수만 건을 모아 패턴을 찾기 전에, 누군가 이미 정리해 둔 목록부터 받는 편이 빠르다. 이 자료들은 양이 적어 스크립트가 필요 없고 브라우저에서 "페이지 저장" 한 번이면 끝난다. 조사에서 자동 수집 도구로는 리디, TV Tropes, Fanlore, 나무위키가 모두 403으로 막혔지만 일반 브라우저에서는 정상으로 열렸다.

| 자료 | 내용 | 분량 | 수집 방법 | 라이선스·제약 |
|---|---|---|---|---|
| [리디 BL 키워드 검색](https://ridibooks.com/keyword-finder/bl?set_id=15) | 공·수 유형, 관계, 소재, 분위기 키워드 | 소설 탭 163개(이야기 관련 144개), 웹툰/만화 탭 141개 | 브라우저에서 페이지 저장 | 공개 라이선스 표기 없음 |
| [나무위키 공수(동인)](https://namu.wiki/w/%EA%B3%B5%EC%88%98%28%EB%8F%99%EC%9D%B8%29) 등 | 공·수 유형 정의, 세계관, 장르 역사 | 문서당 약 3,300~21,700자, 10~15개 문서 | 브라우저에서 한 장씩 저장 | CC BY-NC-SA 2.0 KR, 봇 차단 |
| [TV Tropes](https://tvtropes.org/pmwiki/pmwiki.php/Main/YaoiGenre) 세 문서 | 장르 개요, 공·수 유형, 작법 가이드 | 약 5,000자, 6,800자, 34,800자 | 브라우저 저장 또는 연구용 데이터셋(약 650MB) | CC BY-NC-SA 3.0 |
| [Fanlore Omegaverse](https://fanlore.org/wiki/Alpha/Beta/Omega) | 오메가버스의 기원과 설정 규칙 | 약 76,600자 | 브라우저 저장 | CC BY-NC |
| [Romancing the Beat 요약](https://plottr.com/romancing-the-beat-template/) | 로맨스 4단계 20비트 | 웹 글 한 편 | 페이지 저장 | 일반 저작권 |
| [숏드라마 대본 가이드](https://www.studiobinder.com/blog/micro-drama-script/) | 회당 60~120초 구조, 훅과 클리프행어 | 웹 글 | 페이지 저장 | 일반 저작권 |
| [AO3 2021년 통계 파일](https://archiveofourown.org/admin_posts/18804) | 태그별 사용 횟수 | zip 약 417MB | 파일 내려받기(현재 가능 여부 확인하지 못함) | 라이선스 표기 없음 |

### 리디 키워드와 나무위키가 한국 BL의 인물·관계 어휘를 준다

리디의 "BL 키워드 검색" 페이지는 한국 상업 BL의 분류 어휘 그 자체다. 로그인 없이 한 쪽에 전부 나오며, BL 소설 탭(`set_id=15`)은 장르 14개, 관계 20개, 인물(공) 32개, 인물(수) 37개, 소재 25개, 분위기/기타 35개로 **163개**이고, 판매·가격·평점 필터를 빼면 이야기와 관련된 것이 144개다. BL 웹툰/만화 탭(`set_id=17`)은 141개다 ([리디 BL 키워드 검색(소설)](https://ridibooks.com/keyword-finder/bl?set_id=15), [리디 BL 키워드 검색(만화)](https://ridibooks.com/keyword-finder/bl?set_id=17)). 집착공·후회공·다정수·도망수 같은 인물 유형, 재회물·계약·신분차이 같은 관계, 오메가버스·가이드버스·회귀물 같은 설정이 여기서 다 잡힌다. 키워드마다 숫자 ID가 주소에 드러나 키워드별 인기작 목록도 같은 화면에서 볼 수 있다. 이름만 있고 정의가 없으므로 뜻은 나무위키와 씨네21의 "BL 은어 사전" 기사로 채운다 ([씨네21](https://cine21.com/news/view/?mag_id=99755)). 리디 BL 웹툰의 키워드를 통계로 분석한 논문은 최빈 키워드로 현대극, 짝사랑, 달달BL, 다정공, 미인수를 꼽았다 ([KCI](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003069542)).

나무위키에서 공·수 유형을 가장 많이 정리한 문서는 "공수(동인)"(약 21,600자, 유형 절만 약 13,700자)이고, "보이즈 러브"(약 21,700자), "BL 소설"(약 16,600자), "오메가버스"(약 12,900자)와 "회빙환", "센티넬버스", "집착광공" 문서가 이어진다 ([나무위키 공수(동인)](https://namu.wiki/w/%EA%B3%B5%EC%88%98%28%EB%8F%99%EC%9D%B8%29), [나무위키 보이즈 러브](https://namu.wiki/w/BL), [나무위키 오메가버스](https://namu.wiki/w/%EC%98%A4%EB%A9%94%EA%B0%80%EB%B2%84%EC%8A%A4)). "BL/클리셰"와 "후회공" 문서는 없다. 필요한 문서가 10~15개, 합쳐 10만 자 안팎이어서(추정) 브라우저에서 한 장씩 저장하면 된다. 나무위키는 봇을 강하게 막아 자동화 브라우저가 분당 약 30쪽을 넘으면 IP가 일시 차단된다는 정리가 있고, 공식 덤프는 2021년에 끊겼다 ([Archive Team: Namuwiki](https://wiki.archiveteam.org/index.php/Namuwiki)). 라이선스는 CC BY-NC-SA 2.0 KR이어서, 수익이 나는 영상에 문장을 그대로 싣지 말고 참고 자료로만 읽는 편이 안전하다(추정) ([나무위키 분류:BL 하단 표기](https://namu.wiki/w/%EB%B6%84%EB%A5%98:BL)).

### 영어권은 트로프 사전과 오메가버스 문서가 탄탄하다

영어권에서는 TV Tropes의 세 문서가 출발점이다. 장르 개요와 관련 트로프 40여 개를 모은 "Yaoi Genre", 공·수 유형을 나열한 "Boys' Love Notes"(약 6,800자), 작법 가이드 "So You Want To: Write a Good Yaoi"(약 34,800자)이고 라이선스는 CC BY-NC-SA 3.0이다 ([TV Tropes: Yaoi Genre](https://tvtropes.org/pmwiki/pmwiki.php/Main/YaoiGenre), [TV Tropes: Boys' Love Notes](https://tvtropes.org/pmwiki/pmwiki.php/MediaNotes/BoysLoveNotes), [TV Tropes: Write a Good Yaoi](https://tvtropes.org/pmwiki/pmwiki.php/SoYouWantTo/WriteAGoodYaoi)). 트로프 전체를 파일로 받고 싶으면 트로프 약 3만 개와 사례 190만 건을 정리한 연구용 데이터셋(약 650MB)이 있다 ([GitHub: dhruvilgala/tvtropes](https://github.com/dhruvilgala/tvtropes)). 이 안에 BL 트로프가 얼마나 들었는지는 확인하지 못했다. TV Tropes는 줄거리가 아니라 "이야기 장치의 이름과 사례"를 주므로 반전과 관계 구도에 이름을 붙여 익히는 데 맞는다(추정).

오메가버스의 설정 규칙과 기원은 Fanlore의 "Omegaverse" 문서(약 76,600자)가 가장 자세하고, 글은 출처를 밝히고 비상업으로 쓰는 조건의 CC 라이선스다 ([Fanlore: Omegaverse](https://fanlore.org/wiki/Alpha/Beta/Omega), [Fanlore:Copyright](https://fanlore.org/wiki/Fanlore:Copyright)). 한국식 변형은 나무위키 "오메가버스"로 보충한다. AO3가 2021년 3월에 한 번 공개한 통계 파일의 태그 표는 어떤 관계·트로프 태그가 얼마나 쓰였는지를 보여 주는 공식 자료다 ([AO3 admin post 18804](https://archiveofourown.org/admin_posts/18804)). 덤프와 API가 공식 제공되고 라이선스가 가장 자유로운 곳은 위키백과(CC BY-SA 4.0)이며, 대량 수집에는 크롤러 대신 덤프를 쓰라고 안내한다 ([Wikipedia: Database download](https://en.wikipedia.org/wiki/Wikipedia:Database_download)).

### 줄거리 뼈대는 로맨스 20비트, 영상 길이는 숏드라마 네 박자가 맡는다

줄거리 뼈대는 로맨스 전용 구조가 따로 있다. Gwen Hayes의 "Romancing the Beat"는 만남(Setup), 끌림(Falling in Love), 위기(Retreating from Love), 반전과 결말(Fighting for Love)의 4단계에 비트 5개씩 **20비트**로 로맨스를 나눈다. 인상적인 첫 만남(Meet Cute), 다 가질 수 있다고 믿는 거짓 정점(Midpoint of Love), 이별(Break Up), 큰 희생을 치르는 행동(Grand Gesture)이 전환점이다. 책은 유료 영어 원서이고 한국어판은 검색에서 나오지 않았지만, 20비트 요약은 무료로 공개돼 있다 ([Plottr 템플릿 해설](https://plottr.com/romancing-the-beat-template/)). 범용 구조인 Save the Cat 15비트도 무료 요약이 있다 ([Reedsy 가이드](https://reedsy.com/blog/guide/story-structure/save-the-cat-beat-sheet)). 기승전결을 로맨스에 직접 대응시킨 체계적인 한국어 자료는 찾지 못했고, 정식 출판된 한국어 BL 전용 작법서도 찾지 못했다. 서점에서 살 수 있는 것은 『로맨스로 스타 작가』, 『프로의 장르 글쓰기 특강』 같은 로맨스·장르 작법서와, 하위 장르로 BL/GL을 다루는 『웹소설 작가의 일』이다 ([교보문고: 로맨스로 스타 작가](https://ebook-product.kyobobook.co.kr/dig/epd/sam/E000002920544), [교보문고: 프로의 장르 글쓰기 특강](https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000002984587), [교보문고: 웹소설 작가의 일](https://ebook-product.kyobobook.co.kr/dig/epd/ebook/E000002987586)).

영상 길이에 맞는 구조 자료도 있다. 세로형 숏드라마 대본은 회당 60~120초이고, 한 화를 "훅 0~15초, 마찰 15~60초, 급전 60~90초, 버튼(클리프행어) 마지막 5~10초"의 네 박자로 정리한 글이 있다 ([StudioBinder](https://www.studiobinder.com/blog/micro-drama-script/), [Carat](https://carat.im/curated/ai-short-drama-production-guide)). 예고편은 인물 소개, 갈등 도입, 판돈을 올리며 결말을 암시하는 압축 3막으로 짜되 줄거리 전체를 보여 주지 않고 질문을 남기며, 티저는 훅 하나면 된다 ([StudioBinder: How to Make a Movie Trailer](https://studiobinder.com/blog/how-to-make-a-movie-trailer)). 조사 노트는 4분 영상이 숏드라마 2~3화 분량에 해당하고, 30초 트레일러는 "첫 3초 훅, 관계와 갈등을 암시하는 컷 몇 개, 질문을 남기는 마지막 한 컷"이 공통분모라고 본다. 이는 추정이고, 30초 트레일러의 초 단위 구성을 다룬 권위 있는 자료는 찾지 못했다. 숏드라마 수치도 대부분 도구 업체의 글이 서로 인용한 관행이다.

AI BL 영상의 형식 분석도 같은 한계가 있다. 도구 업체 Carat의 정리에 따르면 주류는 1~3분 세로형 연속 회차 드라마이고, 조회수 상위는 본편이 아니라 한 장면을 자른 하이라이트와 티저이며, 소재는 궁궐·재벌가·오메가버스, 트로프는 신분 차이·짝사랑·재회다 ([Carat](https://carat.im/en/curated/ai-bl-drama-guide)). 국내 언론의 분석 기사는 찾지 못했다. 실사 BL 드라마의 줄거리와 인물 관계는 MyDramaList가 가장 크지만 공식 공개 API가 없다. 수십 편 규모라면 이용자가 만든 BL 목록 페이지 2~3개를 브라우저로 저장하는 편이 비공식 API를 쓰는 것보다 안전하다(추정) ([GitHub tbdsux/kuryana](https://github.com/tbdsux/kuryana)).

## 스크립트는 로그인 밖에서, 천천히, 글자만 받는다

이 절의 법률 내용은 일반적인 정보이며 법률 자문이 아니다. 조사 노트는 조문 다수를 국가법령정보센터 원문이 아니라 2020년 시행본 사본, 판결문, 법무법인 해설로 확인했으므로, 조문 번호와 법정형은 실제로 기대기 전에 law.go.kr에서 다시 확인해야 한다.

### 무료 로컬 도구가 중심이고 호스팅형 서비스는 보조다

| 도구 | 용도 | 무료 한도 | 난이도 | 맞는 상황 |
|---|---|---|---|---|
| requests + BeautifulSoup | 공식 API·JSON 호출, 정적 HTML | 한도 없음 | 낮음 | 이 보고서의 공식 API 경로 전부 |
| Playwright | 실제 브라우저 조작 | 한도 없음 | 중간 | 무한 스크롤, 눌러야 내용이 뜨는 화면 |
| [Crawl4AI](https://github.com/unclecode/crawl4ai) | 페이지를 마크다운으로 변환, 이어 받기 | 한도 없음(내 컴퓨터) | 낮음~중간 | 읽기용 글을 마크다운으로 모을 때 |
| Scrapy | 수만 쪽 규모 크롤링 | 한도 없음 | 중간~높음 | 속도 조절·재시도가 필요한 장시간 수집 |
| [Firecrawl](https://docs.firecrawl.dev/billing.md) | 마크다운 변환 API | 월 1,000크레딧(1쪽 1크레딧) | 낮음 | 구조가 제각각인 페이지 몇백 쪽 |
| [Jina Reader](https://jina.ai/en-US/api-dashboard/rate-limit/) | 주소 앞에 `r.jina.ai/`를 붙여 호출 | 키 없이 분당 20회 | 매우 낮음 | 낱개 페이지 빠른 변환 |
| [Apify](https://apify.com/pricing.md) | 기성 수집기 실행 | 월 5달러 크레딧 | 낮음 | 기성 수집기가 있는 대상의 소량 수집 |
| [Octoparse](https://www.octoparse.com/docs/en/billing.md) | 화면에서 눌러 규칙 지정 | 월 2,000행 | 낮음 | 목록 표 형태 |
| [Browse AI](https://www.browse.ai/pricing) | 로봇 녹화 | 월 50크레딧 | 낮음 | 한두 사이트 정기 확인 |
| [Instant Data Scraper](https://chromewebstore.google.com/detail/instant-data-scraper/ofaokhiedipichpaobibbnahnkdoiiah) | 현재 탭의 목록을 CSV로 | 무료 | 매우 낮음 | 지금 보이는 목록 저장 |
| [Claude in Chrome](https://support.claude.com/en/articles/12012173) | AI가 브라우저를 조작 | 유료 요금제 기능(상한 확인하지 못함) | 매우 낮음 | 사이트 구조 파악, 수십 쪽 이하 |

비용이 들지 않고 한도가 없는 것은 내 컴퓨터에서 도는 파이썬 도구다. requests와 BeautifulSoup은 서버가 준 HTML과 JSON만 다루고, Playwright는 실제 브라우저를 띄워 자바스크립트로 그려지는 화면을 처리한다 ([위키독스: BeautifulSoup와 Playwright 비교](https://wikidocs.net/326207)). 이 보고서의 대량 경로(なろう, MangaDex, AniList, Chub, YouTube Data API, Gemini API)는 전부 JSON을 주는 API여서 requests 수준의 스크립트로 충분하다. 호스팅형 서비스의 무료 한도(월 50~2,000건)는 시험과 소량 보충용이다. AI 에이전트가 쪽마다 직접 누르는 방식은 한 쪽에 수십 초가 걸리고 사용량을 쓰므로 구조 파악과 수십 쪽 이하에만 맞는다(추정). 조사 노트가 권하는 조합은 "사이트 구조와 요청 형식을 먼저 파악하고, Claude Code로 스크립트를 만들고, 스크립트가 천천히 반복 수집하는" 순서다.

속도에 법으로 정한 수치는 없다. 관행은 robots.txt 준수, 도메인당 동시 요청 1개, 요청 사이 수 초 간격, 오류 응답 시 감속이고, Scrapy AutoThrottle의 기본값(시작 지연 5초, 최대 60초, 목표 동시 요청 1.0)이 구체적인 출발점이다 ([Scrapy 공식 문서: AutoThrottle](https://docs.scrapy.org/en/latest/topics/autothrottle.html)). 조사 노트의 제안은 요청 간격 2~5초에 약간의 무작위 간격을 두고, 429·503 응답에는 Retry-After 값을 따르거나 대기 시간을 두 배씩 늘리고, 같은 오류가 반복되면 그날 수집을 멈추고, User-Agent에 도구 이름을 밝히고, 이미 받은 페이지는 다시 받지 않는 것이다. 2~5초 간격이면 하루 약 1만 7천~4만 3천 쪽을 받을 수 있어(계산값) 개인의 참고 자료 수집에는 속도를 더 높일 이유가 없다. 차단된 뒤 IP나 계정을 바꿔 계속하는 일은 하지 않는다.

저장은 세 층으로 나누는 설계가 여러 자료에서 반복된다. 응답 원문을 그대로 두는 폴더(파일 이름은 내용의 SHA-256 해시), 주소·수집 일시·상태·해시를 기록하는 SQLite 색인, 작품·캐릭터 단위 기록을 쌓는 JSONL 파일이다 ([ScrapingBee: data lineage & provenance](https://www.scrapingbee.com/blog/web-scraping-data-lineage-provenance/)). 권위 있는 표준 지침은 찾지 못했고 개별 도구와 블로그의 설계 예다. 기록마다 출처 주소, 수집 일시, 연령 등급을 남겨 두면 나중에 삭제 요청이 왔을 때 해당 자료를 찾아 지울 수 있고, YouTube API의 30일 규칙과 성인 자료 분리 보관을 기계적으로 지킬 수 있다(추정). 원문을 남겨 두면 추출 규칙을 고칠 때 사이트에 다시 요청하지 않아도 된다.

### 개인의 비공개 수집을 직접 다룬 판례는 없다

한국에서 개인의 수집에 직접 걸리는 조문은 저작권법의 복제권과 데이터베이스제작자 권리(제93조), 정보통신망법 제48조(침입), 형법 제314조 제2항(컴퓨터등장애업무방해)이다. 저작권법 제30조는 공표된 저작물을 영리 목적 없이 개인적으로 이용하는 복제를 허용하고, 제35조의5는 공정이용을 네 요소로 판단한다 ([위키문헌: 저작권법(2020. 8. 5. 시행본)](https://ko.wikisource.org/wiki/저작권법_%28대한민국%29)). 가장 불확실한 지점은 사용자의 목적이다. 대법원은 기업 내부의 업무상 복제를 사적이용에서 뺐고(2011도5835), 수익이 날 수 있는 유튜브 영상의 기획 참고가 "개인적 이용"인지는 판례로 확인된 바 없다. 이 경우 공정이용 판단으로 넘어갈 가능성이 있다(추정) ([네플라 위키: 사적이용을 위한 복제](https://www.nepla.ai/wiki/지식재산/저작권/저작물의-공정이용/사적이용을-위한-복제-rv5n714qnzm4)).

주요 판례 네 건(잡코리아 대 사람인, 야놀자 대 여기어때, 네이버 대 다윈중개, 리그베다위키 대 엔하위키 미러)은 모두 경쟁 사업자가 수집물을 자기 서비스에 게시하거나 이용한 사안이다. 민사에서는 데이터베이스제작자 권리 침해나 성과 도용이 인정돼 8천만 원에서 10억 원의 배상이 나왔고, 형사에서는 야놀자 사건이 무죄로 확정됐다. 대법원은 보호조치가 없는 API 서버를 비회원이 호출한 것만으로는 정보통신망 침입이 아니고, 업무방해는 정보처리 장애가 실제로 발생해야 성립한다고 보았다 ([법무법인 세종: 대법원 2021도1533 해설](https://www.shinkim.com/kor/media/newsletter/1843), [법률신문: 잡코리아 사건](https://www.lawtimes.co.kr/news/articleView.html?idxno=121766), [한국경제: 네이버 대 다윈중개](https://www.hankyung.com/article/202601040488i), [법률신문: 리그베다위키 사건](https://www.lawtimes.co.kr/news/articleView.html?idxno=107253), [비즈한국: 크롤링 판례 기고](https://bizhankook.com/articles/27377.html)). 세종의 해설은 이 판결을 크롤링 전반에 대한 허용으로 볼 수 없다고 적는다. 개인이 비공개로 참고하려는 수집을 직접 판단한 판례는 찾지 못했다(확인하지 못함). 판결들이 문제 삼은 사정, 곧 경쟁 관계, 수집물의 공개 게시, 통째 복제, 중단 요구 뒤의 계속 수집이 없는 범위에서는 책임이 인정될 가능성이 낮다고 추론할 수 있을 뿐이다(추정). 거꾸로 위험이 커지는 지점은 수집물을 남에게 공유·재배포할 때, 묶어서 데이터셋이나 서비스로 만들 때, 차단이나 중단 요구 뒤에도 계속할 때다(추정).

AI 분석 목적의 면책(TDM) 조항이 2026년 12월 현재 한국 저작권법에 신설됐다는 근거는 찾지 못했다. 관련 개정안이 국회 문체위 법안소위에 계류 중이라는 2026년 8월 보도까지 확인됐고 그 뒤 진행은 확인하지 못했다 ([디지털데일리 2026-08-04](https://www.ddaily.co.kr/page/view/2026080410535093205)). 그 사이의 기준은 2026년 2월 26일 문체부와 한국저작권위원회가 낸 공정이용 안내서다. 법적 구속력이 없는 참고 자료이고, 상업 목적이나 크롤링이라는 이유만으로 공정이용에서 배제하지 않되 소설처럼 창작성이 높은 저작물, 로그인·유료 구역의 무단 수집, robots.txt 우회를 불리한 요소로 본다 ([법률신문: 공정이용 안내서 해설](https://www.lawtimes.co.kr/news/articleView.html?idxno=217415), [뉴시스 2026-02-26](https://www.newsis.com/view/NISX20260226_0003527302)). 미국 Bartz v. Anthropic 판결이 구매한 책의 이용과 해적판 보관을 다르게 판단한 것처럼 "어떻게 얻었는가"가 따로 평가되므로, 불법 텍본과 불법 번역 사이트는 수집 대상에서 뺀다 ([Skadden: Fair Use and AI Training](https://www.skadden.com/insights/publications/2025/07/fair-use-and-ai-training)).

약관 위반의 일차적 결과는 계정 정지와 IP 차단이다. 법적으로 약관은 동의한 회원에게 적용되고, 야놀자 사건에서 대법원은 약관의 제한이 비회원에게 적용되기 어렵다고 보았다. 반면 로그인한 상태, 특히 유료·성인 인증 구역을 기계적으로 수집하면 약관이 직접 적용되고 접근권한 초과, 부정경쟁방지법상 데이터 부정사용, 공정이용의 불리 요소로 이어질 수 있다 ([법무법인 세종: 대법원 2021도1533 해설](https://www.shinkim.com/kor/media/newsletter/1843), [디지털데일리: (카)목 부정경쟁행위의 이해](https://www.ddaily.co.kr/page/view/2023112400133973443)). 이 보고서가 스크립트 대상으로 꼽은 경로가 전부 로그인이 필요 없는 공식 API와 공개 파일인 까닭이다. 로그인·성인 인증 뒤의 자료는 손으로 읽고 메모하는 데 그치고, 본계정으로 자동 수집을 하지 않는다. 정지되면 구매한 작품과 서재를 잃을 수 있다(추정).

### 유형과 관습은 가져오고, 문장과 고유 설정은 가져오지 않는다

수집한 자료를 쓰는 기준은 아이디어와 표현의 구분이다. 대법원은 "추상적인 인물의 유형 혹은 어떤 주제를 다루는 데 있어 전형적으로 수반되는 사건이나 배경"을 아이디어로 보아 저작권 보호 대상에서 뺀다(2014다14375, 드라마 '선덕여왕' 사건) ([네플라: 대법원 2014다14375](https://www.nepla.ai/case/대법원/2014다14375)). 조사 노트의 정리로는 집착하는 쪽과 무심한 쪽 같은 관계 구도, 오메가버스·회귀·계약 관계처럼 널리 쓰이는 설정, 오해·재회·고백 같은 전형적 장면은 배워 써도 되고, 특정 작품의 고유 명칭과 설정의 세부 조합, 사건 배열 순서, 대사, 캐릭터 디자인은 가져오면 위험하다. 수집 기록은 결과물이 특정 작품과 비슷할 때 "그 작품을 보았다"는 증거가 되므로, 여러 작품에 공통된 패턴만 설정 메모로 추려 쓰고 한 작품을 옆에 두고 따라 쓰지 않는다(추정). 팬픽과 캐릭터 카드에는 원작이 따로 있는 캐릭터가 많으니 원작이 있는 캐릭터의 이름과 외형도 쓰지 않는다.

### 이미지 저장을 끄고 성인 자료는 따로 둔다

BL 자료에는 성인 수위가 많다. 성인 대상 음란물은 정보통신망법상 배포·판매·임대·공공연한 전시가 처벌 대상이고 조문에 소지는 열거돼 있지 않다 ([찾기쉬운 생활법령정보](https://www.easylaw.go.kr/CSA/template/hwp/csm/901/2-1-1-9/parsed/content.view.html)). 단순 소지가 처벌되지 않는다고 명시한 출처는 찾지 못했고 조문에 열거된 행위에서 추론한 것이다. 따라서 수집물을 공유 폴더, 공개 저장소, 게시판에 올리지 않는 것이 기준이다. 미성년으로 인식되는 인물이 성적으로 묘사된 그림·만화·애니메이션·영상은 가상의 캐릭터라도 아청법상 성착취물이 될 수 있다. 대법원은 외모, 복장, 상황 설정, 줄거리를 종합해 판단하고(2015도863), 2026년 6월 헌법재판소가 가상 캐릭터 성착취물의 배포·소지 처벌 조항을 합헌으로 결정했다고 보도됐다 ([대법원 2015도863 판결문](https://www.scourt.go.kr/sjudge/1559528891630_112811.pdf), [경향신문 2026-06-29](https://www.khan.co.kr/article/202606291341001)). 글로만 된 소설은 대상이 아니라는 해석이 유력하지만 확립된 판례는 확인하지 못했다.

실무 기준은 조사 노트의 제안대로 세 가지다. 카드 묶음과 플랫폼 페이지에는 표지와 프로필 이미지가 붙어 있으므로 스크립트에서 이미지·영상 저장을 끄고 글자와 메타데이터만 받는다. `jaicards`라면 이미지 없는 JSON 묶음을 받는다. 학생·교복·미성년 같은 태그와 연령 등급으로 걸러 내는 규칙을 둔다. ムーンライト API 자료와 성인 등급 카드는 별도 폴더에 두고 18세 미만이 볼 수 없게 한다.

## 결론

조사가 보여 준 것은 "많이 모을 수 있는 곳"과 "바로 쓸모가 큰 곳"이 다르다는 점이다. 규모는 일본·영어권의 공식 경로에 있고(줄거리 8만 건, 태그 1,300만 건, 카드 19만 건), 한국어 장르 감각은 손으로 읽는 한 줌의 페이지(리디 키워드 163개, 나무위키 문서 10여 개, 제타 상위 플롯 수백 건)에 있다. 그리고 어느 쪽에도 없는 것이 하나 있다. 줄거리 요약문과 캐릭터 카드는 대개 도입 설정과 갈등의 씨앗까지만 적으므로(추정), 기승전결과 반전 지점은 수집량을 늘려도 나오지 않는다. 이 빈자리를 메우는 재료가 구조 틀(로맨스 20비트, 숏드라마 네 박자)과 경쟁 영상이다. 1~3분 안에 이야기 한 토막을 끝까지 보여 주는 경쟁 영상은 전개 전체가 드러나는 자료이고, Gemini API가 그것을 약관 안에서 글로 바꿔 준다. 사용자가 처음 떠올린 "영상에 제미나이로 묻기"는 방향이 옳았고, 바꿀 것은 버튼이 아니라 API라는 창구다.

이 경로들은 고정돼 있지 않다. Gemini의 유튜브 주소 입력은 미리보기 기능이고, なろう API는 제한 도입 가능성을 문서에 적어 두었으며, 팬픽 데이터셋은 2025년처럼 하루아침에 내려갈 수 있고, 한국의 AI·저작권 입법은 계류 중이다. 그래서 내려받을 수 있는 파일과 공식 API부터 먼저 받고 출처 주소와 수집 날짜를 함께 남기는 순서가 맞다. 스크립트를 만들기 전에 사용자만 확인할 수 있는 것도 셋 있다. 경쟁 영상 두세 편에서 "시청하면서 YouTube에 물어보기" 버튼이 실제로 뜨는지, AI Studio의 한도 화면에서 무료 모델의 하루 요청 수가 얼마인지, Shorts 영상 주소가 Gemini API에 그대로 들어가는지다. 이 세 가지 답이 유튜브 쪽 수집량의 실제 상한을 정한다.
