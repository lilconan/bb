# 웹 버전 배포 (Cloudflare Pages, 직접 업로드)

2026-12-19 첫 배포. 뷰어를 비밀번호로 잠근 웹사이트(https://bl-story-lab.pages.dev)로 공유한다. AI는 각 사용자 컴퓨터의 연결 프로그램과 Claude Code(그 사람의 구독)로 실행한다.

## 구조

| 무엇 | 어디에 |
|---|---|
| 뷰어 화면, 선택지, 업데이트 내역 | 웹사이트 `site/` (scripts/34_build_site.py 가 만듦) |
| 작품 색인(works 조각, cards.json) | 웹사이트 `index/<버전>/`. 진단할 때 브라우저가 받아 연결 프로그램에 넘긴다(버전이 바뀌었을 때만) |
| 유형별 인기작 | 웹사이트의 cards.json 을 브라우저가 바로 읽는다(연결 프로그램 없어도 됨) |
| AI(기획, 인물 시트, 진단, 대화로 고치기) | 사용자 컴퓨터의 연결 프로그램(127.0.0.1:8791) → 그 컴퓨터의 `claude` |
| 줄거리 비교 | 사용자 컴퓨터의 원자료(data) 폴더. '내 소설 진단' 창에서 한 번 연결한다 |
| 연결 프로그램 묶음 | 웹사이트 `download/BL-connector.zip` |

## 이 프로젝트에만 해당하는 것

- **프로젝트 이름: `bl-story-lab`**, 주소 `https://bl-story-lab.pages.dev` (2026-12-19 만듦, Pages 직접 업로드 방식. 최신 wrangler 가 새 프로젝트를 Workers 로 넘기려 해서 만들 때만 `--force` 를 썼다). 이름이 바뀌면 두 곳을 함께 고친다: `scripts/30_viewer_server.py` 의 `SITE_ORIGINS` 기본값, `scripts/34_build_site.py` 의 `SITE`. 그 뒤 연결 프로그램 묶음을 다시 받게 해야 한다.
- **GitHub 연결 방식을 쓰지 않는다.** 색인(작품 제목·주소, 성인 작품 포함)을 저장소에 넣지 않기 위해서다. 저장소가 공개든 비공개든 직접 업로드만 쓴다. `site/` 는 `.gitignore` 에 있다.
- **화이트리스트**: 34번의 `VIEWER_FILES` 에 없는 파일은 올라가지 않는다. 뷰어가 새 .js 를 불러오게 되면 목록에 추가한다.
- 색인 파일은 Cloudflare 파일당 25MiB 한도 때문에 20MiB 조각으로 나눈다. 버전(내용 해시)이 주소에 들어가므로 1년 캐시한다. `index/version.json` 만 `no-cache`.
- 검색엔진에 올리지 않는다(`robots.txt` 전체 차단, `X-Robots-Tag: noindex`). 사이트맵·공유 이미지 없음은 의도한 것이다.
- 연결 프로그램은 `SITE_ORIGINS` 의 화면에서 온 요청만 받는다(CORS, 사전 확인에 `Access-Control-Allow-Private-Network`). 색인 받기(`/api/index`)는 웹사이트에서 온 요청만 받는다.
- 브라우저: 크롬·웨일·엣지에서 동작. Safari 는 https 사이트가 http://127.0.0.1 로 요청하는 것을 막을 수 있다.

## 업데이트(새 버전을 올릴 때)

1. 선택지를 바꿨으면 31 → 32 로 색인을 다시 만든다.
2. `python3 scripts/34_build_site.py`
3. 사용자 승인 후 `npx wrangler@latest pages deploy site --project-name bl-story-lab --branch main`
4. 연결 프로그램(30·33번)을 고쳤으면, 사용하는 사람들에게 묶음을 다시 받으라고 알린다.

## 잠금: 사이트 비밀번호 (2026-12-19 사용자 결정)

- Cloudflare Access 는 Zero Trust 무료 플랜도 카드 등록을 요구해서 쓰지 않기로 했다.
- `site/_worker.js`(34번이 만듦)가 모든 요청에 브라우저 기본 로그인 창을 띄운다. 아이디 `bl`, 비밀번호는 Cloudflare 비밀 값 `SITE_PASSWORD`(production). 값은 사용자만 안다.
- 비밀 값이 없거나 8자 미만이면 아무도 못 들어온다(503). preview 환경에는 비밀 값을 넣지 않았으므로 미리보기 배포는 열리지 않는다.
- 비밀번호 바꾸기(사용자가 직접): `npx wrangler@latest pages secret put SITE_PASSWORD --project-name bl-story-lab`. Pages 의 비밀 값은 새 배포부터 적용되므로, 바꾼 뒤에는 다시 배포한다(사용자 승인 후).
- `_headers` 대신 `_worker.js` 가 캐시·검색 차단 머리글을 붙인다(고급 모드에서는 이쪽이 확실하다).

## 배포 기록

- 2026-12-19: '준비 중' 페이지(d1182ccb) → 비밀번호 등록 → 전체 배포(4f2884f4, 색인 04c1ad95edae). 비밀번호 없이 화면·색인·zip·robots 모두 401, 틀린 비밀번호 401, 검색 차단 머리글 확인. 첫 '준비 중' 배포 주소(d1182ccb)는 그 한 줄만 보인다.

## 남은 일

- [ ] 사용자가 비밀번호로 들어가 화면이 뜨는지 확인
- [ ] 연결 프로그램을 켜고 웹사이트에서 AI·진단이 되는지 확인(실제 사이트 주소에서는 아직 시험 전)
- [ ] 윈도우에서 연결 프로그램 실제 시험(맥에서만 시험함)
- [ ] 크롬의 '로컬 네트워크 접근' 허용 묻기가 실제로 어떻게 보이는지 확인
