# Claude·Gemini 연동 가정 검증 (BL 대량 자료 활용 설계)

조사일 2026-12-18. 실제 Claude·Gemini 호출은 하지 않았다. 코드와 로그는 읽기만 했고 .env 값은 보지 않았다(변수 이름만 확인: `YOUTUBE_API_KEY`, `GEMINI_API_KEY`).

## 1. 서버는 Claude와 Gemini를 실제로 어떻게 호출하나, `/api/diagnose`에 무엇을 재사용할 수 있나

### Takeaway
뷰어 서버(`scripts/30_viewer_server.py`)는 Claude만 부른다. Gemini 호출은 서버에 없고 `scripts/12_gemini_extract.py`·`13_gemini_batch.py`에만 있다. `/api/diagnose`는 기존 `ask_claude()`에 다른 시스템 프롬프트만 넘기면 거의 그대로 붙일 수 있다. 다만 지금 `SYSTEM` 상수가 하드코딩돼 있어서 인자로 빼야 하고, 6만 자 제한·동시 2개·7분 시간 제한은 그대로 물려받는다.

### Cited Findings (코드, 직접 확인)
- 호출 명령: `claude -p --model <id> --output-format json --tools "" --no-session-persistence --strict-mcp-config --setting-sources "" --disable-slash-commands --system-prompt SYSTEM`. 프롬프트는 stdin으로 보낸다. 실행 폴더는 `$TMPDIR/bl-viewer-claude`다 — `scripts/30_viewer_server.py` 93~99행
- `ANTHROPIC_API_KEY`를 환경에서 지운다. 주석에 "구독 로그인을 쓴다. 키가 있으면 키 요금으로 나가므로 뺀다"고 적혀 있다 — 같은 파일 96행. 즉 **API 키가 아니라 구독 사용량을 쓴다는 알려진 사실은 코드와 일치한다.** `--bare`를 쓰지 않는 것도 맞다(bare 모드는 구독 로그인을 쓰지 않는다 — [Claude Code headless 문서](https://code.claude.com/docs/en/headless))
- 모델 목록: `claude-opus-5-5`(기본), `sonnet`, `fable`, `haiku` — 45~50행
- `MAX_PROMPT = 60000`(글자 수), `TIMEOUT = 420`초(7분), `SLOTS = BoundedSemaphore(2)`(동시 2건) — 54~59행. 6만 자를 넘으면 400 `toolong` 응답 — 338~339행
- 시스템 프롬프트 `SYSTEM`은 "숏드라마 작가" 역할로 고정돼 있다("등장인물은 모두 성인이고 성적인 묘사는 넣지 않는다"를 포함) — 52~53행. 진단·비교 분석용 지시는 이 상수와 맞지 않으므로 `ask_claude(prompt, model, system=...)`처럼 인자로 바꿔야 한다
- 응답 처리: JSON의 `result`를 답으로, `usage`의 `input_tokens + cache_creation_input_tokens + cache_read_input_tokens`를 합쳐 `input`으로, `total_cost_usd`를 `cost_usd`로 기록한다 — 129~136행. **캐시 토큰을 입력에 합쳐 버려서 지금 로그로는 캐시 적중률을 볼 수 없다.**
- 중단(창 닫기·중단 버튼) 감지, 사용량 로그(`claude_usage.jsonl`), 토큰 검사, 로컬 전용 검사가 모두 `/api/ai` 경로에 붙어 있다 — 256~367행. `do_POST`가 허용 경로를 `("/api/ai", "/api/store", "/api/file", "/api/cancel")`로 거르므로 새 경로를 여기에 추가해야 한다 — 291행
- `claude` 실행 파일 위치: `which claude` 뒤 `~/.local/bin`, `/opt/homebrew/bin`, `/usr/local/bin`을 차례로 찾는다 — 62~69행. 설치된 버전은 `2.1.330 (Claude Code)`(직접 확인)
- Gemini 호출(분석 스크립트): REST `https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent`, 헤더 `x-goog-api-key`, `responseMimeType: application/json`, `temperature: 0.2`, 요청 시간 제한 600초 — `scripts/12_gemini_extract.py` 23, 80, 85행. **`safetySettings`는 지정하지 않는다**(파일 전체에 safety 관련 코드 없음)
- 배치 스크립트는 요청 사이 최소 5초 간격을 두고, 503이면 60초 쉰다. 모델은 `["gemini-3.8-flash", "gemini-3.5-flash-lite"]` 순서로, 앞 모델이 429를 내면 그날은 다음 모델로 넘어간다 — `scripts/13_gemini_batch.py` 33~57, 147~153행

### Inferences
- `/api/diagnose`는 "후보 선별(코드) → 특징표 묶음 + 사용자 요약 + 고정 지시문을 한 프롬프트로 → `ask_claude`" 구조면 된다. 재사용할 것: `ask_claude`, `SLOTS`, `log_usage`, `client_gone`/취소 처리, 토큰·로컬 검사, 6만 자 검사. 새로 만들 것: 시스템 프롬프트 인자화, 후보 검색·점수(파이썬, Claude 사용량 없음), 경로 추가.
- 출력 형식을 고정하고 싶으면 CLI의 `--json-schema`를 쓸 수 있다. 결과는 `structured_output` 필드로 오고, Claude가 거부하면 이 필드가 빠진다 — [headless 문서](https://code.claude.com/docs/en/headless). 거부 감지에도 쓸모가 있다.

### Gaps
- 확인 시점(2026-12-18)에 `pgrep -fl gemini` 결과 `13_gemini_batch.py` 프로세스가 보이지 않았다. 로그 마지막 줄은 "22.5시간 뒤(한국 시각 12-19 17:10)에 이어서 진행합니다"다. 대기 중에 꺼졌을 수 있다(규칙상 건드리지 않음). 상위 에이전트가 사용자에게 알릴지 판단할 것.

## 2. `claude -p`는 프롬프트 캐싱을 자동으로 쓰나, 구독 한도는 어떻게 세나, 진단 한 번은 얼마나 쓰나

### Takeaway
**계획서의 "claude -p가 자동으로 캐싱하는지 확인하지 못했다"는 이제 확인됐다. 자동으로 캐싱한다.** 구독 사용자의 `-p` 실행은 1시간 TTL로 캐싱되고, 같은 폴더·같은 모델·같은 앞부분이면 따로 실행한 `-p` 사이에서도 캐시를 읽는다. 프로젝트 로그에도 같은 입력을 되풀이했을 때 비용 추정치가 줄어든 기록이 있다. 다만 진단 요청마다 후보가 달라서 캐시로 아낄 수 있는 몫은 고정 지시문 부분뿐이다. "기대하지 않는 편이 정직하다"는 결론은 크게 틀리지 않는다. 구독 한도는 5시간 창과 주간 한도를 claude.ai와 같이 쓰고, 토큰을 한도로 어떻게 환산하는지는 공개돼 있지 않다.

### Cited Findings
- "Claude Code handles prompt caching for you, unless you disable it." — [Claude Code 프롬프트 캐싱 문서](https://code.claude.com/docs/en/prompt-caching)
- TTL: 구독 사용량 안에서는 "Main conversation"이 1시간이고, 이 묶음에 "non-interactive `-p` runs"가 들어간다고 명시돼 있다. 한도를 넘어 usage credits를 쓰면 5분으로 내려간다 — [같은 문서, Which TTL each request gets](https://code.claude.com/docs/en/prompt-caching)
- 캐시 범위: "In Claude Code, the cache is effectively scoped to one machine and directory." 같은 폴더에서 실행한 세션은 앞부분이 같으면 서로의 캐시를 읽을 수 있다. 모델마다 캐시가 따로다 — [같은 문서, Cache scope / Switching models](https://code.claude.com/docs/en/prompt-caching). 서버는 항상 같은 폴더(`bl-viewer-claude`)와 같은 `--system-prompt`를 쓰고 `--system-prompt`로 바꾸면 git 상태 스냅숏도 빠지므로([headless 문서](https://code.claude.com/docs/en/headless)) 실행 사이 앞부분이 같게 유지되기 좋은 구조다
- 캐시는 앞부분이 정확히 일치할 때만 맞는다: "The match is exact, so a change anywhere in the prefix recomputes everything after it." — [프롬프트 캐싱 문서](https://code.claude.com/docs/en/prompt-caching)
- 확인 방법: `claude -p "hello" --output-format json`의 `usage.cache_creation`에서 `ephemeral_1h_input_tokens` / `ephemeral_5m_input_tokens`를 본다 — [같은 문서](https://code.claude.com/docs/en/prompt-caching)
- 프로젝트 실측(`data/logs/claude_usage.jsonl`): Opus 5.5 요청 3건이 입력 6,902토큰으로 같았고 출력은 비슷했다(2,264 / 2,080 / 1,794). 그런데 `cost_usd`는 0.1014 → 0.0438 → 0.0380으로 줄었다. 같은 입력을 되풀이하면 두 번째부터 캐시 읽기 요금으로 계산된 것과 맞는다. 단, 서버가 캐시 토큰을 입력에 합쳐 기록해서 직접 증명은 안 된다(1번 참고)
- 가장 작은 요청도 입력이 2,799토큰(Haiku), 3,222토큰(Opus)이었다. 사용자 글이 짧아도 요청마다 약 3천 토큰 안팎의 고정 부담(Claude Code 기본 구성)이 있다는 뜻이다(로그 기반 추론)
- `total_cost_usd`는 정가 기준 추정치이고 구독 사용자에게는 청구액이 아니다: "On Pro, Max, and Ultra, the `Estimated cost` figure isn't your bill." — [Claude Code 비용 문서](https://code.claude.com/docs/en/costs); "client-side estimates" — [headless 문서](https://code.claude.com/docs/en/headless)
- 구독 한도: "Pro and Max plans have a five-hour session limit and a weekly limit." "These limits are shared across Claude and Claude Code". Max·Ultra에는 Fable 전용 주간 한도가 따로 있다. 이 문서에는 한도 숫자와 계산 방식이 없다 — [support: Claude Code with Pro or Max](https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan)
- 한도 메시지: 세션·주간 한도는 "shared across all models"라 모델을 바꿔도 풀리지 않는다. 반면 "You've hit your Opus limit" 같은 모델별 한도는 다른 계열 모델로 바꾸면 계속 쓸 수 있다 — [비용 문서](https://code.claude.com/docs/en/costs)
- 캐시 읽기는 "cached token rate"로 계산되고, 이 요금은 표준 입력 요금보다 낮다 — [프롬프트 캐싱 문서](https://code.claude.com/docs/en/prompt-caching). 이 문서는 사용량 비용 기준으로 설명한다. 구독 한도에서도 같은 비율로 아껴지는지는 문서에 없다

### 진단 1회 사용량 추정 (모두 추정치, 실측 아님)
- 입력 글자: 후보 20건 × 300~500자 = 6천~1만 자, 사용자 요약 3천 자, 지시문 1~2천 자를 더하면 약 1만~1.5만 자다. 6만 자 제한의 약 1/4이다.
- 토큰: 한국어·일본어가 섞인 글의 글자당 토큰 비율을 이 조사에서 재지 못했다. 글자당 약 0.7~1.2토큰으로 잡으면 본문 약 0.7만~1.8만 토큰이고, 고정 부담 약 3천 토큰을 더해 **입력 약 1만~2.1만 토큰**이 된다.
- 출력: 기존 로그 중앙값은 Opus 2,656, Sonnet 3,411, Haiku 5,810토큰이다. 비교 분석 보고서도 비슷하게 **2천~6천 토큰**으로 잡는다.
- 비교: 지금 뷰어의 Opus 요청 중앙값은 입력 약 6,900토큰이다. 진단 1회는 그 **약 1.5~3배 입력에 비슷한 출력**이다. 정가 환산 추정치(`cost_usd` 방식)로는 지금 Opus 요청 1건(중앙값 $0.11)의 약 1~2배다. 구독 한도에서 몇 %인지는 공개 자료가 없어 계산할 수 없다.

### Inferences
- 캐싱을 활용하려면 프롬프트를 **고정 지시문(길고 매번 같음) → 후보 특징표 → 사용자 요약** 순서로 놓아야 한다. 같은 사용자 요약으로 후보만 바꿔 다시 진단하는 경우가 많으면 요약을 앞쪽에 두는 편이 낫다. 지시문이 짧으면(1~2천 자) 아낄 몫이 작으니, 계획서처럼 "확실한 절감은 후보 수·특징표 길이 줄이기"라는 결론을 유지하는 것이 맞다.
- 진단을 반복할 때 같은 모델을 계속 쓰면 캐시가 유지된다. 모델을 바꾸면 캐시가 새로 만들어진다.
- 서버 로그에 `cache_read_input_tokens`를 따로 남기도록 고치면(지금은 합산) 실제 절감 효과를 잴 수 있다. 이번 조사 범위에서는 고치지 않았다.

### Gaps
- Pro/Max 한도를 토큰으로 환산하는 공식, 캐시 읽기를 한도에서 몇 배 싸게 치는지는 공식 문서에서 찾지 못했다.
- 최소 캐시 길이(모델별 토큰 하한)는 이번에 확인하지 못했다(API 문서 [prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)에 있을 것).
- Claude 토크나이저의 한국어·일본어 글자당 토큰 비율은 재지 않았다. 실제 호출 없이 정확히 재려면 토큰 계산 API(키 필요)가 필요하다.

## 3. Gemini로 줄거리 10만~15만 건 특징표 만들기: 비용, 무료 한도, 유튜브 분석과 한도 공유, 모델 이름·가격 확인

### Takeaway
모델 이름과 가격은 공식 가격표와 맞는다. 3.5 Flash-Lite는 배치 $0.15/$1.25이고, 3.8 Flash는 2027-01-01부터 두 배가 된다. **다만 계획서의 "syosetu 2.4만 편 1차 태깅 약 $1.4"는 계획서 자신의 토큰 가정(입력 720만, 출력 240만)과 이 가격으로 다시 계산하면 약 $4.1이 나온다. 계산이 틀렸다.** 15만 건이면 Flash-Lite 배치 기준 약 $26, 표준 가격 약 $51이다. 무료 등급에서는 배치를 쓸 수 없다. 무료 한도는 프로젝트 단위라서 같은 키를 쓰는 유튜브 분석과 나눠 쓴다. 무료 등급의 일일 요청 수(RPD)는 공식 문서에 숫자가 없어 소요 일수를 계산할 수 없다.

### Cited Findings
- Gemini 3.5 Flash-Lite: 표준 입력/출력 $0.30/$2.50, 배치 $0.15/$1.25(100만 토큰당). 날짜가 붙은 가격 변경은 없다. 무료 등급은 "Free of charge"이고 무료 등급 데이터는 제품 개선에 쓰인다("Yes", 유료는 "No") — [Gemini 가격표](https://aistudio.google.com/docs/pricing)
- Gemini 3.8 Flash: 표준 $0.75/$3.75, 배치 $0.375/$1.875(2026-12-31까지). 2027-01-01부터 표준 $1.50/$7.50, 배치 $0.75/$3.75. 캐싱 요금도 같은 날 오른다 — [Gemini 가격표](https://aistudio.google.com/docs/pricing). **계획서의 "3.8 Flash 가격이 2027-01-01부터 두 배" 주장은 맞다.**
- 더 싼 대안: Gemini 3.1 Flash-Lite 배치 $0.125/$0.75, Gemini 2.5 Flash-Lite 배치 $0.05/$0.20 — [Gemini 가격표](https://aistudio.google.com/docs/pricing)
- "Free tier batch: Not available for Gemini 3.8 Flash or Gemini 3.5 Flash-Lite." 3.5 Flash-Lite의 무료 등급 캐싱도 없다 — [Gemini 가격표](https://aistudio.google.com/docs/pricing)
- "Rate limits are applied per project, not per API key." "Requests per day (RPD) quotas reset at midnight Pacific time." "Limits vary depending on the specific model being used" — [Gemini rate limits](https://aistudio.google.com/docs/rate-limits.md.txt)
- 공식 rate-limit 문서에는 3.5 Flash-Lite·3.8 Flash의 무료 등급 RPM/TPM/RPD 숫자가 없다. 배치 대기 토큰 표(Tier 1~3)에만 나온다. 실제 값은 AI Studio 대시보드에서 보라고 안내한다 — [Gemini rate limits](https://aistudio.google.com/docs/rate-limits)
- 프로젝트 로그(`data/logs/13_gemini_batch.log`): 2026-12-18 18:04에 "gemini-3.8-flash 의 오늘 한도를 다 썼습니다. 다음 모델로 넘어갑니다"가 찍힌 뒤에도 Flash-Lite로 계속 처리됐다. 누적 완료 164건 중 모델 표기는 3.8-flash 29회, flash-lite 128회다. 같은 날 503(수요 폭주) 실패가 37건 있었다(`gemini_failed.jsonl`: 503 37건, 403 1건). 하루 사용량은 영상 길이 기준 26,473~26,525초(약 7.36시간)로, 스크립트가 정한 7.5시간 자체 상한 근처다(`gemini_budget.json`)

### 비용 재계산 (토큰 가정은 계획서와 같게 건당 입력 300, 출력 100토큰. 실측 아님)
| 건수 | 입력/출력 토큰 | 3.5 Flash-Lite 배치 | 3.5 Flash-Lite 표준 | 3.8 Flash 배치(~12/31) | 3.8 Flash 배치(2027~) |
|---|---|---|---|---|---|
| 2.4만(syosetu) | 720만/240만 | **$4.1**(계획서는 $1.4) | $8.2 | $7.2 | $14.4 |
| 4.9만(계획서 비교 대상) | 1,470만/490만 | $8.3 | $16.7 | $14.7 | $29.4 |
| 15만(이번 의뢰 상한) | 4,500만/1,500만 | $25.5 | $51.0 | $45.0 | $90.0 |

계산식은 입력 토큰(백만) × 입력 단가 + 출력 토큰(백만) × 출력 단가다. 가격은 [Gemini 가격표](https://aistudio.google.com/docs/pricing)를 썼다. 지시문을 건마다 반복하면 입력이 늘고, 3.x 모델이 사고(thinking) 토큰을 쓰면 출력 요금이 더 붙을 수 있다(아래 Gaps).

### Inferences
- 비용 결론("돈은 병목이 아니다")은 유지된다. 다만 총액 추정은 "약 $15, 최악 $80"보다 건수에 정비례하게 다시 적어야 한다. 4.9만 건이면 배치 약 $8, 15만 건이면 배치 약 $26이고, 표준 3.8 Flash를 2027년에 쓰면 15만 건에 $180 안팎이다(45×1.5 + 15×7.5).
- 무료 등급으로 돌리면 돈은 들지 않지만 (a) 배치를 쓸 수 없어 실시간 요청을 하나씩 보내야 하고, (b) 입출력이 Google 제품 개선에 쓰이며, (c) 한도가 프로젝트 단위라서 **같은 키(같은 프로젝트)를 쓰는 유튜브 분석과 일일 한도를 나눠 쓴다.** 로그를 보면 일일 한도가 모델별로 따로 걸린다. 3.8 Flash가 429를 낸 뒤에도 Flash-Lite는 계속 처리됐다. 그래서 태깅을 유튜브 분석이 덜 쓰는 모델에 두면 충돌이 줄어든다. 그래도 둘 다 Flash-Lite를 쓰면 서로 한도를 잡아먹는다.
- 한 요청에 작품 10~20건을 묶어 보내면 요청 수(RPD)가 1/10~1/20로 줄어 무료 한도 일수가 줄어든다. 15만 건을 20건씩 묶으면 7,500요청이다. RPD를 모르니 일수는 AI Studio 대시보드에서 숫자를 본 뒤에 계산해야 한다.
- 503(수요 폭주)이 하루 수십 건 나는 상황이라 대량 실시간 처리에는 재시도 로직이 필수다. 유료 배치는 이 문제를 줄인다(추론).
- 유튜브 분석이 지금 쓰는 "하루 영상 8시간"은 영상 입력에 걸린 한도다. 텍스트 태깅의 한도(RPD/TPM)는 다른 단위라서, 유튜브 분석의 7.5시간 장부(`gemini_budget.json`)로는 태깅 사용량을 관리할 수 없다(추론).

### Gaps
- 3.5 Flash-Lite·3.8 Flash 무료 등급의 RPM/TPM/RPD 숫자는 공식 문서에 없어 찾지 못했다. AI Studio의 [rate-limit 대시보드](https://aistudio.google.com/rate-limit)(로그인 필요)에서 사용자가 직접 봐야 한다. 그래서 무료 한도 소요 일수는 계산하지 못했다.
- 3.x 모델의 기본 사고(thinking) 토큰이 출력 요금에 붙는지, 끌 수 있는지는 이번에 확인하지 못했다. 붙으면 위 출력 비용이 몇 배 늘 수 있다.
- 이 프로젝트가 무료 등급인지 유료(Tier 1+)인지 확인하지 못했다. 코드 주석과 운영 방식은 무료 등급을 전제로 한다.

## 4. 성인 내용 줄거리를 Gemini에 보낼 때 안전 필터로 막힐 가능성, safety_settings로 조정 가능한 범위

### Takeaway
조정할 수 있는 필터(성적 내용 포함)는 2.5 이후 모델에서 기본값이 이미 "꺼짐"이다. 아동 안전 같은 핵심 위해는 항상 막히고 조정할 수 없다. 막히는 비율에 대한 공개 수치는 없다. 필터와 별개로 Google의 금지 사용 정책은 성적으로 노골적인 콘텐츠 생성을 금지하고 API 사용을 자동으로 감시한다. 그래서 "출력은 태그·건조한 요약만"으로 설계하는 것이 필터 조정보다 중요하다.

### Cited Findings
- 조정 가능한 범주: harassment, hate_speech, sexually_explicit, dangerous_content, jailbreak. 단계: `off`, `block_only_high`, `block_medium_and_above`, `block_low_and_above` — [Gemini safety settings](https://aistudio.google.com/docs/safety-settings)
- 기본값: 이 필터들은 "Off by default" for Gemini 2.5 and later models — [Gemini safety settings](https://aistudio.google.com/docs/safety-settings)
- 조정 불가: 아동 안전을 위협하는 콘텐츠 같은 핵심 위해는 "always blocked and cannot be adjusted" — [Gemini safety settings](https://aistudio.google.com/docs/safety-settings)
- 막혔을 때의 모습(현재 문서): HTTP 400이고 오류 `code`가 `safety`, 또는 `prohibited_content`/`jailbreak`/`blocklist`이며 "Input blocked:"로 시작한다 — [Gemini safety settings](https://aistudio.google.com/docs/safety-settings). 프로젝트 코드는 예전 v1beta `generateContent`를 쓰는데, 이 방식은 보통 `finishReason: SAFETY`나 `promptFeedback.blockReason`으로 알렸다. 현재 문서에는 이 필드 설명이 없어 **두 형태를 모두 처리해야 안전하다**(문서 간 불일치. 어느 쪽이 실제로 오는지는 확인하지 못함)
- Google 생성형 AI 금지 사용 정책: 성적으로 노골적인 콘텐츠(예: 포르노·성적 만족 목적) 생성을 금지한다. 교육·다큐멘터리·과학·예술적 고려에 따른 예외가 "있을 수 있다"고 적혀 있다(재량이며 픽션을 명시해 허용하지는 않음). 아동 성착취 관련은 예외가 없다 — [Generative AI Prohibited Use Policy](https://policies.google.com/terms/generative-ai/use-policy)
- Gemini API 사용은 자동 시스템이 금지 정책 위반(성적으로 노골적인 콘텐츠 포함)을 감시하고, 위반 탐지를 위해 프롬프트·출력을 55일 보관한다. 조치는 안내 → 일시 사용 제한 → 정지 → 계정 해지 순이다 — 검색 결과 요약으로 본 [Gemini API usage policies](https://aistudio.google.com/docs/usage-policies). 원문 페이지는 이번에 직접 열지 못했다(리다이렉트). 재확인을 권한다
- 프로젝트 실측: 유튜브 BL 영상 분석 164건 + 실패 38건 중 안전 필터로 막힌 기록은 0건이다(실패는 503 37건, 403 1건, `gemini_failed.jsonl`). 다만 유튜브 영상은 플랫폼 정책상 노골적이지 않은 자료라 성인 소설 줄거리의 차단율을 대표하지 않는다

### Inferences
- 대부분의 줄거리(관계·감정 위주 소개문)는 기본값(필터 꺼짐)에서 막히지 않을 가능성이 크다. 그러나 syosetu R18(`syosetu_r18*` 로그가 있음)처럼 성인 사이트 소개문, 미성년으로 읽힐 수 있는 설정(학생 등)이 섞인 줄거리는 핵심 위해 차단(조정 불가)에 걸릴 수 있다. 이것은 설정으로 풀 수 없다.
- 차단율은 공개 자료가 없으니 200건 표본 시험(계획서 5단계 승인 절차)에서 출처별로 재야 한다. 특히 R18 출처는 따로 재야 한다. 실패를 "permanent"로 표시해 다시 보내지 않게 하는 처리가 필요하다(지금 배치 스크립트에 `permanent` 필드가 있다).
- 금지 정책은 "생성"을 막는다. 그래서 입력은 줄거리여도 출력을 선택지 ID와 중립 요약으로 제한하는 것이 정책·필터 양쪽에서 안전한 설계다(추론).

### Gaps
- 성인 줄거리 텍스트를 Gemini 3.x에 보냈을 때의 실제 차단율은 공개 자료도 프로젝트 실측도 없다.
- 무료 등급 입력이 제품 개선에 쓰일 때 사람이 검토하는지는 이번에 원문으로 확인하지 못했다.

## 5. Claude(구독)에 성인 줄거리 후보를 보내 비교 분석을 시킬 때 거부될 가능성과 피하는 방법

### Takeaway
Anthropic 이용 정책의 "성적으로 노골적인 콘텐츠" 항목에는 분석·요약 예외가 적혀 있지 않다. Opus 5.5·Sonnet 5.5에서는 안전 분류기가 요청을 표시하면 Claude Code가 다른 모델로 자동으로 다시 실행할 수 있다. 원문 줄거리 대신 **특징표(선택지 ID, 중립 요약)만 보내는 방식**이 거부와 정책 위험을 함께 줄이는 확실한 길이다. 계획서의 "후보 특징표 300~500자"는 이미 이 방향이다.

### Cited Findings
- 이용 정책의 성적 콘텐츠 금지 항목: 성관계·성행위를 묘사하거나 요청하는 행위, 성적 페티시·판타지 콘텐츠 생성, 근친상간·수간 조장·묘사, 음란한 대화. 이 항목에 픽션·분석·요약 예외는 적혀 있지 않다. 미성년자는 관할권과 상관없이 18세 미만으로 정의된다 — [Anthropic Usage Policy](https://www.anthropic.com/aup)
- 위반 시 Anthropic은 접근을 제한·정지·해지하거나 출력을 막거나 바꿀 수 있다 — [Anthropic Usage Policy](https://www.anthropic.com/aup)(검색 요약으로 확인)
- Claude Code의 자동 모델 대체: Fable, Opus 5.5, Sonnet 5.5, Opus 5에서 "When a safety classifier flags a request in a category that has a fallback model", Claude Code가 그 모델로 요청을 다시 실행한다 — [프롬프트 캐싱 문서, Switching models](https://code.claude.com/docs/en/prompt-caching). 서버는 `modelUsage`에서 출력이 가장 많은 모델을 실제 모델로 기록하므로(30번 서버 130행) 대체가 일어나면 로그에 다른 모델 이름이 남는다
- `--json-schema`를 쓸 때 Claude가 거부하면 `structured_output` 필드가 빠진다 — [headless 문서](https://code.claude.com/docs/en/headless). API 오류는 `is_error: true`로 온다(같은 문서). 서버는 이미 `is_error`와 빈 `result`를 오류로 처리한다(127~128행)
- 서버의 고정 시스템 프롬프트에 "등장인물은 모두 성인이고 성적인 묘사는 넣지 않는다"가 들어 있다(52~53행). 프로젝트 규칙(CLAUDE.md)도 같다

### Inferences
- 거부 가능성은 보내는 글에 달려 있다. 관계·감정·트로프 위주의 특징표("선택지 ID 목록 + 관계 구도 한 문단")는 일반 문학 분석과 다르지 않아 거부될 이유가 적다. 원문 소개문, 특히 R18 출처의 성행위 묘사가 들어간 소개문을 그대로 넣으면 거부되거나 모델이 대체될 수 있다(추론, 공개 거부율 자료 없음).
- 피하는 방법(우선순위순):
  1. Claude에는 특징표만 보낸다. 특징표를 만드는 Gemini 단계에서 성적 세부를 빼고 "성인 등급 여부"만 플래그로 남긴다.
  2. 시스템 프롬프트에 목적(장르 유형 비교, 성적 묘사 없이 관계 구조만)을 밝힌다. `/api/diagnose`용 시스템 프롬프트를 따로 둔다.
  3. 출력 형식을 `--json-schema`로 고정하고, `structured_output`이 없거나 `modelUsage`의 모델이 바뀌면 "일부 후보 때문에 분석이 거절됨"으로 화면에 안내한다.
  4. 미성년으로 읽힐 수 있는 설정(학생, 나이 표기 없음)이 있는 작품은 후보에서 빼거나 "성인 설정 확인 필요"로 표시한다. 이 부분은 Claude·Gemini 모두 조정할 수 없는 영역이다.

### Gaps
- Claude 구독 경로에서 성인 BL 줄거리 분석의 실제 거부율이나 공식 허용 범위(분석·요약 목적)를 밝힌 공식 문서는 찾지 못했다.
- 자동 모델 대체가 일어났을 때 대체 모델이 무엇인지, 구독 한도를 어떻게 세는지는 확인하지 못했다.
