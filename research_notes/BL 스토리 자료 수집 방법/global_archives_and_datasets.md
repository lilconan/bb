# 해외 공개 아카이브와 공개 데이터셋에서 BL 스토리 자료를 수집하는 방법 (기준: 2026년 12월)

조사일은 2026-12-13이다. "직접 호출"이라고 적은 수치는 조사일에 공개 API나 공개 페이지를 한 번씩 불러 확인한 값이다. 로그인·성인 인증·CAPTCHA를 우회하는 방법은 조사하지 않았고, 그런 장벽이 있다는 사실만 적었다.

## 1. AO3: M/M·한국어 작품 규모, 태그 체계, API 유무, 비공식 수집 도구, 운영진(OTW)의 스크래핑·AI 입장

### Takeaway
AO3의 M/M 카테고리는 7,792,904건으로 단일 자료원 중 가장 크지만, 공식 API가 없고 요청 속도 제한이 강해서(이번 조사에서도 AO3에 보낸 요청 6건 중 4건이 429·503으로 막혔다) 직접 수집은 느리다. 운영진은 2024년 11월 개정 약관에서 상업용 생성형 AI 목적 스크래핑을 금지했고, 2025년 4월에는 1,260만 건 전문 스크랩 데이터셋을 DMCA로 내리게 했다. 한국어 작품 수는 확인하지 못했다.

### Cited Findings

규모
- M/M 태그의 작품 목록 머리글은 "1 - 20 of 7,792,904 Works in M/M"이다. 한 페이지에 20건씩 나온다(2026-12-13 조회). — [AO3 M/M works](https://archiveofourown.org/tags/M*s*M/works)
- M/M 작품의 등급 분포: Teen And Up 1,936,317 / Explicit 1,896,180 / General 1,565,018 / Mature 1,453,264 / Not Rated 942,125. — [AO3 M/M works](https://archiveofourown.org/tags/M*s*M/works)
- M/M 작품이 많은 팬덤 상위 10개: Harry Potter 254,252 / My Hero Academia 193,653 / BTS 179,100 / Supernatural 171,545 / Marvel Cinematic Universe 137,877 / Haikyuu!! 137,171 / Genshin Impact 125,286 / Original Work 117,096 / The Avengers 95,315 / Teen Wolf 94,546. — [AO3 M/M works](https://archiveofourown.org/tags/M*s*M/works)
- AO3 전체는 2026-09-18 기준 1,847만 건 이상, 팬덤 82,900개 이상, 이용자 1,131만 명이다(위키백과 기재). — [Wikipedia: Archive of Our Own](https://en.wikipedia.org/wiki/Archive_of_Our_Own)
- AO3는 약 150개 언어의 작품을 올릴 수 있고, 영어 외 언어 중에서는 중국어(보통화)가 처음으로 100만 건을 넘었다(검색 결과 요약으로 확인, 원문은 열어 보지 않음). — [AO3 admin post 32426](https://www.archiveofourown.org/admin_posts/32426)

태그 체계
- 작품에 붙는 태그는 7종이다: 팬덤, 등급(Rating), 경고(Archive Warnings), 카테고리(Category), 관계(Relationships), 캐릭터(Characters), 추가 태그(Additional Tags). 이 중 등급·경고·카테고리만 고정 목록이고 나머지는 자유 입력이다. — [Fanlore: AO3 Tagging System](https://fanlore.org/wiki/AO3_tag)
- 카테고리 값은 Gen, F/F, F/M, M/M, Multi, Other이고, 하나도 안 고르거나 여러 개를 고를 수 있다. — [Fanlore: AO3 Tagging System](https://fanlore.org/wiki/AO3_tag)
- 등급은 General Audiences, Teen And Up Audiences, Mature, Explicit, Not Rated 다섯 가지다(M/M 목록의 필터에 표시된 값). — [AO3 M/M works](https://archiveofourown.org/tags/M*s*M/works)
- 경고는 네 가지 특정 경고 중 해당하는 것을 붙이거나, "경고를 쓰지 않기로 함"을 고르는 방식이다. — [Fanlore: AO3 Tagging System](https://fanlore.org/wiki/AO3_tag)
- 추가 태그에는 트로프, 분위기, 배경, 형식 같은 설명어가 들어간다. — [Fanlore: AO3 Tagging System](https://fanlore.org/wiki/AO3_tag)
- 자원봉사자인 태그 랭글러가 같은 뜻의 태그를 묶어 검색을 돕고, 2021년 9월부터 작품 하나에 태그를 75개까지만 붙일 수 있다. — [Wikipedia: Archive of Our Own](https://en.wikipedia.org/wiki/Archive_of_Our_Own)

공식 경로
- 공식 API는 찾지 못했다. PyPI의 ao3-api는 스스로를 "unofficial" API라고 적는다. — [PyPI: ao3-api](https://pypi.org/project/ao3-api/)
- 공식 데이터 덤프는 2021년 3월 21일에 한 번 공개됐다(2021-02-26 스냅숏, zip 약 417MB). 작품 CSV에는 작성일, 언어, 단어 수, 로그인 전용 여부, 완결 여부, 태그 ID가 있고 제목과 작품 ID는 없다. 태그 CSV에는 태그 ID, 유형, 이름, 정식 태그 여부, 대략의 사용 횟수, 병합 대상 ID가 있다. 5회 미만 쓰인 태그는 이름이 빠져 있다. — [AO3 admin post 18804](https://archiveofourown.org/admin_posts/18804)
- 같은 공지에서 운영진은 스크래핑하는 사람에게 요청 사이에 지연을 두고, 주말을 피하고, user agent에 "bot"을 넣어 달라고 요청했다. — [AO3 admin post 18804](https://archiveofourown.org/admin_posts/18804)
- 작품별 다운로드 형식은 AZW3, EPUB, HTML, MOBI, PDF다(ao3-api가 지원하는 형식 목록 기준). — [PyPI: ao3-api](https://pypi.org/project/ao3-api/)
- AO3의 사이트 소프트웨어(otwarchive)는 GPL-2.0 공개 저장소다(별 2,488개, 2026-12-12 갱신). — [GitHub: otwcode/otwarchive](https://github.com/otwcode/otwarchive)

비공식 도구
- ao3_api(파이썬): 최신 2.3.1(2025-01-20), MIT. 작품 ID나 URL로 제목, 챕터 수, 챕터 제목·본문, kudos·북마크 같은 통계를 읽고, 검색(any_field, word_count 등)과 댓글 조회를 지원한다. 로그인 전용 작품은 게스트로 읽으면 인증 오류가 난다. 속도 제한에 걸릴 수 있어 `utils.limit_requests()`로 요청 수를 줄이라고 안내한다. — [PyPI: ao3-api](https://pypi.org/project/ao3-api/)
- ao3_api 저장소는 ArmindoFlores에서 wendytg/ao3_api로 옮겨졌다(별 299개, 마지막 푸시 2025-01-27). — [GitHub: wendytg/ao3_api](https://github.com/wendytg/ao3_api)
- AO3Scraper(파이썬): `ao3_work_ids.py`가 검색 결과 URL에서 작품 ID 목록을 뽑고, `ao3_get_fanfics.py`가 ID별로 메타데이터와 본문을 CSV로 저장한다(메타데이터만 받는 옵션, 첫 챕터만 받는 옵션 있음). 요청 전 5초 지연을 두고, 이 지연을 지우지 말라고 적혀 있다. 로그인 전용 작품은 수집하지 못한다. 별 217개, 마지막 푸시 2023-12-16. — [GitHub: radiolarian/AO3Scraper](https://github.com/radiolarian/AO3Scraper)
- ao3downloader: AO3 작품을 대량으로 내려받는 도구(별 501개, GPL-3.0, 마지막 푸시 2026-12-08). — [GitHub: nianeyna/ao3downloader](https://github.com/nianeyna/ao3downloader)
- FanFicFare: 팬픽 사이트의 작품을 전자책으로 만드는 도구(별 1,150개, 마지막 푸시 2026-11-10). 지원 사이트 111개 항목에 archiveofourown.org가 들어 있다. — [FanFicFare SupportedSites](https://github.com/JimmXinu/FanFicFare/wiki/SupportedSites)
- 유료 대행 스크레이퍼(Apify)도 있다. 지정한 작품의 kudos와 태그를 포함한 메타데이터를 받아 준다. — [Apify: Archive of Our Own Scraper](https://apify.com/crawlerbros/archive-of-our-own-scraper.md)

운영진(OTW)의 입장과 제한
- 2023년 5월 공지에서 OTW는 대규모 스크래핑을 막으려고 속도 제한 같은 기술적 조치를 두고 있다고 밝혔다. 작품을 로그인 이용자 전용으로 바꾸면 모든 스크레이퍼를 막지는 못해도 대규모 수집은 어느 정도 막는다고 안내했다. AI 생성 작품 자체는 약관 위반이 아니라고 했다(본문은 403으로 열지 못해 검색 결과 요약으로 확인). — [OTW: AI and Data Scraping on the Archive](https://www.transformativeworks.org/ai-and-data-scraping-on-the-archive/)
- AO3는 2022년에 Common Crawl의 수집을 막았고 강한 속도 제한을 두었다고 한 학술 논문이 적고 있다. — [FicSim (arXiv 2510.20926)](https://arxiv.org/html/2510.20926v1)
- 2023년 7월 10일 DDoS 공격 뒤 Cloudflare 보호가 추가됐다. — [Wikipedia: Archive of Our Own](https://en.wikipedia.org/wiki/Archive_of_Our_Own)
- 새 이용약관은 2024년 11월 19일 OTW 이사회 승인과 함께 시행됐다(검색 결과 요약으로 확인). — [AO3 admin post 30349](https://secure.archiveofourown.org/admin_posts/30349)
- 약관 FAQ는 상업용 생성형 AI의 재료를 얻으려는 스크래핑과, AO3 콘텐츠를 싣거나 유료로 파는 앱을 만드는 일을 금지한다. 서버에 과도한 부담을 주는 스크래핑 계정은 정지해 왔고 앞으로도 정지한다고 적혀 있다(2차 자료가 FAQ를 인용한 내용. 공식 FAQ는 429로 열지 못함). — [roborhythms: AO3 AI Policy](https://www.roborhythms.com/?p=36310); 공식 원문 위치는 [AO3 Terms of Service FAQ](https://archiveofourown.org/tos_faq)
- 2023년 10월에는 AI 학습을 걱정한 작가들이 계정·작품을 잠그는 움직임이 보도됐다(기사 제목과 주소로만 확인, 본문은 읽지 않음). — [TechCrunch 2023-10-11](https://techcrunch.com/2023/10/11/ao3-ai-fears-lock-account-kinktober-fanfiction)
- 이번 조사에서 AO3 페이지 6건을 요청했는데 M/M 목록과 2021년 데이터 덤프 공지 2건만 열렸다. AI 공지, 언어 목록, 약관 FAQ는 HTTP 429였고, 언어 필터 검색은 HTTP 503이었다(2026-12-13 관측). — [AO3 languages](https://archiveofourown.org/languages)

2025년 Hugging Face 스크랩 사건
- Hugging Face 이용자 nyuuzyou가 AO3 작품 ID 1~63,200,000 가운데 공개 접근이 가능한 약 1,260만 건을 전문과 함께 올렸다. 저장소 생성일은 2025-03-25, 마지막 수정은 2025-04-08이고, 지금은 비활성화(disabled) 상태다(Hugging Face API 직접 호출). — [Hugging Face: nyuuzyou/archiveofourown](https://huggingface.co/datasets/nyuuzyou/archiveofourown)
- Hugging Face는 2025년 4월 9일에 이 데이터셋을 비활성화했다. 팬 작가들과 OTW가 DMCA 삭제 요청을 냈다. 올린 사람은 이의 통지를 내고 같은 데이터를 러시아와 중국의 호스팅 사이트에 다시 올렸다. — [GIGAZINE 2025-06-27](https://gigazine.net/gsc_news/en/20250627-fanfiction-battle-against-ai)
- 4월 23일까지 관련 데이터셋이 모두 삭제되거나 임시 비활성화됐고, 사본이 중국의 ModelScope로 옮겨졌다(검색 결과 요약으로 확인, 본문은 403). — [Fanlore: 2025 Unauthorised AO3 Scraping](https://fanlore.org/wiki/2025_Unauthorised_AO3_Scraping_for_AI_Model_Training_via_Huggingface)

### Inferences
- M/M 7,792,904건은 전체 약 1,847만 건의 42% 안팎이다(두 수치의 기준일이 9월과 12월로 달라 대략의 비율이다).
- M/M 목록을 페이지 단위로 훑으면 389,646쪽이다. AO3Scraper의 기본 지연 5초를 지키면 쉬지 않고 돌려도 약 22.5일이 걸린다. 속도 제한(429)과 주말 회피 요청까지 생각하면 M/M 전체를 직접 긁는 방법은 현실성이 낮다.
- 공식 2021년 덤프에는 제목과 요약이 없어서 "태그 조합의 빈도"만 볼 수 있다. 줄거리 학습용으로는 부족하다.
- 약관이 금지 대상으로 적은 것은 "상업용 생성형 AI 재료 수집"과 "서버에 부담을 주는 수집"이다. 개인이 읽고 공부하려고 소량을 내려받는 일(작품별 다운로드 버튼)은 사이트가 제공하는 기능이다. 다만 유튜브 영상 제작이 상업 활동으로 해석될 여지가 있으니 대량 수집은 피하는 쪽이 안전하다(추정).

### Gaps
- AO3 한국어 작품 수와 한국어 M/M 작품 수를 확인하지 못했다. 언어 목록과 언어 필터 검색이 429·503으로 막혔다. 확인하려면 브라우저에서 작품 검색의 Language를 한국어로 고르거나, 6번 항목의 메타데이터 덤프에서 Language 필드를 세면 된다.
- OTW의 AI 공지와 약관 FAQ 원문을 직접 읽지 못했다. 위 내용은 검색 결과 요약과 2차 자료에 기대고 있다.
- AO3가 요청 속도 제한의 수치를 공식으로 밝힌 문서는 찾지 못했다.
- 검색 결과 목록의 최대 페이지 수 제한이 있는지 확인하지 못했다.
- 로그인 전용 작품의 비율을 확인하지 못했다(2021년 덤프의 restricted 열로 당시 비율은 계산할 수 있다).

## 2. Wattpad, FanFiction.net, Royal Road, Tapas, Webnovel, ScribbleHub, Novel Updates, MangaDex, MyAnimeList·AniList, Goodreads

### Takeaway
공식 API로 BL 메타데이터를 바로 받을 수 있는 곳은 MangaDex(BL 16,040건)와 AniList(BL 태그)뿐이다. Wattpad·FanFiction.net은 약관으로 스크래핑을 막거나 Cloudflare로 차단하고, Goodreads는 2020년 12월에 API를 닫았다. 나머지 소설 사이트는 공식 API가 없어 이미 공개된 데이터셋(4번 항목)을 쓰는 편이 빠르다.

### Cited Findings

MangaDex (공식 API, 무료, 인증 없이 읽기 가능)
- 태그는 77개이고 "Boys' Love"는 genre 그룹의 태그다(ID `5920b825-4181-4a17-beeb-9918b0ff7a30`). Romance, Girls' Love, Genderswap, Reverse Harem 태그도 있다(직접 호출). — [MangaDex API /manga/tag](https://api.mangadex.org/manga/tag)
- Boys' Love 태그가 붙은 작품은 16,040건이다(전체 116,056건, 모든 contentRating 포함, 직접 호출). — [MangaDex API /manga](https://api.mangadex.org/manga?limit=1&includedTags[]=5920b825-4181-4a17-beeb-9918b0ff7a30&contentRating[]=safe&contentRating[]=suggestive&contentRating[]=erotica&contentRating[]=pornographic)
- BL 작품의 원작 언어: 일본어 12,429 / 한국어 2,334 / 중국어 984 / 영어 212 / 홍콩 중국어 34. 영어 번역이 있는 BL은 11,944건, 한국어 번역이 있는 BL은 8건이다(직접 호출). — [MangaDex API /manga](https://api.mangadex.org/manga?limit=1&includedTags[]=5920b825-4181-4a17-beeb-9918b0ff7a30&originalLanguage[]=ko)
- 작품 항목의 필드: title, altTitles, description(줄거리), originalLanguage, publicationDemographic, status, year, contentRating, tags, availableTranslatedLanguages 등(직접 호출). — [MangaDex API /manga](https://api.mangadex.org/manga?limit=1&includedTags[]=5920b825-4181-4a17-beeb-9918b0ff7a30)
- 태그로 거를 때는 `includedTags[]`, `excludedTags[]`에 태그 ID를 넣는다. — [MangaDex docs: manga search](https://api.mangadex.org/docs/03-manga/search/)
- 제한: IP당 초당 약 5회(최소 보장치), 넘으면 429, 계속 보내면 임시 403 차단. 모든 요청에 User-Agent가 있어야 하고 위조하면 안 된다. offset과 size의 합이 10,000을 넘는 요청은 거절된다. size는 보통 100까지다. — [MangaDex docs: limitations](https://api.mangadex.org/docs/2-limitations/)

AniList (공식 GraphQL API, 무료, 공개 데이터는 인증 없이 조회)
- 속도 제한은 분당 90회인데, 현재는 API가 저하 상태라 분당 30회로 묶여 있다. 넘으면 1분간 차단된다. — [AniList docs: rate limiting](https://docs.anilist.co/guide/rate-limiting)
- 실제 응답 헤더도 `x-ratelimit-limit: 30`이었다(직접 호출). — [AniList GraphQL endpoint](https://graphql.anilist.co)
- "Boys' Love" 태그가 붙은 항목 수: 애니메이션 406건, 소설 형식(NOVEL) 323건. 만화 유형 전체(소설 포함)는 50건씩 넘겼을 때 64번째 페이지에도 결과가 있어 3,150건이 넘고, 5,000번째 항목을 넘는 페이지는 API가 거절했다(직접 호출). — [AniList GraphQL endpoint](https://graphql.anilist.co)

MyAnimeList (공식 API v2, 클라이언트 ID 필요)
- 공식 API v2(beta)가 있고, 로그인 없이 읽을 때는 `X-MAL-CLIENT-ID` 헤더로 클라이언트를 인증한다. 클라이언트 ID는 웹의 프로필 설정에서 신청한다. — [MyAnimeList API v2 reference](https://myanimelist.net/apiconfig/references/api/v2)
- API 이용에는 별도의 라이선스·개발자 약관이 있다. — [MAL API License and Developer Agreement](https://myanimelist.net/static/apiagreement.html)
- 한 래퍼 라이브러리는 MAL API의 속도 제한이 명시돼 있지 않다며 초당 1회 이하를 권한다. — [docs.rs: myanimelist crate](https://docs.rs/crate/myanimelist/0.2.2)

Wattpad (공식 공개 API 없음, 약관으로 스크래핑 금지)
- 이용약관(최종 개정 2019-05-13)에 "Don't scrape Wattpad."라는 항목이 있다. 수동이든 자동이든 크롤링·스파이더링으로 콘텐츠를 뽑는 일을 금지하고, 이용은 개인적·비상업적 목적으로 제한한다. — [Wattpad Terms of Service](https://policies.wattpad.com/terms/)
- 공개 개발자 API는 2018년 4월 무렵 닫혔고 지금은 내부용이라고 한 제3자 API 목록 사이트가 적고 있다(Wattpad 공식 확인은 아님). — [apis.io: Wattpad](https://apis.io/providers/wattpad/)
- 비공식 수집 도구와 유료 대행 스크레이퍼가 있다. 제목, 작가, 태그, 조회수·투표수, 언어, 완결 여부를 공개 JSON에서 읽는다고 설명한다. — [Apify: Wattpad Story Metadata Scraper](https://apify.com/jungle_synthesizer/wattpad-story-metadata-api-scraper)
- FanFicFare 지원 목록에 wattpad.com이 있다. — [FanFicFare SupportedSites](https://github.com/JimmXinu/FanFicFare/wiki/SupportedSites)

FanFiction.net (API 없음, Cloudflare 차단)
- FanFicFare는 fanfiction.net을 "제한 지원" 사이트로 분류한다. Cloudflare 차단 때문이다. — [FanFicFare SupportedSites](https://github.com/JimmXinu/FanFicFare/wiki/SupportedSites)
- 약관은 정해진 기간에 사람보다 많은 요청을 보내는 자동화 시스템(로봇, 스파이더, 오프라인 리더)을 금지한다(제3자 약관 요약 사이트 인용). — [ToS;DR case 389](https://edit.tosdr.org/cases/389)
- 연구용 스크레이퍼는 약관을 지키려고 초당 1쪽으로 속도를 제한했고, 비상업 연구 목적이라고 밝혔다. — [GitHub: cbogart/fanfiction](https://github.com/cbogart/fanfiction)
- 2018년 11월까지의 공개 팬픽 메타데이터(요약문, 단어 수, 리뷰·즐겨찾기 수, 시각) 덤프가 Kaggle에 있다. 본문은 없다. — [Kaggle: Fanfiction.net](https://www.kaggle.com/metrovirus/fanfictionnet)

Royal Road
- 운영진이 포럼에서 스크래핑 방어는 효과가 없다고 말한 글이 있다(약관이 아니라 포럼 댓글). — [Royal Road forum: Content theft and AI](https://www.royalroad.com/ideas/2875)
- FanFicFare 지원 목록에 royalroad.com이 있다. — [FanFicFare SupportedSites](https://github.com/JimmXinu/FanFicFare/wiki/SupportedSites)
- 1,613,875행(챕터 단위로 보이는 행)을 담은 공개 데이터셋이 Hugging Face에 있다(4번 항목 참고). — [Hugging Face: OmniAICreator/RoyalRoad-1.61M](https://huggingface.co/datasets/OmniAICreator/RoyalRoad-1.61M)

ScribbleHub
- "Boys Love" 장르가 있다. 주된 로맨스가 남성 사이이고 작품에서 비중이 클 때만 붙이고, 그렇지 않으면 "Boys Love subplot" 태그를 쓴다(이용자가 쓴 비공식 안내). — [Scribble Hub forum guide](https://forum.scribblehub.com/goto/post?id=94588)
- FanFicFare는 scribblehub.com을 "제한 지원"으로 분류한다(Cloudflare 차단, 프록시 기능 필요). — [FanFicFare SupportedSites](https://github.com/JimmXinu/FanFicFare/wiki/SupportedSites)
- 약 17,500개 시리즈, 373,000개 챕터를 담은 공개 데이터셋이 있고, 장르와 태그 필드가 있다. — [Hugging Face: RyokoAI/ScribbleHub17K](https://huggingface.co/datasets/RyokoAI/ScribbleHub17K)

Novel Updates
- 공식 API가 없어서 비공식 도구는 웹 페이지를 긁어 값을 돌려준다. — [GitHub: byronvanstien/Raitonoberu](https://www.github.com/byronvanstien/Raitonoberu)
- 유료 대행 스크레이퍼가 시리즈 검색 결과에서 제목, 평점, 언어, 챕터 수, 장르를 뽑는다(결과 1,000건당 4.99달러부터). — [Apify: NovelUpdates Series Search Scraper](https://apify.com/powerai/novelupdates-series-search-scraper)
- 태그 770개와 태그별 정의를 담은 파일(162KB, MIT 표시)이 Hugging Face에 있다(직접 내려받아 행 수 확인). — [Hugging Face: Feydar/novelupdates_tags](https://huggingface.co/datasets/Feydar/novelupdates_tags)
- FanFicFare는 novelupdates를 지원하지 않는다. — [FanFicFare SupportedSites](https://github.com/JimmXinu/FanFicFare/wiki/SupportedSites)

Tapas, Webnovel
- Tapas의 만화·소설을 긁는 유료 대행 스크레이퍼가 있다. — [Apify: Tapas Comics & Novels Scraper](https://apify.com/crawlerbros/tapas-scraper)
- FanFicFare는 webnovel.com 지원을 2022년 7월에 뺐고, Tapas는 목록에 없다. — [FanFicFare SupportedSites](https://github.com/JimmXinu/FanFicFare/wiki/SupportedSites)

Goodreads
- Goodreads는 2020년 12월에 공개 API를 폐기했고 새 개발자 키를 발급하지 않는다. — [Goodreads Developers: API deprecation](https://www.goodreads.com/topic/show/21788520-api-deprecation)
- 대안으로 UCSD Book Graph가 있다. 2017년 말에 공개 서가만 수집했고, 전체 2,360,655권 가운데 로맨스 부분집합이 335,449권(상호작용 42,792,856건, 리뷰 3,565,378건)이다. 학술 용도 전용이고 재배포와 상업 이용을 하지 말라고 적혀 있다. — [UCSD Book Graph](https://mcauleylab.ucsd.edu/public_datasets/gdrive/goodreads/UCSD%20Book%20Graph.html)

### Inferences
- MangaDex BL 16,040건은 offset 한도 10,000을 넘는다. 원작 언어(일본어 12,429건도 한도 초과)나 연도·상태로 나눠 조회해야 전부 받을 수 있다. 100건씩 받으면 요청은 161회쯤이고 초당 5회 한도 안에서 몇 분이면 끝난다.
- MangaDex에서 한국어 번역이 있는 BL이 8건뿐이다. 한국어 사용자는 영어 description을 읽거나 번역해야 한다.
- AniList의 태그 검색은 태그 순위가 낮은 작품도 함께 돌려준다. 첫 조회에서 BL과 거리가 먼 작품이 맨 앞에 나왔다. BL이 중심인 작품만 고르려면 태그 순위 조건을 함께 걸어야 한다(추정).
- AniList 만화의 BL 태그 건수는 3,150건이 넘는다는 것만 확인됐다. 5,000건 깊이 제한 때문에 한 조건으로 끝까지 넘길 수 없어 연도나 국가로 나눠 조회해야 한다.
- Wattpad는 약관이 수집 자체를 금지하므로, 이미 공개된 소규모 데이터셋을 쓰거나 손으로 읽는 정도가 현실적이다.

### Gaps
- Royal Road, ScribbleHub, Tapas, Webnovel, Novel Updates의 이용약관 원문을 확인하지 못했다(Royal Road 약관 페이지는 403).
- Novel Updates의 Yaoi·Shounen Ai 장르 작품 수, Tapas BL 작품 수, Webnovel LGBT+ 장르 작품 수, Wattpad의 bxb 계열 태그 작품 수를 확인하지 못했다.
- MyAnimeList의 Boys Love 장르 작품 수를 확인하지 못했다. 비공식 API인 Jikan 호출이 연결 실패로 끝났다.
- Wattpad API가 2018년에 닫혔다는 내용은 제3자 사이트 기재뿐이고 공식 공지를 찾지 못했다.
- Goodreads "M/M Romance" 서가의 책 수를 확인하지 못했다.

## 3. TV Tropes의 BL·로맨스 트로프 문서 구성, 라이선스, 공개 데이터셋

### Takeaway
TV Tropes에는 BL 설명 문서(Boys' Love Notes)와 공·수 유형 문서가 있고, 2012년 7월부터 CC BY-NC-SA 라이선스다. 사이트는 자동 접근을 403으로 막지만, 트로프 3만 개와 사례 190만 건을 정리한 연구용 데이터셋과 원문 페이지 65만 건 덤프가 이미 공개돼 있다.

### Cited Findings
- "Boys' Love Notes" 문서(MediaNotes 이름공간)가 있고, 야오이 작품에 자주 나오는 캐릭터 유형 트로프를 모아 둔다. 완성된 캐릭터 유형도 있고 섞어 쓰는 재료도 있다고 설명한다. — [TV Tropes: Boys' Love Notes](https://tvtropes.org/pmwiki/pmwiki.php/MediaNotes/BoysLoveNotes)
- 공(seme)×수(uke) 기본 조합과 수×수, 공×공 조합, 그리고 소우케(수만 하는 인물), 연하공, 순진공, 연상수 같은 세부 유형을 나열한다(검색 결과 요약으로 확인). — [TV Tropes: Boys' Love Notes](https://tvtropes.org/pmwiki/pmwiki.php/MediaNotes/BoysLoveNotes)
- Uke 문서는 공·수 유형 목록으로 독자를 안내한다(검색 결과 요약으로 확인). — [TV Tropes: Uke](https://tvtropes.org/pmwiki/pmwiki.php/Main/Uke)
- 팬층을 다루는 Fujoshi 문서도 있다. — [TV Tropes: Fujoshi](https://tvtropes.org/pmwiki/pmwiki.php/Main/Fujoshi)
- TV Tropes 페이지는 이번 조사에서 HTTP 403을 돌려줬다(2026-12-13 관측). — [TV Tropes: Boys' Love Notes](https://tvtropes.org/pmwiki/pmwiki.php/MediaNotes/BoysLoveNotes)
- 2012년 7월에 라이선스를 CC BY-NC-SA로 바꿨다. 그 전 내용은 CC BY-SA로 공개됐었다. — [Wikipedia: TV Tropes](https://en.wikipedia.org/wiki/TV_Tropes)
- Gala 외(2020) 데이터셋: 트로프 약 3만 개, 사례 190만 건, 작품 4만 편(영화·TV·문학). 파일은 tropes(TropeID, Trope, Description)와 film/tv/lit_tropes(Title, Trope, Example)로 나뉘고, 구글 드라이브에서 약 650MB로 받는다. 저장소에 라이선스 표시는 없다. — [GitHub: dhruvilgala/tvtropes](https://github.com/dhruvilgala/tvtropes)
- TvTroper: tvtropes.org 위키 페이지 최대 651,522건의 원문 HTML 덤프. 20.7GB zip 하나이고, 필드는 URL과 HTML 두 개다. 카드의 라이선스 표시는 apache-2.0이다. — [Hugging Face: RyokoExtra/TvTroper](https://huggingface.co/datasets/RyokoExtra/TvTroper)
- DBTropes: TV Tropes를 RDF로 변환한 프로젝트이고 마지막 덤프는 2016년이다(검색 결과 요약으로 확인). — [Tropes in films (arXiv 2006.05380)](https://arxiv.org/pdf/2006.05380.pdf)
- DBTropes 2016년 스냅숏은 작품과 트로프의 이분 그래프로도 공개돼 있다. — [Netzschleuder: dbtropes_feature](https://networks.skewed.de/net/dbtropes_feature)
- tropescraper: 트로프를 긁는 공개 도구(LGPL-3.0, 별 34개, 마지막 푸시 2023-05-22). — [GitHub: rhgarcia/tropescraper](https://github.com/rhgarcia/tropescraper)
- 그 밖에 Hugging Face에 charsiu/tvtropes(4.7GB, 카드 없음)와 adorkin/tvtropes2imdb(CC0 표시, 1천~1만 행)가 있다. — [Hugging Face: adorkin/tvtropes2imdb](https://huggingface.co/datasets/adorkin/tvtropes2imdb)

### Inferences
- 데이터셋 카드의 apache-2.0, CC0 표시는 올린 사람이 붙인 것이다. 원문은 CC BY-NC-SA이므로 비상업·동일조건 조건이 그대로 따라온다고 보는 편이 안전하다.
- Gala 데이터셋의 tropes 파일에는 트로프 이름과 설명이 있어서, "Uke", "Seme" 같은 이름으로 걸러 BL 관련 트로프와 사례를 뽑을 수 있다(BL 트로프가 얼마나 들어 있는지는 확인하지 않았다).
- TV Tropes는 작품 줄거리가 아니라 "이야기 장치의 이름과 사례"를 주는 자료다. 반전 지점이나 관계 구도를 이름 붙여 익히는 데 맞는다.

### Gaps
- Yaoi Genre, Boys' Love Genre 같은 장르 색인 문서의 정확한 이름과 구성, Boys' Love Notes의 목차를 확인하지 못했다(403).
- TV Tropes가 스크래핑이나 API에 대해 밝힌 공식 정책을 확인하지 못했다.
- Kaggle에 TV Tropes 데이터셋이 있는지 검색으로는 찾지 못했다.
- Gala 데이터셋과 TvTroper의 수집 시점이 문서에 없다.

## 4. Hugging Face·Kaggle·Zenodo·GitHub에 공개된 팬픽션·로맨스·웹소설 데이터셋과 삭제·논란 사례

### Takeaway
내려받기만 하면 되는 가장 큰 BL 관련 자료는 AO3 메타데이터 1,300만 건 덤프(7.36GB, 본문·요약 없음, CC BY-NC 4.0)다. 본문이 든 AO3 덤프는 2025년 4월 DMCA로 내려갔고, 남아 있는 본문 데이터셋은 접근 승인제이거나 라이선스가 불분명하다. Hugging Face에서 "danmei", "boys love", "jjwxc"로 검색하면 결과가 없다.

### Cited Findings

AO3 계열 (Hugging Face)
- trentmkelly/archiveofourown-meta: 공개 작품 약 1,300만 건의 메타데이터만 담았다. JSONL 한 파일(`combined_metadata.jsonl`, 7,361,797,072바이트). 필드는 id, title, author, Fandom(s), Rating, Category, Relationship, Characters, Archive Warning, Additional Tags, Language, published, completed, chapters, words. 본문은 없다. CC BY-NC 4.0, 마지막 수정 2025-04-27. 카드는 용도에 생성형 AI 학습을 적고 있다. — [Hugging Face: trentmkelly/archiveofourown-meta](https://huggingface.co/datasets/trentmkelly/archiveofourown-meta)
- 같은 데이터의 사본이 yrtsk, sophia1766, dfdddddddd 계정에 있다. yrtsk 카드는 메타데이터와 ID만 있다는 이유의 삭제 요구에는 답하지 않겠다고 적는다. — [Hugging Face: yrtsk/archiveofourown-meta](https://huggingface.co/datasets/yrtsk/archiveofourown-meta/blob/main/README.md)
- nyuuzyou/archiveofourown: 약 1,260만 건 전문. 2025-04-09 비활성화, 현재도 disabled(1번 항목 참고). — [Hugging Face: nyuuzyou/archiveofourown](https://huggingface.co/datasets/nyuuzyou/archiveofourown)
- midwestern-simulation-active/ao3_random_subset: 64,000건, 본문(text)과 메타데이터(Kudos, Hits, Bookmarks, Comments, Relationship, Additional Tags 등) 포함, 내려받기 1.73GB, 라이선스 표시 없음, 마지막 수정 2025-07-20. — [Hugging Face: ao3_random_subset](https://huggingface.co/datasets/midwestern-simulation-active/ao3_random_subset/blob/main/README.md)
- ray0rf1re/AO3-2020: 1천만~1억 행, CC BY-NC 4.0 표시, 접근 승인제(gated manual), 2026-05-14 생성, 내려받기 36,776회. — [Hugging Face: ray0rf1re/AO3-2020](https://huggingface.co/datasets/ray0rf1re/AO3-2020)
- storagestuffnobody/mid-training-40b-fixed-ao3: 보관된 HTML에서 다시 파싱한 AO3 작품 347,887건이 들어 있다. 제목, 작가, 요약·노트, 태그, 단어 수, 챕터 본문이 text 열 하나에 합쳐져 있다. 라이선스 표시 없음, 마지막 수정 2026-10-31. — [Hugging Face: mid-training-40b-fixed-ao3](https://huggingface.co/datasets/storagestuffnobody/mid-training-40b-fixed-ao3)
- alpindale/ao3: 접근 승인제이고 설명란에 접근 요청을 그만 보내라고 적혀 있다(2024-06 생성). — [Hugging Face: alpindale/ao3](https://huggingface.co/datasets/alpindale/ao3)

AO3 계열 (Kaggle, Zenodo)
- Kaggle "AO3 dataset - collected 4 Oct 2025": 개별 작품 페이지가 아니라 검색 결과를 긁은 자료다. 태그, 단어 수, kudos, 댓글, 북마크, 조회수, 완결 여부, 시리즈 위치가 있고 게시일과 본문은 없다. — [Kaggle: csutliff1](https://www.kaggle.com/datasets/csutliff1/ao3-dataset-collected-4-oct-2025)
- Kaggle "Ao3: Selective data dump for fan statisticians": 2021년 2월 공식 덤프의 사본. — [Kaggle: fanauntags](https://www.kaggle.com/datasets/fanauntags/ao3-selective-data-dump-for-fan-statisticians)
- Kaggle "AO3 2021 Snapshot Dataset": 약 60만 건을 works, tags, work-tag 표로 나눈 자료. — [Kaggle: zaynabbadawy](https://www.kaggle.com/datasets/zaynabbadawy/ao3-2021-snapshot-dataset)
- Zenodo 15330747(2025-05-03, CC BY 4.0): 논문 "Sameness entices, but novelty enchants in fanfiction online"의 데이터. AO3 작가가 권리를 갖는다는 이유로 본문은 싣지 않고 팬덤별 작품 URL과 메타데이터(AdditionalTags, ArchiveWarnings, Category, Characters, Fandoms, Kudos, Hits, Bookmarks, Comments, Rating, Relationship, Title, Words, 날짜 등, 203MB)만 공개했다. — [Zenodo 15330747](https://zenodo.org/records/15330747)
- Zenodo 7976807(2023-05-27, CC BY 4.0): Webis Trigger Warning Corpus 2023. AO3 작품 100만 건에 경고 라벨 최대 36종을 붙였다. 파일은 "dehydrated" JSONL 1.08GB 하나다. — [Zenodo 7976807](https://zenodo.org/records/7976807)
- Zenodo 24444786(2026-11-22, CC BY 4.0): 그리스 신화 영어 팬픽 5,154편의 메타데이터. 2022년에 AO3Scraper로 모았고, 저작권 때문에 본문은 지웠고 작가 이름은 익명 처리했다. — [Zenodo 24444786](https://zenodo.org/records/24444786)

다른 팬픽·웹소설 사이트
- mrzjy/fanfiction_meta: fanfiction.net 작품의 메타데이터(category, rating, chapters, words, story_url, summary, language). 라이선스 표시 "cc", arrow 파일 5개가 각 약 430MB. — [Hugging Face: mrzjy/fanfiction_meta](https://huggingface.co/datasets/mrzjy/fanfiction_meta)
- OmniAICreator/RoyalRoad-1.61M: 1,613,875행. 필드는 title, author, status, tags, warnings, description, 각종 점수, total_views, followers, favorites, chapter_title, text 등. MIT 표시, 내려받기 12.46GB. — [Hugging Face: OmniAICreator/RoyalRoad-1.61M](https://huggingface.co/datasets/OmniAICreator/RoyalRoad-1.61M)
- RyokoAI/ScribbleHub17K: 약 17,500개 시리즈·373,000개 챕터. 본문과 meta(title, author, rating, genre, tags). apache-2.0 표시. — [Hugging Face: RyokoAI/ScribbleHub17K](https://huggingface.co/datasets/RyokoAI/ScribbleHub17K)
- Fizzarolli/wattpad2: 8,817편(중복 제거판 7,466편). title, description, tags, chapter_names, chapter_contents, language. 라이선스 표시 없음. — [Hugging Face: Fizzarolli/wattpad2](https://huggingface.co/datasets/Fizzarolli/wattpad2)
- sleeping-ai/wattpad-complete: 카테고리별 스토리 링크 약 2만 개(본문 아님), MIT 표시. — [Hugging Face: sleeping-ai/wattpad-complete](https://huggingface.co/datasets/sleeping-ai/wattpad-complete)
- botp/RyokoAI_Syosetu711K: 2023-03-26~27에 小説家になろう에서 긁은 약 711,700편. 본문과 메타데이터. apache-2.0 표시. 원본 저장소(RyokoAI/Syosetu711K)는 지금 접근 오류가 난다. — [Hugging Face: botp/RyokoAI_Syosetu711K](https://huggingface.co/datasets/botp/RyokoAI_Syosetu711K)
- DSULT-Core/i-love-reading-pixiv-novels: pixiv 소설 13,012,017건의 원시 덤프(2024). 카드 스스로 쓰지 말라고 경고하고, 라이선스는 자체 문구다. — [Hugging Face: i-love-reading-pixiv-novels](https://huggingface.co/datasets/DSULT-Core/i-love-reading-pixiv-novels)
- 중국어 웹소설 일반 코퍼스로 wdndev/webnovel-chinese(apache-2.0 표시, 내려받기 6,200회)가 있다. BL 전용은 아니다. — [Hugging Face: wdndev/webnovel-chinese](https://huggingface.co/datasets/wdndev/webnovel-chinese)

로맨스·트로프
- diltdicker/romance_novel_data-2022: 로맨스 소설의 title, author, isbn13, description과, 장르·트로프 태그(amnesia, alpha-hero, accidental-pregnancy 등)를 0/1 열로 편 자료. 10만~100만 행, openrail 표시, 학습용 parquet 137MB. — [Hugging Face: diltdicker/romance_novel_data-2022](https://huggingface.co/datasets/diltdicker/romance_novel_data-2022)
- bitemporal/romantasy-books-spice-and-tropes: 로맨스 판타지 250권, 시리즈 96개, 트로프 태그 1,137개, 수위 점수. CC BY-NC 4.0. Kaggle과 GitHub에도 같은 자료가 있다. — [Hugging Face: romantasy-books-spice-and-tropes](https://huggingface.co/datasets/bitemporal/romantasy-books-spice-and-tropes)
- UCSD Book Graph 로맨스 부분집합 335,449권(2번 항목 참고). — [UCSD Book Graph](https://mcauleylab.ucsd.edu/public_datasets/gdrive/goodreads/UCSD%20Book%20Graph.html)

검색 결과가 없거나 미미했던 것 (2026-12-13 Hugging Face·Zenodo API 직접 호출)
- Hugging Face에서 "danmei", "boys love", "jjwxc" 검색 결과는 0건이다. "yaoi"는 1천 행 미만 데이터셋 2개뿐이다. — [Hugging Face datasets search](https://huggingface.co/api/datasets?search=danmei)
- Zenodo에서 "danmei", "wattpad", "tvtropes", "syosetu"로 찾은 데이터셋 가운데 관련 있는 것은 없다. — [Zenodo records search](https://zenodo.org/api/records?q=danmei&type=dataset)

연구자들의 배포 관행
- FicSim 데이터셋은 AO3의 스크래핑 억제 조치를 언급하고, 작가가 붙인 메타데이터를 작가 동의를 받아 실었다. — [FicSim (arXiv 2510.20926)](https://arxiv.org/html/2510.20926v1)
- 전산 팬픽 연구는 질적 연구 이론에 뿌리를 둔 윤리적 보관·연구 관행에 기반해야 한다는 논문이 있다. — [Beyond Style: Rethinking Computational Fanfiction Research (JDMDH)](https://jdmdh.episciences.org/16543/pdf)

### Inferences
- 학술 데이터셋은 "본문은 빼고 URL·메타데이터만 배포"하는 쪽으로 굳어졌다(Zenodo 15330747, 24444786, Webis의 dehydrated 파일). 본문이 통째로 든 데이터셋은 삭제 위험이 크고 출처·동의가 불분명하다.
- archiveofourown-meta에서 Category에 M/M이 든 행만 고르면 수백만 건의 "제목 + 관계 태그 + 캐릭터 + 추가 태그"가 나온다. BL 태그·트로프 빈도를 보는 데는 현재 가장 큰 기성 자료다. 다만 요약문과 kudos가 없어서 "인기 있는 줄거리"를 고르지는 못한다.
- kudos·조회수와 태그가 함께 있는 기성 자료는 Kaggle의 2025년 10월 수집본과 Zenodo 15330747, ao3_random_subset(64,000건)이다. 규모는 작지만 인기 기준으로 추릴 수 있다.
- midwestern-simulation-active/ao3_random_subset과 ray0rf1re/AO3-2020은 필드 구성이 삭제된 nyuuzyou 덤프와 비슷해 그 파생물일 가능성이 있다(추정, 카드에 출처가 없다).
- Hugging Face의 라이선스 표시(MIT, apache-2.0 등)는 올린 사람이 붙인 것이고 원 저작자의 허락을 뜻하지 않는다.

### Gaps
- Kaggle 2025년 10월 수집본의 행 수와 대상 범위(전체인지 일부 팬덤인지)를 확인하지 못했다.
- ray0rf1re/AO3-2020, alpindale/ao3의 실제 내용과 출처는 접근 승인제라 확인하지 못했다.
- marianna13/fanfics(100만~1,000만 행, 카드 없음)의 출처 사이트를 확인하지 못했다.
- 러시아·중국 호스팅과 ModelScope에 다시 올라간 nyuuzyou 덤프의 현재 상태를 확인하지 못했다.
- Zenodo의 PAN 저자 판별 과제 데이터(5106099 등)가 "fanfiction" 검색에 잡히지만, 어느 사이트의 팬픽인지는 이번에 확인하지 않았다.
- BL·danmei만 골라 정리한 공개 데이터셋은 찾지 못했다.

## 5. 일본어권(pixiv 소설, 小説家になろう, ムーンライトノベルズ, カクヨム)과 중국어권(晋江文学城, 长佩)의 메타데이터 수집 경로

### Takeaway
小説家になろう와 ムーンライトノベルズ는 인증 없는 공식 API로 BL 작품의 줄거리(あらすじ)와 키워드를 받을 수 있다. 조사일 기준 なろう BL 24,307건, ムーンライト BL 41,131건이다. pixiv와 カクヨム는 공식 API가 없고, 晋江·长佩는 공개 경로를 찾지 못했다.

### Cited Findings

小説家になろう (공식 API)
- なろう小説API는 `https://api.syosetu.com/novelapi/api/`에 GET으로 요청한다. 출력은 yaml(기본), json, php, atom, jsonp이고 gzip 압축을 권장한다. — [なろう小説API](https://dev.syosetu.com/man/api/)
- 한 번에 받는 건수(lim)는 1~500, 시작 위치(st)는 1~2000이다. — [なろう小説API](https://dev.syosetu.com/man/api/)
- 받을 수 있는 항목: title, ncode, writer, story(줄거리), keyword, biggenre, genre, 게재·갱신 일시, length(글자 수), 회차 수, 완결 여부, isr15, isbl, isgl, iszankoku, istensei, istenni, global_point와 기간별 포인트, 북마크 수, 감상 수, 리뷰 수, 평가 포인트, 회화율. 본문 항목은 없다. — [なろう小説API](https://dev.syosetu.com/man/api/)
- `isbl=1`은 "ボーイズラブ" 키워드가 든 작품만 고르고 `notbl=1`은 뺀다. — [なろう小説API](https://dev.syosetu.com/man/api/)
- 이용 제한은 현재 두지 않지만 부하에 따라 도입할 수 있다고 적혀 있다. 캐시를 쓰되 길어도 2주 안에 갱신·삭제하라고 한다(문서 원문 직접 확인). — [なろう小説API](https://dev.syosetu.com/man/api/)
- `isbl=1` 조회 결과는 24,307건이다(전체 1,281,280건). 키워드 "BL" 검색은 6,631건이다(직접 호출). — [なろう小説API 호출](https://api.syosetu.com/novelapi/api/?out=json&lim=1&isbl=1&of=t-n-k)

ムーンライトノベルズ (공식 R18 API)
- なろうR18小説API의 nocgenre 값: 1 ノクターンノベルズ(남성향), 2 ムーンライトノベルズ(여성향), 3 ムーンライトノベルズ(BL), 4 ミッドナイトノベルズ(성인향). — [なろうR18小説API](https://dev.syosetu.com/xman/api/)
- 출력 항목은 title, ncode, writer, story, keyword, nocgenre, 일시, 분량, isbl 등 플래그, 포인트·반응 수치이고 본문 항목은 없다. lim 1~500, st 1~2000. 인증이나 API 키에 대한 언급이 없다. — [なろうR18小説API](https://dev.syosetu.com/xman/api/)
- 이 API로 얻은 정보는 18세 미만에게 보여 주면 안 된다고 명시돼 있다. — [なろうR18小説API](https://dev.syosetu.com/xman/api/)
- `nocgenre=3`(ムーンライト BL)은 41,131건, `nocgenre=2`(여성향)는 41,700건, R18 전체는 162,399건이다(직접 호출). — [なろうR18小説API 호출](https://api.syosetu.com/novel18api/api/?out=json&lim=1&nocgenre=3&of=t-n-k-ng-s)
- API 래퍼 라이브러리 node-narou는 R18 검색 함수(searchR18)도 제공한다(마지막 푸시 2026-12-06). — [GitHub: deflis/node-narou](https://www.github.com/deflis/node-narou)
- FanFicFare 지원 목록에 syosetu.com(ncode, novel18)이 있다. — [FanFicFare SupportedSites](https://github.com/JimmXinu/FanFicFare/wiki/SupportedSites)

pixiv 소설
- 비공식 라이브러리 pixivpy(별 2,059개, 마지막 푸시 2025-07-31)에 소설 메서드가 있다: search_novel, novel_detail, webview_novel(본문 포함), user_novels, novel_series, novel_recommended, novel_new, novel_comments. 비밀번호 로그인은 더 안 되고 refresh token으로 인증한다. 자체 벤치마크에서 속도 제한에 여러 번 걸렸다고 적혀 있다. — [GitHub: upbit/pixivpy](https://github.com/upbit/pixivpy)
- pixiv는 2023년 5월 31일 약관 개정으로, 투고된 작품을 정보 해석(AI 개발을 위한 학습 포함)에 써서 투고자에게 불이익을 주는 행위를 금지 행위(제14조)에 넣었다. 투고자의 허락이 있으면 예외다. — [pixiv 공지 9640](https://www.pixiv.net/info.php?id=9640)
- 같은 개정에서 그런 행위를 돕는 도구·모델의 배포도 금지 행위로 명시됐다고 보도됐다. — [KAI-YOU](https://kai-you.net/article/86897)

カクヨム
- カクヨム 이용약관은 서비스에서 얻은 데이터·문장을 저작권법이 인정하는 사적 사용 범위를 넘어 복제·판매·출판에 쓰는 것을 금지한다. 투고 콘텐츠의 저작권은 회원에게 있다(약관 원문 직접 확인). — [カクヨムサービス利用規約](https://kakuyomu.jp/legal/tos)
- FanFicFare 지원 목록에 kakuyomu.jp가 있다. — [FanFicFare SupportedSites](https://github.com/JimmXinu/FanFicFare/wiki/SupportedSites)

晋江文学城, 长佩
- 晋江은 耽美 소재에서 독점에 가까운 지위에 있고, 纯爱 구역 총점 순위 상위 200편 중 40편이 영상화 판권을 팔았다고 한 기사가 있다. — [网易 기사](https://www.163.com/dy/article/L36B8OB00556KPOZ.html)
- 晋江용 비공식 크롤러가 GitHub에 있다. dev-chenxing/jjwxc-crawler는 책 번호로 비VIP 챕터를 내려받는다(별 15개, 마지막 푸시 2025-02-27). — [GitHub: dev-chenxing/jjwxc-crawler](https://github.com/dev-chenxing/jjwxc-crawler)
- 7325156/jjwxcNovelCrawler는 별 582개(마지막 푸시 2026-03-15)이고, 학습·교류 전용이며 상업 이용을 금한다는 문구가 설명에 있다. 유료(VIP) 챕터라는 결제 장벽이 있다. — [GitHub: 7325156/jjwxcNovelCrawler](https://github.com/7325156/jjwxcNovelCrawler)
- 여러 웹소설 사이트를 지원하는 범용 도구 lightnovel-crawler가 있다(별 2,752개, GPL-3.0, 마지막 푸시 2026-12-08). — [GitHub: lncrawl/lightnovel-crawler](https://github.com/lncrawl/lightnovel-crawler)
- danmei 문학은 공(攻, gong)과 수(受, shou)라는 고유 용어를 쓰고 이는 seme·uke에 대응한다(검색 결과 요약으로 확인). — [Wikipedia: Danmei](https://en.wikipedia.org/wiki/Danmei)

### Inferences
- なろう와 ムーンライト를 합치면 BL 줄거리·키워드 65,438건을 공식 API로 받을 수 있다. 이번 조사에서 확인한 경로 가운데 "허용된 방법으로 BL 줄거리를 가장 많이 얻는 길"이다.
- st가 2000까지이고 lim이 500까지라 조건 하나로는 2,499건까지만 넘길 수 있다. 41,131건을 다 받으려면 갱신일 범위나 분량 같은 조건으로 17구간 이상 나눠야 한다.
- ムーンライト BL은 R18 사이트 자료다. API는 줄거리와 키워드만 주지만 그 내용 자체가 성인 대상일 수 있고, 18세 미만 열람 금지 조건이 붙는다.
- pixiv 소설은 수집 도구가 있어도 로그인 토큰이 필요하고 2023년 약관이 AI 학습 목적 이용을 막고 있어, 대량 수집 대상으로는 맞지 않는다.
- 晋江의 메타데이터를 중국어 원문으로 대량 수집할 공개 경로는 사실상 없다. 영어권 색인인 Novel Updates나 MangaDex·AniList의 중국 원작 BL(MangaDex 984건)로 우회하는 편이 현실적이다.

### Gaps
- pixiv 이용약관이 스크래핑·크롤링 일반을 금지하는지 확인하지 못했다(약관 페이지에서 해당 문구를 읽어 내지 못했다).
- pixiv 소설의 BL 태그(BL, 腐向け 등) 작품 수를 확인하지 못했다.
- カクヨム에 공식 API가 없다는 점을 공식 문서로 확인하지 못했다. 약관에서 자동 수집을 직접 금지하는 조항도 찾지 못했다. カクヨム의 BL 태그 작품 수도 확인하지 못했다.
- 晋江의 纯爱 작품 수와 전체 대비 비율, 晋江·长佩의 이용약관과 robots 정책, 长佩의 공개 API나 수집 도구를 확인하지 못했다.
- 일본 소설 투고 사이트 11곳의 AI 규약을 비교한 기사(2026년 7월판)가 검색에 잡혔으나 읽지 않았다: https://koubo.jp/article/95178

## 6. 영어·일본어·중국어 자료를 한국어 사용자가 쓸 때, 본문보다 요약문과 태그만 대량 수집하는 방법의 현실성

### Takeaway
요약문과 태그만 모으는 방법은 현실적이다. 공식 API 세 곳(なろう, ムーンライト, MangaDex)만으로 BL 줄거리 약 8만 건을 받을 수 있고, AO3 태그는 1,300만 건짜리 메타데이터 덤프 하나로 해결된다. 다만 AO3의 요약문과 인기 지표를 대량으로 얻는 허용된 경로는 없다.

### Cited Findings
- なろう小説API는 줄거리(story)와 키워드(keyword)를 한 번에 500건까지 주고, 이용 제한을 현재 두지 않는다. — [なろう小説API](https://dev.syosetu.com/man/api/)
- なろう BL 24,307건, ムーンライト BL 41,131건(직접 호출). — [なろうR18小説API 호출](https://api.syosetu.com/novel18api/api/?out=json&lim=1&nocgenre=3&of=t-n-k-ng-s)
- MangaDex BL 16,040건에 description과 tags가 있고, 초당 약 5회까지 요청할 수 있다. — [MangaDex docs: limitations](https://api.mangadex.org/docs/2-limitations/)
- AniList는 분당 30회(현재)이고, BL 태그 소설 323건·애니메이션 406건을 확인했다(직접 호출). — [AniList docs: rate limiting](https://docs.anilist.co/guide/rate-limiting)
- AO3 메타데이터 덤프는 7.36GB 파일 하나에 제목과 관계·캐릭터·추가 태그, 언어가 있고 요약문과 kudos는 없다. — [Hugging Face: trentmkelly/archiveofourown-meta](https://huggingface.co/datasets/trentmkelly/archiveofourown-meta)
- AO3 M/M 목록은 한 페이지에 20건씩 보여 준다(총 7,792,904건). — [AO3 M/M works](https://archiveofourown.org/tags/M*s*M/works)
- AO3Scraper에는 메타데이터만 받는 옵션이 있고 요청마다 5초 지연을 둔다. — [GitHub: radiolarian/AO3Scraper](https://github.com/radiolarian/AO3Scraper)
- AO3 요약·태그·kudos가 함께 든 소규모 기성 자료: ao3_random_subset 64,000건, mid-training-40b-fixed-ao3의 347,887건(요약·노트·태그 포함). — [Hugging Face: mid-training-40b-fixed-ao3](https://huggingface.co/datasets/storagestuffnobody/mid-training-40b-fixed-ao3)
- fanfiction.net은 요약문이 든 메타데이터 덤프가 Kaggle(2018년 11월까지)과 Hugging Face에 있다. — [Kaggle: Fanfiction.net](https://www.kaggle.com/metrovirus/fanfictionnet)
- 로맨스 소설의 소개글(description)과 트로프 태그가 함께 든 자료가 있다. — [Hugging Face: diltdicker/romance_novel_data-2022](https://huggingface.co/datasets/diltdicker/romance_novel_data-2022)
- Novel Updates의 태그 770개와 정의가 파일로 공개돼 있다. — [Hugging Face: Feydar/novelupdates_tags](https://huggingface.co/datasets/Feydar/novelupdates_tags)

### Inferences
경로별 수집량과 부담을 정리하면 다음과 같다(요청 횟수는 위 수치로 계산한 추정이다).

| 경로 | 얻는 것 | 건수 | 방법 | 부담 |
|---|---|---|---|---|
| なろう小説API (`isbl=1`) | 일본어 줄거리, 키워드, 포인트 | 24,307 | 공식 API, 무료, 인증 없음 | 500건씩 약 49회 + 구간 나누기 |
| なろうR18小説API (`nocgenre=3`) | 일본어 줄거리, 키워드, 포인트 | 41,131 | 공식 API, 무료, 인증 없음 | 500건씩 약 83회 + 구간 나누기, 성인 자료 |
| MangaDex (Boys' Love 태그) | 영어 줄거리, 태그, 원작 언어 | 16,040 | 공식 API, 무료 | 100건씩 약 161회 + 구간 나누기 |
| AniList (Boys' Love 태그) | 영어 줄거리, 순위 있는 태그, 장르 | 소설 323, 애니 406, 만화 3,150 초과 | 공식 GraphQL, 무료 | 분당 30회 |
| AO3 메타데이터 덤프 | 제목, 관계·캐릭터·추가 태그, 등급 | 약 1,300만(M/M만 추리면 수백만 추정) | 파일 내려받기 7.36GB | CC BY-NC, 요약문·kudos 없음 |
| AO3 직접 수집 | 요약문, 태그, kudos, 조회수 | 7,792,904 | 검색 결과 페이지 스크래핑 | 5초 지연 기준 약 22.5일, 속도 제한, 약관 제약 |
| TV Tropes 데이터셋 | 트로프 이름·설명·사례 | 트로프 3만, 사례 190만 | 파일 내려받기 650MB | 원문 CC BY-NC-SA |

- 공식 API 세 곳의 BL 줄거리를 합치면 81,478건(24,307 + 41,131 + 16,040)이다. 요청 횟수는 300회 안팎이라 하루 안에 끝난다.
- AO3는 "태그는 덤프로, 요약문은 소량만"이 현실적인 조합이다. 인기 작품 몇백 편의 요약문은 kudos순 정렬 페이지를 사람이 읽거나, 지연을 둔 소량 수집으로 얻는 정도가 한계다.
- 한국어 사용자가 넘어야 할 것은 언어다. なろう 자료는 일본어, MangaDex·AniList·AO3·TV Tropes는 영어다. 요약문과 태그는 짧아서 번역 부담이 본문보다 훨씬 작다. AO3의 정식 태그와 Novel Updates 태그 정의는 영어 고정 어휘라 한 번 번역해 두면 계속 쓸 수 있다.
- 줄거리 구조(기승전결, 반전 지점)를 배우는 데는 요약문만으로 부족할 수 있다. 요약문은 대개 도입 설정과 갈등의 씨앗까지만 적는다. 전개 구조는 TV Tropes의 트로프 사례나 소수 작품의 본문을 직접 읽어 보충해야 한다(추정).
- 라이선스가 비상업(CC BY-NC, CC BY-NC-SA, 학술 전용)인 자료가 많다. 수익을 내는 유튜브 영상의 참고 자료로 쓸 때 "읽고 배우는 것"과 "자료를 가공해 그대로 싣는 것"은 다르게 취급될 수 있다(추정, 법률 검토는 범위 밖).

### Gaps
- AO3 요약문이 대량으로 든, 접근 제한 없는 기성 데이터셋을 찾지 못했다. 승인제 데이터셋(ray0rf1re/AO3-2020)에 요약문이 있는지 확인하지 못했다.
- なろう API로 구간을 나눠 전량을 받는 일을 실제로 끝까지 해 보지는 않았다. 각 조회의 총건수(allcount)만 확인했다.
- 한국어로 된 AO3 작품이 몇 건인지 몰라, 한국어 원문 자료를 해외 아카이브에서 얼마나 얻을 수 있는지 판단하지 못했다.
- 중국어권(晋江, 长佩)의 요약문·태그를 대량으로 얻는 경로는 찾지 못했다.
