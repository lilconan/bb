# 웹 버전 배포 (Cloudflare Pages, 직접 업로드)

2026-12-19 시작. 뷰어를 비밀번호(Cloudflare Access)로 잠근 웹사이트로 공유한다. AI는 각 사용자 컴퓨터의 연결 프로그램과 Claude Code(그 사람의 구독)로 실행한다.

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

- **프로젝트 이름: `bl-story-lab`**, 주소 `https://bl-story-lab.pages.dev` (아직 만들지 않음). 이름이 바뀌면 두 곳을 함께 고친다: `scripts/30_viewer_server.py` 의 `SITE_ORIGINS` 기본값, `scripts/34_build_site.py` 의 `SITE`. 그 뒤 연결 프로그램 묶음을 다시 받게 해야 한다.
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

## 처음 한 번 (순서 중요: 잠금을 먼저 건 뒤 색인을 올린다)

1. **사용자**: `npx wrangler@latest login` (브라우저에서 Cloudflare 승인)
2. Claude(승인 후): 프로젝트를 만들고, 색인 없는 '준비 중' 페이지만 먼저 올린다.
3. **사용자**: Cloudflare 대시보드 → Zero Trust → Access → Applications → Self-hosted 로 `bl-story-lab.pages.dev` 와 `*.bl-story-lab.pages.dev` 를 잠그고, 허락할 이메일을 정책에 넣는다(로그인 방법: One-time PIN).
4. Claude: 로그인 없이 열면 Access 로그인 화면으로 가는지 확인한다.
5. Claude(승인 후): `site/` 전체를 올린다.

## 남은 일

- [ ] 1~5 첫 배포
- [ ] 윈도우에서 연결 프로그램 실제 시험(맥에서만 시험함)
- [ ] 크롬의 '로컬 네트워크 접근' 허용 묻기가 실제로 어떻게 보이는지 배포 뒤 확인
