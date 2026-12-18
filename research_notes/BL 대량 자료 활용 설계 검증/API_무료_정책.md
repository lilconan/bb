# 임베딩 API 무료 등급·가격·한도·데이터 사용·내용 정책 검증 (확인일 2026-12-18)

전제: 약 10만~15만 건, 총 3천만~6천만 토큰(30M~60M)을 한 번 임베딩. 아래 모든 수치는 2026-12-18에 해당 URL에서 확인했다. API 호출이나 계정 생성은 하지 않았다.
참고: ai.google.dev 문서 주소는 현재 aistudio.google.com/docs/... 로 301 이동한다.

## 1. Gemini 임베딩: 모델, 무료 한도, 요청당 문서 수, 가격, 소요 일수

### Takeaway
2026-12 현재 모델은 `gemini-embedding-2`(멀티모달, 입력 8,192토큰)와 `gemini-embedding-001`(텍스트 전용, 입력 2,048토큰)이고 둘 다 표준 엔드포인트는 무료 등급이 있지만 Batch API는 무료가 아니다. 무료 등급의 분당·일일 한도는 공식 문서에 숫자로 없다(AI Studio 로그인 화면에서만 보임). 커뮤니티 글의 수치(100 RPM, 30K TPM, 1K RPD)를 쓰면 10만 건은 "토큰 한도로만 보면 1~2일, 요청 수가 문서 단위로 세어지면 100~150일"이라 결론이 갈린다.

### Cited Findings
- 모델: `gemini-embedding-2` 입력 한도 8,192토큰, 텍스트·이미지·영상·오디오·PDF 지원, 최신 업데이트 2026-04. `gemini-embedding-001` 입력 한도 2,048토큰, 텍스트 전용, 2025-06. "For text-only use cases, gemini-embedding-001 remains available." — [Gemini 임베딩 문서](https://aistudio.google.com/docs/embeddings) (2026-12-18 확인)
- 출력 차원 128~3072, 기본 3072, 권장 768/1536/3072 — [Gemini 임베딩 문서](https://aistudio.google.com/docs/embeddings)
- "The embedding spaces between gemini-embedding-001 and gemini-embedding-2 are incompatible", "you must re-embed all of your existing data" — [Gemini 임베딩 문서](https://aistudio.google.com/docs/embeddings)
- `gemini-embedding-2`는 한 요청에 여러 입력을 넣으면 하나로 합친 임베딩을 만든다. 따로 받으려면 입력마다 별도 `Content`로 감싸야 한다 — [Gemini 임베딩 문서](https://aistudio.google.com/docs/embeddings)
- `batchEmbedContents` 한 요청의 최대 문서 수는 문서에 적혀 있지 않다(예시는 2건). — [Gemini 임베딩 문서](https://aistudio.google.com/docs/embeddings)
- Batch API로 임베딩 가능, "50% of the default Embedding price" — [Gemini 임베딩 문서](https://aistudio.google.com/docs/embeddings)
- 가격(100만 토큰당, 텍스트 입력):
  - `gemini-embedding-2`: 무료 등급 "Free of charge", 유료 $0.20, 배치 $0.10(무료 등급 배치 "Not available") — [Gemini 가격표](https://aistudio.google.com/docs/pricing)
  - `gemini-embedding-001`: 무료 등급 "Free of charge", 유료 $0.15, 배치 $0.075(무료 등급 배치 "Not available") — [Gemini 가격표](https://aistudio.google.com/docs/pricing)
- 공식 한도 페이지는 모델별 무료 수치를 싣지 않고 "can be viewed in Google AI Studio"라고만 한다. 임베딩 Batch의 대기 토큰 한도는 Tier 1 50만, Tier 2 500만, Tier 3 1,000만이며 무료 등급 값은 없다. `batchEmbedContents`가 1요청으로 세어지는지 문서별로 세어지는지 적혀 있지 않다. — [Gemini 한도 문서](https://aistudio.google.com/docs/rate-limits)
- (비공식, 포럼 사용자 글) `gemini-embedding-001` 무료 한도 "TPM: 30k, RPM: 100, RPD: 1k". 글 자체가 공식 문서가 있느냐고 묻는 글이다. — [Google AI 개발자 포럼](https://discuss.ai.google.dev/t/gemini-embedding-free-tier-documentation/112553)
- (비공식, 다른 제품) Vertex AI는 요청당 입력 250개, 20,000토큰까지라고 적혀 있다는 검색 요약. Gemini API 무료 등급에 그대로 적용되는지는 모름. — [Vertex AI 할당량](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/quotas)
- 일일 한도(RPD)는 태평양 시간 자정에 초기화된다(검색 요약) — [Gemini 한도 문서](https://ai.google.dev/gemini-api/docs/rate-limits.md.txt)

### Inferences
- 비공식 수치(30K TPM, 100 RPM, 1K RPD)로 계산하면:
  - 토큰 한도만 따지면 30K × 1,440분 = 하루 최대 약 4,320만 토큰. 30M은 약 17시간, 60M은 약 33시간(1.5일). 이 경우는 한 요청에 수십~100건을 담고 그 요청이 1건으로 세어져야 가능하다(1,000요청 × 100건 = 하루 10만 건).
  - 문서 한 건이 요청 1건으로 세어지면 하루 1,000건이라 10만 건은 100일, 15만 건은 150일.
  - 어느 쪽인지 공식 문서에 없으므로 0단계에서 작은 표본으로 AI Studio 사용량 화면을 보고 확인해야 한다.
- `gemini-embedding-001`은 입력 2,048토큰 제한이라 긴 줄거리는 잘린다. 줄거리 평균이 300~600토큰(3천만~6천만 ÷ 10만~15만)이면 대부분 문제없다.
- 유료로 하면(30M~60M 토큰): `001` 표준 $4.5~9, 배치 $2.25~4.5 / `2` 표준 $6~12, 배치 $3~6. 계산은 가격표 단가 × 토큰 수.
- 이미 도는 유튜브 분석(`13_gemini_batch.py`)과 같은 키·프로젝트를 쓰면 한도가 모델별인지 프로젝트 공유인지에 따라 경쟁할 수 있다(문서 미확인).

### Gaps
- 무료 등급 임베딩 RPM/TPM/RPD 공식 수치: 공식 페이지는 AI Studio 화면(로그인 필요)으로 넘긴다. 확인 불가.
- `batchEmbedContents` 요청당 최대 문서 수와 요청 계산 방식: 공식 문서에 없음. 확인 불가.

## 2. Gemini 무료/유료 등급의 데이터 사용

### Takeaway
무료 등급 입력은 Google 제품 개선에 쓰이고 사람 검토자가 볼 수 있다. 유료 등급은 제품 개선에 쓰지 않고 위반 감지용으로만 일정 기간 기록한다. 약관은 무료 등급에 민감한 정보를 보내지 말라고 하고, 18세 이상만 쓸 수 있다.

### Cited Findings
- 가격표의 "Used to improve our products" 행: 두 임베딩 모델 모두 무료 "Yes", 유료 "No" — [Gemini 가격표](https://aistudio.google.com/docs/pricing)
- 무료 서비스: "Google uses the content you submit to the Services and any generated responses to provide, improve, and develop" ... "human reviewers may read, annotate, and process your API input and output"(계정·키·프로젝트와 분리한 뒤) — [Gemini API 추가 약관](https://aistudio.google.com/docs/terms) (시행일 2026-03-23)
- 유료 서비스: "Google doesn't use your prompts ... or responses to improve our products", "Google logs prompts and responses for a limited period of time, solely for detecting and preventing violations" — [Gemini API 추가 약관](https://aistudio.google.com/docs/terms)
- "Do not submit sensitive, confidential, or personal information to the Unpaid Services." / "You must be 18 years of age or older to use the APIs." / "you must comply with our Prohibited Use Policy" — [Gemini API 추가 약관](https://aistudio.google.com/docs/terms)

### Inferences
- 수집한 남의 줄거리와 사용자의 원고를 무료 등급에 보내면 Google 사람 검토자가 읽을 수 있다. 사용자 원고는 무료 등급에 보내지 말라는 계획서 권고는 약관과 맞다.

### Gaps
- 무료 등급 데이터 보관 기간: 일반 보관 기간은 약관에 적혀 있지 않다(검색 그라운딩만 30일 명시).

## 3. Voyage AI: 무료 토큰, 무료 상태 속도, 다국어 모델, 단가, 데이터 정책

### Takeaway
"계정당 2억 토큰 무료"는 맞다. 다만 현행 voyage-4 계열(4-large, 4, 4-lite, context-4, code-4)에만 모델별로 주고, 다시 채워지지 않으며, Batch API에는 쓰이지 않는다. 결제 수단이 없으면 3 RPM·10K TPM이라는 문구가 MongoDB(Voyage 운영사) 문서에 있다고 검색에 나오지만 원문을 직접 열지 못했고, 다른 MongoDB 페이지는 2K TPM이라 서로 다르다. 학습 사용을 끄려면(opt-out) 결제 수단이 있어야 한다.

### Cited Findings
- 무료 토큰: 2억 토큰 — `voyage-4-large`, `voyage-4`, `voyage-4-lite`, `voyage-context-4`, `voyage-code-4` / 5천만 — `voyage-finance-2`, `voyage-law-2` / 구형(`voyage-3.5`, `voyage-3.5-lite`, `voyage-multilingual-2` 등)은 "we do not offer free tokens for them" — [Voyage 가격](https://docs.voyageai.com/docs/pricing) (페이지 갱신 2026-11-25)
- 단가(100만 토큰당): `voyage-4-large` $0.12, `voyage-4` $0.06, `voyage-4-lite` $0.02, `voyage-multilingual-2` $0.12, `voyage-3.5` $0.06, `voyage-3.5-lite` $0.02 — [Voyage 가격](https://docs.voyageai.com/docs/pricing)
- Batch API: 12시간 완료 창, "33% discount", 무료 토큰은 배치에 적용되지 않음 — [Voyage 가격](https://docs.voyageai.com/docs/pricing); 같은 내용 "Batch API tokens ... do not deduct from your free token balance", 무료 토큰은 "do not refresh"(검색 요약) — [MongoDB Voyage 결제 문서](https://www.mongodb.com/docs/voyageai/management/billing.md)
- Tier 1은 결제 수단 등록 필요. Tier 1 한도: `voyage-4-lite` 16M TPM / 2,000 RPM, `voyage-4` 8M TPM / 2,000 RPM, `voyage-4-large` 3M TPM / 2,000 RPM — [Voyage 한도](https://docs.voyageai.com/docs/rate-limits) (갱신 2026-08-26); 같은 표 — [MongoDB Voyage 한도](https://www.mongodb.com/docs/voyageai/management/rate-limits/)
- 결제 수단 없는 조직은 "Free Tier", 결제 수단을 넣으면 Tier 1 — [MongoDB Voyage 결제](https://www.mongodb.com/docs/voyageai/management/billing/). 이 페이지에는 Free Tier의 RPM/TPM 숫자가 없다.
- (검색 요약, 원문 미열람) 결제 수단 없을 때 "3 RPM and 10K TPM" — [MongoDB Voyage API 개요](https://mongodb.com/docs/voyageai/api-reference/overview/); 다른 MongoDB 페이지는 M0 클러스터 결제 수단 없음에서 voyage-4 계열 3 RPM, 2,000 TPM — [MongoDB 자동 임베딩 모델](https://www.mongodb.com/docs/vector-search/crud-embeddings/automated-embedding/models/). 서로 다르다.
- 요청당 입력 최대 1,000개, 요청당 총 토큰 `voyage-4-lite` 1M, `voyage-4` 320K, `voyage-4-large` 120K — [Voyage 임베딩 API 레퍼런스](https://docs.voyageai.com/reference/embeddings-api)
- `voyage-4` 문맥 길이 32,000토큰, 차원 1024(기본)/256/512/2048, "multilingual retrieval"에 최적화 — [Voyage 텍스트 임베딩](https://docs.voyageai.com/embeddings/)(검색 요약); Azure 카탈로그는 27개 언어 지원이라고 적음(목록 미확인) — [Azure 카탈로그](https://ai.azure.com/catalog/models/voyage-4-embedding-model)
- 데이터: 고객은 Voyage가 데이터를 저장·학습에 쓰는 것을 끌 수 있고(끄면 보관 0일), "To opt out, you must have a payment method on file and be an organization Admin." 다시 켜려면 legal@voyageai.com 문의 — [Voyage FAQ](https://docs.voyageai.com/docs/faq) (갱신 2026-12-10)

### Inferences
- 무료 상태(3 RPM, 10K TPM 가정): 한 요청에 1,000건까지 담을 수 있어 TPM이 병목. 30M 토큰 ÷ 10K = 3,000분 ≈ 50시간(약 2.1일), 60M은 약 4.2일 연속 실행. 2K TPM이 맞다면 5배(약 10~21일).
- 결제 수단만 등록하면(돈은 나가지 않음) Tier 1이 되고 `voyage-4-lite` 16M TPM 기준 60M 토큰이 수 분, 동시에 학습 사용 opt-out이 가능하다. 2억 무료 토큰이 30M~60M을 모두 덮으므로 비용 0원.
- 무료 토큰은 모델별이라 `voyage-4-lite`와 `voyage-4`로 각각 시험해 볼 여유도 있다(각 2억). 단, 표준 엔드포인트로 보내야 하며 Batch로 보내면 무료 토큰이 차감되지 않고 과금된다.
- 기본값(opt-in) 상태로 무료 사용하면 보낸 줄거리가 학습에 쓰일 수 있다.

### Gaps
- 결제 수단 없을 때의 정확한 한도: 공식 원문 확인 불가(검색 요약만, 두 값 충돌).
- voyage-4 지원 언어 목록에 일본어·중국어가 명시되는지: 확인 불가.
- 결제 수단 등록이 "계정 생성·결제 수단 입력"이라 사용자가 직접 해야 하는 일임.

## 4. OpenAI text-embedding-3 단가와 무료 등급

### Takeaway
`text-embedding-3-small` $0.02, `-large` $0.13(100만 토큰당). 임베딩 무료 등급은 가격표에 없다.

### Cited Findings
- text-embedding-3-small $0.02, text-embedding-3-large $0.13, text-embedding-ada-002 $0.10 (100만 입력 토큰당) — [OpenAI 가격](https://developers.openai.com/api/docs/pricing) (2026-12-18 확인)
- 가격표에서 무료로 표시된 것은 omni-moderation-latest와 파일 검색·ChatKit 저장 1GB뿐, 임베딩 무료 등급 없음 — [OpenAI 가격](https://developers.openai.com/api/docs/pricing)

### Inferences
- 30M~60M 토큰: small $0.6~1.2, large $3.9~7.8. 유료 중에서는 Voyage `voyage-4-lite`(무료 토큰 소진 후에도 $0.02)와 함께 가장 싸다.

### Gaps
- 임베딩 Batch 단가: 가격표 추출본에 없음(일반적으로 50% 할인이라 알려져 있으나 이번에 확인하지 못함).

## 5. 성인 내용 줄거리를 임베딩 API에 보내도 되는가, 안전 필터로 거부되는가

### Takeaway
세 회사 정책 모두 "미성년자 성적 내용"은 명확히 금지하지만, 성인 간 성적 묘사가 있는 소설 줄거리를 분석(임베딩) 목적으로 보내는 것을 명시적으로 금지하는 문구는 찾지 못했다. Google 정책은 음란물 목적의 성적 콘텐츠 "생성·배포"를 겨냥하고 예술 목적 예외를 둔다. 임베딩 엔드포인트에 안전 필터가 걸려 거부되는지는 공식 문서로 확인되지 않는다.

### Cited Findings
- Google 생성형 AI 금지 사용 정책 3.4: "Sexually explicit content -- for example, content created for the purpose of pornography or sexual gratification."(3절 머리말 "Do not engage in sexually explicit, violent, hateful, or harmful activities"). 예외: "We may make exceptions to these policies based on educational, documentary, scientific, or artistic considerations" — [Google 금지 사용 정책](https://policies.google.com/terms/generative-ai/use-policy) (최종 수정 2024-12-17)
- Gemini API 약관은 금지 사용 정책 준수와 18세 이상을 요구 — [Gemini API 추가 약관](https://aistudio.google.com/docs/terms)
- Gemini 생성 모델의 안전 설정에서 "Sexually explicit"는 조절 가능한 범주이고, CSAM 등은 조절 불가한 `PROHIBITED_CONTENT`로 막힌다(검색 요약, 생성 모델 대상이며 embedContent 문서 아님) — [Gemini 안전 설정](https://ai.google.dev/gemini-api/docs/safety-settings.md.txt)
- OpenAI 이용 정책(시행 2026-12-17): 금지 — "sexual violence or non-consensual intimate content", "the sexual abuse, exploitation, or sexualisation of anyone under 18", CSAM 등. 합의한 성인 간 성적 내용이나 성인 소설 처리는 언급하지 않음 — [OpenAI 이용 정책](https://openai.com/policies/usage-policies/)
- Voyage 이용 약관·허용 사용 정책: 검색과 직접 접속(voyageai.com/terms-of-service 404)으로 원문을 찾지 못함. FAQ에는 내용 제한 언급 없음 — [Voyage FAQ](https://docs.voyageai.com/docs/faq)

### Inferences
- 줄거리 임베딩은 성적 콘텐츠를 "만들거나 퍼뜨리는" 일이 아니라 분류·검색용 분석이라, Google·OpenAI 정책 문구상 금지 행위에 직접 해당하지 않는다고 읽힌다(제 해석, 법률 검토 아님). 미성년 관련은 이미 뺐으므로 명시 금지 항목은 피한다.
- 다만 Google 무료 등급은 사람 검토자가 입력을 볼 수 있고 "민감한 정보를 보내지 말라"는 문구가 있어, 정책 위반은 아니더라도 무료 등급에 성인 자료를 대량으로 보내는 것은 피하는 편이 안전하다.
- 임베딩 엔드포인트가 성인 내용을 거부하는지는 실제 표본(성인 등급 줄거리 몇 건)을 보내 봐야 안다. 0단계 측정에 넣을 일이다.

### Gaps
- Gemini `embedContent`/`batchEmbedContents`에 안전 필터가 적용되는지, 거부 시 어떤 오류인지: 공식 문서 없음.
- OpenAI·Voyage 임베딩 엔드포인트의 입력 검열 여부: 공식 문서 없음.
- Voyage 약관 원문: 찾지 못함.

## 6. 계획서 주장 판정표와 결론

### Takeaway
계획서의 Gemini 관련 사실 주장은 확인한 범위에서 모두 맞다. 무료만으로 10만~15만 건을 한 번 임베딩하는 가장 현실적인 경로는 Voyage `voyage-4-lite`(또는 `voyage-4`)의 2억 무료 토큰이며, 결제 수단을 등록해 Tier 1 속도와 학습 opt-out을 켜면 비용 0원, 수 분~수십 분이면 끝난다. 결제 수단 없이도 3 RPM·10K TPM이 맞다면 2~4일이면 되지만 이 경우 데이터가 학습에 쓰일 수 있다.

### Cited Findings (판정)
| 계획서 주장 | 판정 | 근거 |
|---|---|---|
| Gemini 무료 등급 입출력은 제품 개선에 쓰일 수 있다고 가격표에 적혀 있다 | 맞음 | [가격표](https://aistudio.google.com/docs/pricing), [약관](https://aistudio.google.com/docs/terms) |
| (Gemini) 배치에는 무료 등급이 없다 | 맞음(임베딩 배치 무료 "Not available") | [가격표](https://aistudio.google.com/docs/pricing) |
| 임베딩 모델이 다르면 벡터 공간이 호환되지 않아 전부 다시 만들어야 한다 | 맞음 | [임베딩 문서](https://aistudio.google.com/docs/embeddings) |
| 무료 등급의 분당·일일 요청 한도는 확인하지 못했다 | 맞음(공식 문서에 여전히 숫자 없음, 포럼 값만 있음) | [한도 문서](https://aistudio.google.com/docs/rate-limits), [포럼](https://discuss.ai.google.dev/t/gemini-embedding-free-tier-documentation/112553) |
| 3단계 임베딩: API는 약 $0~4(4.9만 건) | 대체로 맞음. 4.9만 건이 약 15M~30M 토큰이면 Gemini 001 유료 $2.3~4.5, Voyage·OpenAI small은 $0~0.6. 10만~15만 건(30M~60M)으로 늘면 Gemini 001 표준 $4.5~9로 상한을 넘는다 | 가격표 단가 × 토큰 수(토큰 수는 가정) |
| 성인 내용 정책 위험은 확인하지 못했다 | 이번에 일부 확인: 명시적 금지 문구는 없음(Google·OpenAI), 임베딩 필터 여부와 Voyage 약관은 확인 불가 | 5절 |
| Gemini 3.8 Flash 가격 2027-01-01부터 두 배, 3.5 Flash-Lite 배치로 $1.4 | 확인 불가(이번 범위 밖). 가격표에 "through December 31, 2026" 조건부 가격과 2027-01-12 캐싱 변경 문구가 있음은 확인 | [가격표](https://aistudio.google.com/docs/pricing) |

### 비용 요약 (30M~60M 토큰, 2026-12-18 가격)
| 경로 | 비용 | 속도·조건 |
|---|---|---|
| Voyage `voyage-4-lite`/`voyage-4` 무료 토큰(표준 엔드포인트) | $0 (2억 토큰 안) | 결제 수단 등록 시 Tier 1(8M~16M TPM), opt-out 가능 |
| Voyage 결제 수단 없이 | $0 | 3 RPM·10K TPM(미확인)이면 약 2~4일, 학습 opt-out 불가 |
| Gemini `gemini-embedding-001` 무료 | $0 | 한도 계산 방식에 따라 1.5일~150일, 데이터 제품 개선·사람 검토 대상 |
| Gemini `001` 유료 / 배치 | $4.5~9 / $2.25~4.5 | 데이터 개선 미사용 |
| Gemini `2` 유료 / 배치 | $6~12 / $3~6 | 〃 |
| OpenAI small / large | $0.6~1.2 / $3.9~7.8 | 무료 등급 없음 |
| Voyage 무료 소진 후 `4-lite` / `4` | $0.6~1.2 / $1.8~3.6 | 배치는 33% 할인, 무료 토큰 미적용 |

### Inferences
- 권장 경로: Voyage 계정(사용자가 직접 생성) → 결제 수단 등록 → 학습 opt-out → `voyage-4-lite`로 표준 엔드포인트 호출(배치 아님). 비용 0원. 단 일본어·중국어 성능은 0단계 Recall@10 측정으로 확인해야 한다(공식 언어 목록 미확인).
- Gemini 무료는 한도 계산 방식이 불명확하고 무료 등급 데이터가 사람 검토 대상이라 성인 자료 대량 전송에는 맞지 않는다. 유료로 가도 $10 안팎이라 비용보다 정책·데이터 문제가 결정 요인이다.
- 계획서의 "로컬 임베딩 기본" 권고와 비교하면, Voyage 무료 경로가 비용 0원·외부 전송 학습 opt-out까지 되므로 로컬이 느릴 때의 현실적 대안이다. 외부 전송 자체를 피하려면 여전히 로컬뿐이다.

### Gaps
- Voyage 결제 수단 없는 한도 원문, Voyage 언어 목록과 약관, Gemini 무료 임베딩 한도와 배치 요청 계산 방식, 각 임베딩 엔드포인트의 성인 내용 거부 여부는 공식 문서로 확인하지 못했다.
