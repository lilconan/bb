# 유튜브 경쟁 채널(AI BL 스토리 영상) 자료 수집 방법

- 조사 기준일: 2026-12-13. 한도와 요금은 이 날짜에 공식 문서를 직접 열어 확인한 값이다.
- 수집 대상 언어: 한국어로 한정하지 않는다(조사 도중 조건 변경). 영어·일본어·중국어·태국어·스페인어 등 모든 언어의 AI BL 채널이 대상이다.
- 표기: "검색 결과 수준"은 원문을 열지 못하고 검색 요약으로만 본 내용이다. "미검증 후보"는 근거 없이 장르 용어로 조합한 것이다.
- 이름 변경 두 가지를 먼저 알아 둔다.
  - 유튜브 영상 아래의 제미나이 버튼은 공식 이름이 "시청하면서 YouTube에 물어보기(Ask YouTube)"다.
  - NotebookLM은 Google 고객센터에서 "Gemini Notebook"으로 표기된다(주소도 support.google.com/gemininotebook).

## 1. 유튜브 영상 페이지의 제미나이 "질문하기(Ask YouTube)" 버튼은 한국에서, 한국어로, 무료 계정으로 쓸 수 있는가? 조건, 횟수 제한, 참조 범위, 자동 호출 방법은?

### Takeaway
공식 고객센터 기준으로 대한민국과 한국어가 지원 목록에 들어 있고, 프리미엄 가입 조건은 적혀 있지 않다. 다만 "일부 동영상"에만 버튼이 뜨고, Shorts는 아직 "곧 지원"이며, 스크립트로 호출하는 공식 방법은 찾지 못했다. 손으로 한 편씩 묻는 용도로만 쓸 수 있다.

### Cited Findings
- 기능의 한국어 공식 이름은 "시청하면서 YouTube에 물어보기"다. 로그인한 사용자이고, 지원 언어·국가에서 최소 연령(만 13세 이상 또는 거주 국가의 적정 연령)을 충족하면 쓸 수 있다. — [YouTube 고객센터(한국어)](https://support.google.com/youtube/answer/14110396?hl=ko)
- 지원 언어 목록에 한국어가, 지원 국가 목록에 대한민국이 들어 있다. 일본어, 영어, 중국어(간체·번체), 태국어, 스페인어, 베트남어도 목록에 있다. — [YouTube 고객센터(한국어)](https://support.google.com/youtube/answer/14110396?hl=ko); [YouTube Help(영어)](https://support.google.com/youtube/answer/14110396?hl=en)
- 고객센터 페이지에는 YouTube Premium 가입 조건이 적혀 있지 않다. — [YouTube Help(영어)](https://support.google.com/youtube/answer/14110396?hl=en)
- 보호자 감독 어린이 계정과 YouTube Kids 앱에서는 쓸 수 없다. — [YouTube Help(영어)](https://support.google.com/youtube/answer/14110396?hl=en)
- 지원 기기는 Android, iOS, 컴퓨터 웹브라우저, 스마트 TV·게임 콘솔이다. — [YouTube 고객센터(한국어)](https://support.google.com/youtube/answer/14110396?hl=ko)
- 버튼은 "일부 동영상과 라이브 스트림"의 보기 페이지에만 표시된다. 어떤 영상이 해당하는지는 적혀 있지 않다. — [YouTube 고객센터(한국어)](https://support.google.com/youtube/answer/14110396?hl=ko)
- 사용 절차: 영상 아래의 Ask YouTube 아이콘을 누르고, 추천 프롬프트를 고르거나 질문을 직접 입력한다. — [YouTube Help(영어)](https://support.google.com/youtube/answer/14110396?hl=en)
- 답변의 근거에 대해 고객센터는 대규모 언어 모델이 "YouTube와 웹의 정보를 활용합니다"라고만 적는다. 자막만 읽는지, 화면과 음성까지 보는지는 적혀 있지 않다. — [YouTube 고객센터(한국어)](https://support.google.com/youtube/answer/14110396?hl=ko)
- Google은 2026-09-01에 "agentic video understanding"이 보기 페이지의 Ask YouTube에 "앞으로 몇 달 안에" 적용된다고 발표했다. 이 방식은 구간마다 화면·음성·스크립트 중 무엇을 볼지 모델이 고른다. 적용 날짜, 지역, 언어는 공개되지 않았다. — [Search Engine Journal, 2026-09-02](https://searchenginejournal.com/google-video-understanding-ask-youtube/588123)
- Shorts와 라이브 스트림을 보면서 Ask YouTube를 쓰는 기능은 2026-10-12 YouTube 공식 블로그에서 "곧(soon)" 제공된다고 했다. 날짜는 없다. — [YouTube Blog, 2026-10-12](https://blog.youtube/news-and-events/ask-youtube-web-mobile-tv/)
- 하루 질문 횟수 제한은 고객센터 페이지에 적혀 있지 않다. — [YouTube Help(영어)](https://support.google.com/youtube/answer/14110396?hl=en)
- Google 계정에 연결된 대화는 45일 뒤 자동 삭제된다. 사람 검토자가 대화를 읽을 수 있고, 계정과 분리해 검토한 대화는 최대 3년 보관된다. — [YouTube Help(영어)](https://support.google.com/youtube/answer/14110396?hl=en)
- 이 기능은 Gemini 앱과 "다른 기능, 다른 경험"이며 답변이 서로 다를 수 있다. — [YouTube Help(영어)](https://support.google.com/youtube/answer/14110396?hl=en)
- 출처 간 충돌: 2025년 말~2026년 초 보도는 "미국의 만 18세 이상 프리미엄 회원, 영어"로 한정된다고 전했다. 한국어 기사 가운데에도 한국 출시 일정이 미공개라고 쓴 것이 있다. 이 기사들은 검색창의 "Ask YouTube(유튜브에 물어보기)" 대화형 검색을 다루거나 시점이 이르다. — [디지털 인사이트(ditoday)](https://ditoday.com/?p=154760); 현재 고객센터와 다름 [YouTube 고객센터(한국어)](https://support.google.com/youtube/answer/14110396?hl=ko)
- 검색창의 "Ask YouTube"(대화형 검색)는 2026-10-12 기준 미국 시청자에게 웹·모바일·TV로 제공된다. 보기 페이지 버튼과 다른 기능이다. — [YouTube Blog, 2026-10-12](https://blog.youtube/news-and-events/ask-youtube-web-mobile-tv/)
- 2026년 11월에 작성된 한국어 정리 글도 고객센터 목록에 한국어와 대한민국이 있다고 확인했다. — [braindetox.kr, 2026-11-23](https://braindetox.kr/en/posts/ai_youtube_video_summary_official.html)

### Inferences
- 한국 무료 계정에서도 버튼이 뜨는 영상이라면 "줄거리 요약", "등장 캐릭터", "세계관" 질문을 한국어로 할 수 있다고 본다. 근거는 고객센터의 지원 목록과 프리미엄 조건 부재다. 실제 계정에서 버튼이 뜨는지는 사용자가 경쟁 영상 몇 편에서 직접 확인해야 한다.
- AI BL 영상은 1~3분짜리 Shorts가 많다(8번 항목 아래 6번 참고). Shorts 지원이 아직 "곧"이므로, 경쟁 영상의 상당수에서 이 버튼을 쓰지 못할 가능성이 높다.
- 내레이션 없이 음악과 화면 자막만 있는 영상은 답변 품질이 낮을 수 있다. agentic video understanding이 적용되기 전이라면 스크립트(자막) 의존도가 높다고 추정한다. 공식 확인은 없다.
- 대화가 45일 뒤 삭제되므로 답변은 받는 즉시 복사해 두어야 한다.
- 자동 호출: YouTube Data API v3의 메서드 목록(할당량 표)에 이 기능에 해당하는 엔드포인트가 없고, 서비스 약관이 자동화 수단 접근을 금지한다(8번). 따라서 스크립트로 버튼을 반복 호출하는 공식 방법은 없다고 판단한다. 같은 결과를 대량으로 얻는 공식 경로는 2번의 Gemini API다.

### Gaps
- 버튼이 표시되는 "일부 동영상"의 기준(길이, 자막 유무, 카테고리, 연령 제한 여부)은 공개되지 않았다.
- 하루 질문 횟수 제한의 유무와 수치는 공식 문서에서 찾지 못했다.
- 한국 계정에서 실제로 버튼이 보인다는 2026년 하반기 사용자 보고나 한국 출시 보도는 찾지 못했다. 고객센터 목록이 유일한 근거다.
- 외국어(일본어·중국어·태국어 등) 영상에 한국어로 물었을 때의 동작은 확인하지 못했다.

## 2. Gemini API(와 Google AI Studio)는 유튜브 URL을 입력으로 받는가? 지원 모델, 무료 한도, 영상 길이, 공개 영상 조건, 요청당 영상 수, 토큰 과금, 하루 처리 가능 건수는?

### Takeaway
Gemini API는 유튜브 URL을 그대로 영상 입력으로 받으며(미리보기 기능), 화면(초당 1프레임)과 음성을 함께 읽는다. 무료 등급은 하루 유튜브 영상 8시간까지여서 4분 영상 기준 약 120편이 상한이고, 모델별 하루 요청 수(RPD)는 공식 문서에 수치가 없어 AI Studio의 프로젝트별 화면에서 확인해야 한다.

### Cited Findings
- 공식 문서 주소가 바뀌었다. ai.google.dev/gemini-api/docs/video-understanding은 aistudio.google.com/docs/video-understanding으로 301 이동한다. — [Gemini API 영상 이해 문서](https://aistudio.google.com/docs/video-understanding)
- 문서 원문: "Preview: The YouTube URL feature is in preview and is available at no charge." 이어서 요금과 한도가 바뀔 수 있다고 적는다. — [Gemini API 영상 이해 문서](https://aistudio.google.com/docs/video-understanding)
- 무료 등급 한도: "For the free tier, you can't upload more than 8 hours of YouTube video per day." 유료 등급은 영상 길이 기준 한도가 없다. — [Gemini API 영상 이해 문서](https://aistudio.google.com/docs/video-understanding)
- 요청당 영상 수: Gemini 2.5 이후 모델은 요청 한 건에 최대 10개, 2.5 이전 모델은 1개다. — [Gemini API 영상 이해 문서](https://aistudio.google.com/docs/video-understanding)
- 공개 영상만 가능하다: "You can only upload public videos (not private or unlisted videos)." — [Gemini API 영상 이해 문서](https://aistudio.google.com/docs/video-understanding)
- 지원 모델: 문서는 "All Gemini models can process video data."라고 적고, 예제 코드는 `gemini-4-hydrogen`을 쓴다. 유튜브 URL 전용 모델 목록은 따로 없다. — [Gemini API 영상 이해 문서](https://aistudio.google.com/docs/video-understanding)
- 처리 방식: 기본은 정적 처리로 초당 1프레임을 뽑고, 음성과 화면을 모두 처리한다. 프레임당 토큰은 저해상도 66개, 그 외 258개이고 음성은 초당 32토큰이다. 합쳐서 기본(저해상도) 약 100토큰/초, 고해상도 약 300토큰/초다. — [Gemini API 영상 이해 문서](https://aistudio.google.com/docs/video-understanding)
- 길이 한도: 컨텍스트 1M 모델은 기본(저해상도)으로 최대 3시간, 고해상도로 최대 1시간 영상을 처리한다. — [Gemini API 영상 이해 문서](https://aistudio.google.com/docs/video-understanding)
- 해상도를 높이면 "작은 글자를 읽거나 작은 세부를 식별하는" 능력이 좋아진다고 적혀 있다. 1 FPS 샘플링 때문에 빠른 동작 장면은 세부가 빠질 수 있다. — [Gemini API 영상 이해 문서](https://aistudio.google.com/docs/video-understanding)
- agentic 처리(선택 사항): 영상 파트에 `"processing": "agentic"`을 지정한다. 지원 모델은 Gemini 4 Carbon·Argon·Neon·Hydrogen, 3.8 Flash, 3.6 Flash, 3.5 Flash Lite다. 긴 영상에서 토큰을 최대 88% 줄이지만, 5분 미만 클립이나 전체 요약형 질문에서는 응답 시작이 느려지고 토큰이 늘 수 있다. 문서는 짧은 클립과 전체 요약에는 정적 처리를 권한다. — [Gemini API 영상 이해 문서](https://aistudio.google.com/docs/video-understanding)
- 타임스탬프는 `MM:SS` 형식으로 지정하고, 프롬프트 텍스트는 영상 파트 뒤에 두라고 권한다. — [Gemini API 영상 이해 문서](https://aistudio.google.com/docs/video-understanding)
- 공식 예제(Python, 그대로 옮김):
  ```python
  from google import genai
  client = genai.Client()
  interaction = client.interactions.create(
      model='gemini-4-hydrogen',
      input=[
          {"type": "text", "text": "Please summarize the video in 3 sentences."},
          {"type": "video", "uri": "https://www.youtube.com/watch?v=9hE5-98ZeCg"}
      ]
  )
  print(interaction.output_text)
  ```
  JavaScript, Java, Go, REST, CLI(`gemini-api analyze ... -i "<youtube url>"`) 예제도 있다. — [Gemini API 영상 이해 문서](https://aistudio.google.com/docs/video-understanding)
- 무료 등급이 있는 모델(요금표 기준): `gemini-4-hydrogen`, `gemini-3.8-flash`, `gemini-3.6-flash`, `gemini-3.5-flash-lite`, `gemini-3.1-flash-lite`, `gemini-3-flash-preview`, `gemini-2.5-flash-lite`. `gemini-4-carbon`, `gemini-4-neon`, `gemini-3.1-pro-preview`는 무료 등급이 없다. — [Gemini API 요금 문서](https://aistudio.google.com/docs/pricing)
- 유료 입력 단가(100만 토큰당, 텍스트·이미지·영상): `gemini-4-hydrogen` 1.50달러, `gemini-3.8-flash`와 `gemini-3.6-flash` 0.75달러(2026-12-31까지, 2027-01-01부터 1.50달러), `gemini-3.5-flash-lite` 0.30달러, `gemini-3.1-flash-lite` 0.25달러, `gemini-2.5-flash-lite` 0.10달러. 배치 요금은 절반이다. — [Gemini API 요금 문서](https://aistudio.google.com/docs/pricing)
- 무료 등급에서 보낸 데이터는 Google 제품 개선에 쓰인다(요금표의 해당 항목이 "Yes"). — [Gemini API 요금 문서](https://aistudio.google.com/docs/pricing)
- 요청 한도(RPM·TPM·RPD): 공식 한도 문서에는 일반 텍스트·멀티모달 모델의 수치가 없고, AI Studio에서 확인하라고 안내한다. 한도는 사용 등급에 따라 다르고 자동으로 바뀔 수 있다. — [Gemini API 한도 문서](https://aistudio.google.com/docs/rate-limits)
- 제3자 정리(2026-11-19 작성)도 Google이 `gemini-4-hydrogen`의 무료 하루 요청 수를 공개하지 않으며, 프로젝트별 한도는 aistudio.google.com/rate-limit에서만 확인된다고 적는다. 한도는 API 키가 아니라 프로젝트 단위다. — [ofox.ai, 2026-11-19](https://ofox.ai/blog/gemini-4-free-api-tier/)
- 하루 요청 수(RPD) 할당량은 태평양 시간 자정에 초기화된다(검색 결과 수준). — [Gemini API 한도 문서(구 주소)](https://ai.google.dev/gemini-api/docs/rate-limits)

### Inferences
- 하루 처리 건수(무료, 영상 길이 기준 상한): 8시간 = 480분이다. 4분 영상은 120편, 2분 영상은 240편, 30초 트레일러는 960편이다. 실제 건수는 이 값과 모델의 RPD 가운데 작은 쪽이다. RPD가 부족하면 요청 한 건에 영상 10개를 넣어 요청 수를 10분의 1로 줄일 수 있다. 다만 영상별 답변을 구분하도록 프롬프트를 짜야 하고 품질 저하 여부는 확인하지 못했다.
- 토큰 계산: 4분(240초) 영상은 기본 해상도에서 약 24,000토큰, 고해상도에서 약 72,000토큰이다. 화면 자막을 정확히 읽히려면 고해상도가 유리하다(문서의 "fine text" 언급 근거).
- 유료 전환 시 비용: 4분 영상 한 편의 입력이 `gemini-4-hydrogen`에서 약 0.036달러, `gemini-3.5-flash-lite`에서 약 0.007달러다. 출력 토큰은 별도다. 문서는 유튜브 URL 기능이 미리보기 동안 "at no charge"라고 적는데, 이것이 유료 등급의 영상 토큰까지 면제한다는 뜻인지는 문서만으로 판단할 수 없다.
- 반복 호출 설계: 4번의 YouTube Data API로 채널의 영상 URL 목록을 만들고, URL마다 같은 프롬프트("줄거리, 캐릭터, 세계관, 기승전결, 반전 지점을 JSON으로")를 보내는 방식이 공식 범위 안의 대량 수집 경로다. 사용자가 생각한 "질문하기" 버튼과 같은 질문을 프로그램으로 반복하는 셈이다.
- 내레이션이 없는 영상에 가장 적합하다. 초당 1프레임으로 화면을 읽으므로 화면 자막과 장면 묘사를 함께 얻을 수 있다(5번 참고).
- 외국어 영상: 음성과 화면을 모델이 직접 처리하므로 프롬프트에 "한국어로 답하라"고 지시하면 자동 번역 자막이 없어도 내용 요약을 받을 수 있다고 본다. 문서에 지원 언어 목록은 없다.
- Google AI Studio 화면에서 유튜브 링크를 붙여 넣어 같은 모델을 손으로 시험할 수 있다. API 키 없이 프롬프트를 다듬는 용도다. AI Studio 화면의 유튜브 입력 절차는 이번에 문서로 확인하지 못했다.

### Gaps
- 현재 모델(`gemini-4-hydrogen`, `gemini-3.8-flash` 등)의 무료 등급 RPM·TPM·RPD 수치. 공식 문서에 없고 로그인이 필요한 AI Studio 화면에서만 보인다.
- 유튜브 URL 입력에서 `youtube.com/shorts/…` 형식이 되는지. 문서 예제는 `watch?v=` 형식뿐이다.
- 유튜브 URL에 agentic 처리, 구간 자르기(start/end offset), 배치 API가 적용되는지 문서에 명시가 없다.
- 영상 입력과 구조화 출력(JSON 스키마)을 함께 쓰는 공식 예제는 영상 이해 문서에 없다. 구조화 출력 문서는 이번에 확인하지 않았다.
- 연령 제한 영상이 "공개 영상"으로 처리되는지 확인하지 못했다.
- Gemini API의 한국 제공 여부는 이번에 지역 목록 문서로 확인하지 않았다.
- 모델 이름(`gemini-4-hydrogen` 등)은 공식 문서 두 곳(영상 이해, 요금)을 요약 도구로 읽은 결과다. 호출 전에 AI Studio의 모델 목록에서 정확한 ID를 다시 확인해야 한다.

## 3. NotebookLM(현 Gemini Notebook)은 노트북 하나에 유튜브 URL을 몇 개까지 넣을 수 있는가? 무료와 유료 한도, 자막 없는 영상 가능 여부는? (Gemini 앱의 유튜브 기능 포함)

### Takeaway
요금제가 없는 계정은 노트북당 소스 50개(유튜브 URL 포함), 유료는 100·300·500·600개다. 자막이 있는 공개 영상의 텍스트 스크립트만 가져오므로, 자막이 없거나 말소리가 없는 영상은 소스로 넣을 수 없다. 음악과 화면 자막만 있는 AI BL 영상에는 맞지 않는다.

### Cited Findings
- 한도 표(공식): 노트북 수는 요금제 없음 100개, Plus 200개, Pro 500개, Ultra 500개다. 노트북당 소스 수(노트 제외)는 요금제 없음 50개, Plus 100개, Pro 300개, Ultra(20TB) 500개, Ultra(30TB) 600개다. 한도는 바뀔 수 있다고 적혀 있다. — [Gemini Notebook 업그레이드 안내](https://support.google.com/notebooklm/answer/16213268?hl=en)
- 유튜브 소스 조건: "Only public YouTube videos with captions, either user-uploaded or auto-generated, are supported." — [Gemini Notebook 소스 추가 안내](https://support.google.com/gemininotebook/answer/16215270?hl=en)
- 가져오는 내용: "Only the text transcript of the video is imported as a source." 화면은 포함되지 않는다. — [Gemini Notebook 소스 추가 안내](https://support.google.com/gemininotebook/answer/16215270?hl=en)
- "Videos without speech aren't supported." — [Gemini Notebook 소스 추가 안내](https://support.google.com/gemininotebook/answer/16215270?hl=en)
- 업로드한 지 72시간이 안 된 영상은 가져오지 못할 수 있다. — [Gemini Notebook 소스 추가 안내](https://support.google.com/gemininotebook/answer/16215270?hl=en)
- 가져오기 실패 사유: 링크 오류, 안전하지 않을 수 있는 영상, 자막 파일 없음, 지원하지 않는 영상 언어. — [Gemini Notebook 소스 추가 안내](https://support.google.com/gemininotebook/answer/16215270?hl=en)
- 영상 길이 제한은 없고, 자막 파일이 500,000단어를 넘으면 안 된다. 소스 하나는 최대 500,000단어 또는 업로드 파일 200MB다. — [Gemini Notebook 소스 추가 안내](https://support.google.com/gemininotebook/answer/16215270?hl=en)
- 영상이 삭제되거나 비공개가 되면 30일 안에 노트북에서 소스가 자동 삭제된다. — [Gemini Notebook 소스 추가 안내](https://support.google.com/gemininotebook/answer/16215270?hl=en)
- 웹 URL은 여러 개를 공백이나 줄바꿈으로 구분해 한 번에 넣을 수 있다고 적혀 있다. 유튜브 링크에도 적용되는지는 적혀 있지 않다. — [Gemini Notebook 소스 추가 안내](https://support.google.com/gemininotebook/answer/16215270?hl=en)
- 영상 파일(MP4 등)은 소스 유형 목록에 따로 없다. 오디오 파일(MP3, WAV 등)은 가능하지만 "말소리 없는 오디오는 지원하지 않는다." — [Gemini Notebook 소스 추가 안내](https://support.google.com/gemininotebook/answer/16215270?hl=en)
- 사용량 한도는 횟수가 아니라 연산량 기준이다. 5시간마다 할당량이 다시 채워지고 주간 한도가 따로 있다. 요금제별 배수는 AI Plus 2배, AI Pro 4배, AI Ultra는 AI Pro의 5배 또는 20배다. 채팅 횟수의 고정 수치는 공개되지 않았다. — [Gemini Notebook 사용량 한도 안내](https://support.google.com/gemininotebook/answer/17670842?hl=en)
- 한국어 정리 글(2026-11-23)은 Gemini Notebook 지원 국가에 대한민국이 있고 지원 언어가 80개 이상이라고 적었다. — [braindetox.kr](https://braindetox.kr/en/posts/ai_youtube_video_summary_official.html)
- Gemini 앱: 도움말 제목은 "Gemini 앱에서 YouTube 콘텐츠를 찾고 질문하기"다. 주제로 동영상·재생목록·채널을 찾고, 찾은 영상에 대해 "첫 번째 동영상을 요약해 줘."처럼 물을 수 있다. — [Gemini 앱 고객센터(한국어)](https://support.google.com/gemini/answer/16622858?hl=ko&co=GENIE.Platform%3DDesktop)
- Gemini 앱의 이 기능은 "활동 기록 보관"을 켜야 쓸 수 있고, Live 대화와 Google 메시지의 Gemini에서는 쓸 수 없다. 재생목록 저장이나 댓글 작성 같은 작업은 지원하지 않는다. — [Gemini 앱 고객센터(한국어)](https://support.google.com/gemini/answer/16622858?hl=ko&co=GENIE.Platform%3DDesktop)
- Gemini 앱에 영상 링크를 붙여 넣고 요약을 요청하는 방법은 제3자 안내 글에 나오며, 무료 모델에서도 된다고 적혀 있다(검색 결과 수준). — [Tom's Guide](https://www.tomsguide.com/how-to-use-google-gemini-to-summarize-a-youtube-video)

### Inferences
- 무료 계정으로 노트북 100개 × 소스 50개 = 최대 5,000개 유튜브 영상을 넣을 수 있다. 다만 자막이 있는 영상만 되므로 AI BL 채널에서는 내레이션이나 대사 음성이 있는 영상에만 쓸 수 있다.
- Gemini Notebook의 장점은 한 채널의 영상 여러 편을 한 노트북에 넣고 "이 채널이 반복해서 쓰는 설정은?"처럼 여러 영상에 걸친 질문을 할 수 있다는 점이다. 영상별 대량 추출에는 2번이 낫다.
- 자동화: 공식 문서에서 일반 사용자용 API를 확인하지 못했다. 웹 화면에서 손으로 넣는 방식이다.
- Gemini 앱은 손으로 URL을 붙여 묻는 용도로 쓸 수 있지만 반복 자동화 수단은 아니다. 대량 수집은 Gemini API로 하는 것이 맞다.

### Gaps
- Gemini 앱 도움말에는 영상 URL 붙여넣기, 자막 필요 여부, 사용 한도, 한국 지원 여부가 명시되어 있지 않다. 한국어 도움말이 존재한다는 것만 확인했다.
- Gemini Notebook에 유튜브 재생목록이나 Shorts URL을 넣을 수 있는지는 공식 문서에 없다.
- Gemini Notebook의 채팅 횟수 수치(예: 하루 몇 회)는 공개되지 않았다.
- 유튜브 영상의 "지원 언어" 목록(일본어·중국어·태국어 영상이 되는지)은 확인하지 못했다.

## 4. YouTube Data API v3 무료 할당량(하루 10,000 유닛)으로 채널의 영상 목록, 제목, 설명, 태그, 조회수, 좋아요 수, 댓글을 수집하려면 어떤 엔드포인트를 어떤 순서로 호출하며, 유닛 비용과 하루 수집량은?

### Takeaway
channels.list → playlistItems.list → videos.list → commentThreads.list 순서로 부르며 모두 호출당 1유닛이다. 메타데이터는 하루 수십만 편, 댓글은 이론상 하루 최대 100만 스레드까지 가능해서 할당량이 걸림돌이 되지 않는다. search.list는 별도 버킷으로 하루 100회다.

### Cited Findings
- 기본 할당량: 프로젝트당 하루 10,000유닛을 대부분의 엔드포인트가 함께 쓴다. 태평양 시간 자정에 초기화된다. — [YouTube Data API 할당량 비용](https://developers.google.com/youtube/v3/determine_quota_cost)
- 호출당 비용: channels.list 1, playlistItems.list 1, videos.list 1, commentThreads.list 1, comments.list 1, playlists.list 1, captions.list 50, captions.download 200. — [YouTube Data API 할당량 비용](https://developers.google.com/youtube/v3/determine_quota_cost)
- search.list와 videos.insert는 자체 할당량 버킷을 쓴다. 원문: "100 quota per day. Each call costs 1 quota." 즉 search.list는 하루 100회이며 10,000유닛 풀에서 빠지지 않는다. — [YouTube Data API 할당량 비용](https://developers.google.com/youtube/v3/determine_quota_cost)
- 다음 페이지를 요청할 때마다 같은 비용이 다시 든다. — [YouTube Data API 할당량 비용](https://developers.google.com/youtube/v3/determine_quota_cost)
- 1단계 channels.list: 필터는 `id`(쉼표로 최대 50개), `forHandle`(@핸들, @는 생략 가능), `forUsername` 중 하나를 쓴다. `part=contentDetails`를 요청하면 업로드 재생목록(`uploads`) ID가 들어 있다. `snippet`, `statistics`, `brandingSettings`, `topicDetails` 파트도 있다. — [channels.list](https://developers.google.com/youtube/v3/docs/channels/list)
- 2단계 playlistItems.list: `playlistId`에 업로드 재생목록 ID를 넣는다. `maxResults`는 0~50(기본 5), `pageToken`으로 다음 페이지를 받는다. 공개 재생목록은 OAuth 없이 API 키만으로 된다. — [playlistItems.list](https://developers.google.com/youtube/v3/docs/playlistItems/list)
- 3단계 videos.list: `id`에 영상 ID를 쉼표로 최대 50개 넣는다. 파트는 `snippet`, `contentDetails`, `statistics`, `status`, `topicDetails`, `localizations` 등이다. — [videos.list](https://developers.google.com/youtube/v3/docs/videos/list)
- 4단계 commentThreads.list: `videoId`(영상 한 편) 또는 `allThreadsRelatedToChannelId`(채널 전체 영상의 댓글)로 조회한다. `maxResults`는 1~100(기본 20), `order`는 `time`(기본) 또는 `relevance`, `searchTerms`로 특정 단어가 든 댓글만 받을 수 있고, `textFormat`은 `html`(기본) 또는 `plainText`다. 파트는 `id`, `snippet`, `replies`다. — [commentThreads.list](https://developers.google.com/youtube/v3/docs/commentThreads/list)
- search.list(채널 발굴용): 매개변수는 `q`, `type`, `channelId`, `order`(date, rating, viewCount, relevance, title, videoCount), `regionCode`, `relevanceLanguage`, `publishedAfter`, `videoDuration`(any, short, medium, long), `videoCaption`(any, closedCaption, none), `pageToken`이다. — [search.list](https://developers.google.com/youtube/v3/docs/search/list)
- 자막은 공식 API로 받을 수 없다. captions.download는 OAuth 범위(`youtube.force-ssl` 등)가 필요하고 "Calling this method requires permission to edit the video's captions."라고 적혀 있다. 남의 채널 영상에는 쓸 수 없다. — [captions.download](https://developers.google.com/youtube/v3/docs/captions/download)
- 저장 기간 제약: 승인 없이 받은(Non-Authorized) 통계 데이터는 30일 넘게 저장하면 안 되고, 30일이 지나면 삭제하거나 새로 받아야 한다. — [YouTube API Services Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- API 클라이언트 하나에 API 프로젝트는 정확히 하나만 만들어야 한다. — [YouTube API Services Developer Policies](https://developers.google.com/youtube/terms/developer-policies)

### Inferences
- 호출 순서와 비용 예시(영상 300편인 채널): channels.list 1회(1유닛) + playlistItems.list 6쪽(6유닛) + videos.list 6회(6유닛) = 13유닛이다. 영상마다 댓글 스레드가 200개라면 2쪽씩 600유닛이 더 든다. 채널 하나에 약 613유닛이므로 하루 약 16개 채널을 댓글까지 수집할 수 있다.
- 이론상 상한: 10,000유닛을 videos.list에만 쓰면 하루 50만 편의 메타데이터, commentThreads.list에만 쓰면 하루 100만 개의 댓글 스레드(쪽당 100개)다. 경쟁 채널 수십 곳 규모에서는 할당량이 남는다.
- 수집 가능한 항목(Video 리소스의 일반적인 필드, 이번 조회에서 필드 목록까지는 다시 확인하지 못함): `snippet`의 제목, 설명, 태그, 게시 시각, 썸네일, 기본 언어와 `statistics`의 조회수, 좋아요 수, 댓글 수, `contentDetails`의 길이. — 참고 [Video 리소스](https://developers.google.com/youtube/v3/docs/videos)
- search.list는 하루 100회 × 한 번에 최대 50건(기존 문서 기준)이므로 하루 최대 약 5,000건의 검색 결과를 받는다. 채널 발굴에는 충분하다. 많은 블로그가 아직 "search.list는 100유닛"이라고 적는데, 현재 공식 표는 별도 버킷·호출당 1로 표기한다. 어느 쪽이든 하루 약 100회라는 결과는 같다.
- Shorts와 일반 영상은 API에서 구분 필드가 없으므로 `contentDetails.duration`으로 가려야 한다고 본다(미확인).
- 영상의 "줄거리"는 이 API로 얻을 수 없다. 얻는 것은 제목, 설명, 태그, 수치, 댓글이다. 설명란에 회차 요약이나 시리즈 소개를 적는 채널이라면 설명 텍스트가 줄거리 자료가 된다.

### Gaps
- 할당량 문서와 각 메서드 문서에 최종 수정일이 표시되지 않아 문서 개정 시점을 확인하지 못했다.
- search.list의 `maxResults` 범위(기존 0~50)와 `type` 값(channel, video, playlist)은 이번에 연 페이지에 표시되지 않았다.
- commentThreads의 `replies` 파트가 답글 전부를 주는지 일부만 주는지는 이번 조회에서 확인하지 못했다. 기존에는 일부만 주고 나머지는 comments.list(`parentId`)로 받는 구조였다.
- 업로드 재생목록으로 받을 수 있는 영상 수의 상한은 확인하지 못했다.

## 5. 자막·스크립트 추출 도구(yt-dlp, youtube-transcript-api, "스크립트 표시")는 지금 동작하는가? 2024~2026년 차단 조치와 영향은? 내레이션 없는 영상에는 어떤 방법이 맞는가?

### Takeaway
두 도구 모두 2026년 12월에도 유지·배포되고 있으나(yt-dlp 2026.12.12, youtube-transcript-api 1.2.6), 클라우드 IP 차단, PO 토큰, 자바스크립트 런타임 요구 때문에 "가정용 회선에서 천천히" 돌릴 때만 안정적이다. 내레이션 없이 음악과 화면 자막만 있는 영상은 자막 자체가 없으므로 Gemini 영상 이해(2번)가 가장 적합하고, 화면 자막 OCR은 영상을 내려받아야 해서 약관 문제가 따른다.

### Cited Findings
- yt-dlp 최신 릴리스는 2026.12.12(12월 13일 게시)다. 유튜브 관련 수정(웹페이지 클라이언트 추출 수정, `tv_simply` 클라이언트 수정, 제한 영상에 대한 경고 표시 등)이 들어 있다. — [yt-dlp 최신 릴리스](https://github.com/yt-dlp/yt-dlp/releases/latest)
- yt-dlp 자막 관련 옵션(README): `--write-subs`(자막 파일 저장), `--write-auto-subs`(자동 생성 자막 저장), `--list-subs`(사용 가능한 자막 목록), `--sub-format`, `--sub-langs`(예: `--sub-langs "en.*,ja"`), `--skip-download`(영상은 받지 않고 관련 파일만 저장), `--sleep-subtitles`(자막 요청 사이 대기 초), `--sleep-requests`, `--cookies-from-browser`, `--flat-playlist`, `--write-info-json`, `--write-description`. — [yt-dlp README](https://github.com/yt-dlp/yt-dlp/blob/master/README.md)
- yt-dlp는 유튜브를 완전히 지원하려면 `yt-dlp-ejs`와 자바스크립트 런타임(deno 권장, node.js, bun, QuickJS)이 필요하다. 기본으로는 deno만 켜져 있다. — [yt-dlp README](https://github.com/yt-dlp/yt-dlp/blob/master/README.md)
- 외부 자바스크립트 런타임 지원은 2025.11.12 버전에 들어왔고, 런타임 없는 유튜브 추출은 지원 중단 예정으로 일부 포맷이 빠질 수 있다(검색 결과 수준). — [yt-dlp 이슈 #15012](https://github.com/yt-dlp/yt-dlp/issues/15012)
- 유튜브 추출 인자(README): 기본 클라이언트는 `tv_samsung,visionos`이고, 런타임이 없으면 `tv_samsung`이 빠진다. `skip=translated_subs`로 자동 번역 자막 추출을 건너뛸 수 있다. `po_token`의 컨텍스트에 `gvs`, `player`, `subs`(자막)가 있다. — [yt-dlp README](https://github.com/yt-dlp/yt-dlp/blob/master/README.md)
- PO 토큰: "Proof of Origin (PO) Token is a parameter that YouTube requires to be sent with requests from some clients." 대부분 영상 ID에 묶여 영상마다 새 토큰이 필요하다. 없으면 해당 클라이언트의 요청이 HTTP 403을 받거나 "계정 또는 IP 주소가 차단"될 수 있다. — [yt-dlp PO Token Guide(2026-07-12 수정)](https://github.com/yt-dlp/yt-dlp/wiki/PO-Token-Guide)
- 자막에 PO 토큰이 필요한 클라이언트는 표 기준 `web`뿐이다. `tv`, `web_embedded`, `android_vr`는 PO 토큰이 필요 없다. 권장 구성은 PO 토큰 제공 플러그인(bgutil-ytdlp-pot-provider 등)이며, 수동 추출은 더는 권장하지 않는다. — [yt-dlp PO Token Guide](https://github.com/yt-dlp/yt-dlp/wiki/PO-Token-Guide)
- 자동 번역 자막에서 HTTP 429(요청 과다)가 난다는 보고가 있다. 수동 자막과 원어 자동 자막은 영향이 없다고 한다(검색 결과 수준). — [yt-dlp 이슈 #13831](https://github.com/yt-dlp/yt-dlp/issues/13831)
- youtube-transcript-api 최신 버전은 1.2.6(2026-12-03 배포), Python 3.8 이상이다. — [PyPI](https://pypi.org/project/youtube-transcript-api/)
- youtube-transcript-api는 API 키와 헤드리스 브라우저 없이 자막을 받는다. 수동 자막과 자동 생성 자막을 모두 받고 번역도 지원한다. 사용법은 `ytt_api.fetch(video_id)`(기본 영어), `languages=['de','en']`, `ytt_api.list(video_id)`, `transcript.translate('de')`이고 CLI는 `youtube_transcript_api <video_id> --languages … --format json --translate …`다. URL이 아니라 영상 ID를 넣는다. — [youtube-transcript-api README](https://github.com/jdepoix/youtube-transcript-api)
- 차단: "YouTube has started blocking most IPs that are known to belong to cloud providers"(AWS, GCP, Azure 등). 클라우드에서 돌리면 `RequestBlocked` 또는 `IpBlocked` 예외가 나고, 자체 회선이라도 요청이 많으면 차단될 수 있다. README는 회전형 주거용 프록시를 권하면서도 프록시가 차단되지 않는다는 보장은 없다고 적는다. — [youtube-transcript-api README](https://github.com/jdepoix/youtube-transcript-api)
- 연령 제한 영상은 인증이 필요해 받을 수 없고, 쿠키 인증 기능은 "현재 사용할 수 없다." 이 도구는 문서화되지 않은 유튜브 API를 쓰므로 언제든 동작이 멈출 수 있다. — [youtube-transcript-api README](https://github.com/jdepoix/youtube-transcript-api)
- 유튜브 자동 자막: 음성 인식으로 만들며, 지원 언어 목록에 한국어·일본어·태국어·스페인어가 있다. 중국어는 "Cantonese/Hong Kong" 항목만 보였다. 자동 자막이 안 생기는 경우로 미지원 언어, 너무 긴 영상, 음질 불량이나 인식되지 않는 말소리, 영상 앞부분의 긴 무음, 여러 화자나 여러 언어가 겹치는 경우를 든다. — [YouTube Help: 자동 자막](https://support.google.com/youtube/answer/6373554?hl=en)
- Whisper(OpenAI): 다국어 음성 인식, 음성 번역, 언어 식별을 한다. 모델 크기는 tiny(39M, 약 1GB VRAM)부터 large(1550M, 약 10GB), turbo(809M, 약 6GB)까지다. 사용 예는 `whisper japanese.wav --language Japanese`이고, 번역은 영어로만 한다(`--task translate`). turbo 모델은 번역용으로 학습되지 않았다. 코드와 가중치는 MIT 라이선스다. — [openai/whisper README](https://github.com/openai/whisper)
- 화면에 박힌 자막을 OCR로 뽑는 공개 도구: VideOCR(GUI와 CLI, .srt 출력), videocr-PaddleOCR(PaddleOCR 엔진 파이썬 라이브러리), video-subtitle-extractor(하드코딩 자막에서 srt 생성, Apache 2.0). 최근 유지 여부는 확인하지 못했다(검색 결과 수준). — [VideOCR](https://github.com/timminator/VideOCR); [videocr-PaddleOCR](https://github.com/devmaxxing/videocr-PaddleOCR); [video-subtitle-extractor](https://github.com/wsadczh/video-subtitle-extractor/blob/main/README_en.md)
- Gemini 영상 이해는 초당 1프레임의 화면과 음성을 함께 처리하고, 해상도를 높이면 작은 글자를 더 잘 읽는다. — [Gemini API 영상 이해 문서](https://aistudio.google.com/docs/video-understanding)

### Inferences
- 영상 유형별로 맞는 방법:
  - 내레이션이나 대사 음성이 있고 자막이 있는 영상: youtube-transcript-api 또는 `yt-dlp --skip-download --write-subs --write-auto-subs`로 대사 텍스트를 받는다. 가장 싸고 빠르다.
  - 음성은 있는데 자막이 없는 영상(예: 자동 자막이 지원되지 않는 표준 중국어): Gemini API에 URL을 넣는 방법이 내려받기 없이 된다. Whisper는 음성 파일을 내려받아야 한다.
  - 음악과 화면 자막만 있는 영상(AI BL에서 흔함): 자막 도구와 Gemini Notebook은 쓸 수 없다. Gemini API 영상 이해를 고해상도로 돌리는 방법이 유일하게 내려받기 없이 화면 자막과 장면을 함께 읽는다.
  - OCR과 프레임 추출: 영상을 파일로 내려받아야 하므로 유튜브 약관의 다운로드 금지(8번)에 걸린다. 기술적으로는 가능하지만 권장 순위가 가장 낮다.
- 외국어 영상에서 달라지는 점:
  - youtube-transcript-api는 `languages`에 원어 코드를 넣어 원어 자막을 받고 `translate('ko')`로 한국어 번역 자막을 받을 수 있다.
  - yt-dlp는 `--sub-langs`에 원하는 언어를 지정하며 자동 번역 자막도 대상이지만, 자동 번역 자막에서 429 오류 보고가 있으므로 원어 자막을 받은 뒤 번역은 따로 하는 편이 안정적이다.
  - Whisper는 원어 그대로 받아 적거나 영어로만 번역한다. 한국어로 바로 번역하지는 않는다.
  - Gemini API는 프롬프트로 "한국어로 정리"를 지시할 수 있다.
- 대량 실행 시 안정성: 가정용 회선에서 `--sleep-requests`, `--sleep-subtitles`로 간격을 두면 차단 위험이 줄어든다고 본다. 클라우드 서버나 GitHub Actions에서는 차단될 가능성이 높다.
- 2024~2026년의 흐름을 정리하면, 클라우드 IP 차단(youtube-transcript-api README), PO 토큰 요구와 영상 ID 결합(PO Token Guide), 자바스크립트 런타임 필수화(yt-dlp 2025.11.12 이후) 순으로 조건이 늘었다. 도구 쪽이 계속 대응하고 있어 동작은 하지만 설치 조건이 많아졌다.

### Gaps
- 유튜브 화면의 "스크립트 표시" 기능이 2026년 12월에도 같은 자리에 있는지, 한국어 화면에서 어떻게 보이는지는 공식 도움말로 확인하지 못했다. 손으로 복사하는 방식이어서 대량 수집 수단은 아니다.
- 2026년 하반기에 자막 요청이 실제로 차단되는 비율이나 임계치(분당 몇 건)는 공식 자료가 없다.
- Whisper가 지원하는 언어 수와 한국어·중국어·태국어·스페인어 지원 여부는 README 본문에서 확인하지 못했다(언어 목록은 저장소의 tokenizer.py에 있다고만 적혀 있다).
- 자동 자막 지원 언어 목록에서 표준 중국어(만다린)가 정말 빠져 있는지는 요약 결과만으로는 확정할 수 없다. 원문 목록을 다시 확인해야 한다.
- AI BL 영상 가운데 내레이션 없는 영상의 비율에 대한 자료는 찾지 못했다.

## 6. 경쟁 채널은 어떻게 찾는가? 검색 키워드와 해시태그(여러 언어), search.list 활용, 채널 분석 도구는?

### Takeaway
확인된 AI BL 채널은 한국 채널 세 곳(Late Blue Night, ODD:ONE STUDIO, MOVENDstudios)과 영어권 한 곳(MightBeBlueLove) 정도이고, 제목에 "AI BL Drama"와 작품명을 그대로 넣는 관행이 확인됐다. 언어별 해시태그 실사용 자료는 찾지 못해 후보 키워드를 추정으로 제시하며, search.list 하루 100회와 채널 분석 도구의 "유사 채널" 기능으로 넓혀 가는 방식이 현실적이다.

### Cited Findings
- AI BL 드라마의 정의: BL 서사를 AI 생성 영상으로 만든 숏폼 드라마. 회당 1~3분, 세로 9:16이며 YouTube Shorts, TikTok, Instagram Reels에 올라온다. — [carat.im AI BL 드라마 가이드, 2026-09-17](https://carat.im/ai-web/curated/ai-bl-drama-guide)
- Late Blue Night(@latebluenight, 한국): 조선 시대 사극 BL 「침향」. 2026년 5월 개설, 2026-09-15 기준 구독자 약 6만 2천 명, 누적 조회 약 750만 회, 영상 32개. Shorts 한 편이 약 112만 회를 기록했다. OST 모음, 삭제 장면, 캐릭터 해설, 현대물 스핀오프를 따로 올린다. — [carat.im](https://carat.im/ai-web/curated/ai-bl-drama-guide)
- ODD:ONE STUDIO(@oddonestudio, 한국): 현대물 BL 연재(영문 제목 "The Dying Crown Prince Is Obsessed"). 2026년 2월 개설, 구독자 약 1만 6천 명, 누적 조회 약 362만 회, 영상 66개. 매주 목요일 밤 9시에 새 회차를 올린다. — [carat.im](https://carat.im/ai-web/curated/ai-bl-drama-guide)
- MOVENDstudios(한국): 채널 설명은 "AI-produced BL web dramas and fandom content channel". 2026-08-13 개설, 구독자 3.12만 명, 카테고리는 Film & Animation, 마지막 업로드 2026-12-12. — [Vling 채널 정보](https://vling.net/en/channel/UCiuKOzDfFKupxojUDA1o6pg/channel-info)
- MightBeBlueLove(영어권): "The Golden Boy's Confession" 등 AI 생성 BL 연재물을 유튜브에 올린다(검색 결과 수준). — [Instinct Magazine](https://instinctmagazine.com/golden-boys-confession-ai/)
- "The Summer of You"(한국): Tender Frame이라는 필명의 창작자가 자체 공개한 AI BL 시리즈. 장면은 AI 이미지 생성기로 만들고 목소리는 실제 성우를 썼다. — [AFP/eNCA, 2026-06-30](https://www.enca.com/lifestyle/online-same-sex-romance-series-embrace-ai-freedom)
- "Featherweight"(필리핀): AI로 만든 동성 로맨스 시리즈로 2026년 3월 공개 뒤 유튜브와 TikTok에서 수십만 회 시청됐다. 기사는 여성 중심 이야기라고 설명하므로 BL이 아니라 GL일 가능성이 높다. — [AFP/eNCA, 2026-06-30](https://www.enca.com/lifestyle/online-same-sex-romance-series-embrace-ai-freedom)
- 제목 관행: 제목에 "AI BL Drama" 또는 작품명을 그대로 넣어 검색과 추천의 단서로 쓴다. — [carat.im](https://carat.im/ai-web/curated/ai-bl-drama-guide)
- 자주 쓰는 설정과 소재: 신분 차이, 짝사랑, 재회 / 궁궐, 학교 옥상, 재벌가, 오메가버스. — [carat.im](https://carat.im/ai-web/curated/ai-bl-drama-guide)
- 작품 목록 자료: MyDramaList에 AI 생성 BL 시리즈·영화만 모은 커뮤니티 목록이 있고 유튜브와 TikTok 공개작을 공개일 순으로 정리한다(페이지가 403으로 막혀 내용은 읽지 못함, 검색 결과 수준). — [MyDramaList: AI-Generated BL Series & Movies](https://mydramalist.com/list/4vGOb751); [MyDramaList: 100% AI-generated BL's](https://mydramalist.com/list/1gn9ADG4)
- search.list 매개변수: `q`(검색어), `type`, `order`(viewCount, date, relevance, videoCount 등), `regionCode`, `relevanceLanguage`, `publishedAfter`, `videoDuration`, `pageToken`. — [search.list](https://developers.google.com/youtube/v3/docs/search/list)
- search.list는 하루 100회(별도 버킷)다. — [YouTube Data API 할당량 비용](https://developers.google.com/youtube/v3/determine_quota_cost)
- Vling(한국 서비스)은 채널별로 구독자, 평균 조회수(최근 60개 영상), 최근 30일 일평균 조회수, 최근 90일 업로드 수, 조회수 대비 좋아요·댓글 비율을 보여 주고 "Similar Channels(유사 채널)" 탭이 있다. — [Vling 채널 정보](https://vling.net/en/channel/UCiuKOzDfFKupxojUDA1o6pg/channel-info)
- vidIQ 무료 요금제: 월 AI 크레딧 150개, 검색당 아웃라이어(평균보다 크게 터진 영상) 결과 8개, 하루 맞춤 아이디어 3개라고 정리한 자료가 있다. 다른 리뷰는 "경쟁 채널 3개"라고 적어 자료마다 다르다(검색 결과 수준). — [Capterra vidIQ 요금](https://www.capterra.com/p/182133/vidIQ/pricing/)
- Playboard: Standard 요금제는 월 99달러이며 영상 분석 리포트 월 100개와 과거 데이터 내보내기가 포함된다(검색 결과 수준). 국가별·카테고리별 순위와 구독자·조회수 추이를 제공한다. — [Playboard 요금제](https://playboard.co/en/plan)
- Gemini 앱도 주제로 동영상·재생목록·채널을 찾는 기능을 제공한다. — [Gemini 앱 고객센터(한국어)](https://support.google.com/gemini/answer/16622858?hl=ko&co=GENIE.Platform%3DDesktop)

### Inferences
- 발굴 절차(추정): (1) 아래 키워드로 search.list를 `type=video`, `order=viewCount`, `publishedAfter=2026-01-01`로 부르고 언어마다 `relevanceLanguage`를 바꾼다. (2) 결과의 `channelId`를 모아 중복을 없앤다. (3) channels.list로 구독자·영상 수를 받아 걸러 낸다. (4) 확인된 채널을 Vling이나 vidIQ의 유사 채널 기능에 넣어 넓힌다. (5) MyDramaList 목록의 작품명을 유튜브에서 검색해 채널을 역추적한다.
- 언어별 검색 키워드와 해시태그 후보(모두 미검증 후보다. 실제 사용량은 확인하지 못했고, 장르 용어를 조합한 것이다):
  - 한국어: "AI BL 드라마", "AI 비엘", "BL 숏드라마", "AI 웹드라마 BL", "오메가버스 AI" / #AIBL #BL드라마 #비엘 #AI드라마 #숏드라마
  - 영어: "AI BL drama", "AI BL series", "AI boys love story", "BL short drama AI", "MM romance AI", "omegaverse AI" / #AIBL #BLdrama #BLseries #boyslove #yaoi #AIdrama
  - 일본어: "AI BLドラマ", "AI ボーイズラブ", "BLショートドラマ", "AIドラマ BL", "オメガバース AI" / #BL #BLドラマ #ボーイズラブ #AIドラマ #ショートドラマ
  - 중국어(간체·번체): "AI 耽美", "AI 双男主"(번체 "雙男主"), "AI 短剧 耽美"(번체 "短劇"), "AI 漫剧 BL", "纯爱 AI" / #耽美 #双男主 #AI短剧 #AI漫剧
  - 태국어: "ซีรีส์วาย AI", "นิยายวาย AI", "การ์ตูนวาย AI" / #ซีรีส์วาย #วาย #นิยายวาย
  - 스페인어: "historia BL IA", "serie BL IA", "drama BL hecho con IA" / #BL #serieBL #historiaBL #yaoi
  - 포르투갈어: "história BL IA", "série BL IA" / #BL #sérieBL
  - 베트남어: "đam mỹ AI", "phim đam mỹ AI" / #đammỹ
  - 인도네시아어·필리핀: "cerita BL AI", "drama BL AI", "Pinoy BL AI"
- 일본어·중국어·태국어 검색에서는 해당 언어의 AI BL 유튜브 채널을 찾지 못했다(검색 도구가 미국 기준이라는 한계가 있다). 중국어권은 유튜브보다 Bilibili 등 자국 플랫폼에 올리는 경우가 많을 수 있다(추정).
- 확인된 사례가 한국 채널 위주이므로, 한국어 채널부터 수집 흐름을 시험한 뒤 다른 언어로 넓히는 순서가 무난하다.

### Gaps
- 언어별 실제 해시태그 사용량과 상위 채널 목록은 확인하지 못했다. 유튜브 해시태그 페이지는 직접 열어 보지 않았다.
- Vling 검색 결과에 "#AiBL" 태그가 있는 채널이 있다고 나왔으나, 채널 페이지를 열었을 때는 해시태그가 표시되지 않아 확인하지 못했다.
- Social Blade와 TubeBuddy의 유사 채널 기능과 무료 한도는 자료를 찾지 못했다.
- Playboard의 무료 요금제 한도와 유사 채널 기능 유무는 공식 페이지에서 확인하지 못했다.
- MyDramaList 목록 본문(작품명, 국가, 채널)은 403으로 읽지 못했다. 사용자가 브라우저로 직접 열어야 한다.
- 일본어·중국어·태국어·스페인어권의 AI BL 유튜브 채널 이름은 하나도 확인하지 못했다.

## 7. 댓글을 대량으로 수집하는 방법과 한도는?

### Takeaway
공식 경로는 commentThreads.list이며 호출당 1유닛에 최대 100개 스레드를 받으므로 하루 이론상 100만 스레드까지 가능하다. 채널 ID 하나로 그 채널 모든 영상의 댓글을 한 번에 훑는 매개변수도 있어, 댓글은 다섯 경로 가운데 가장 쉽게 대량 수집되는 자료다.

### Cited Findings
- commentThreads.list 비용은 호출당 1유닛이고, 다음 페이지마다 같은 비용이 든다. — [YouTube Data API 할당량 비용](https://developers.google.com/youtube/v3/determine_quota_cost)
- `maxResults`는 1~100(기본 20)이다. — [commentThreads.list](https://developers.google.com/youtube/v3/docs/commentThreads/list)
- `videoId`로 영상 한 편의 댓글을, `allThreadsRelatedToChannelId`로 채널의 모든 영상에 달린 댓글 스레드를 받는다. 뒤의 것은 `order=relevance`와 함께 쓸 수 없다. — [commentThreads.list](https://developers.google.com/youtube/v3/docs/commentThreads/list)
- `order`는 `time`(기본)과 `relevance`가 있다. `searchTerms`로 특정 단어가 들어간 스레드만 받을 수 있으나 `order=relevance`와는 함께 쓸 수 없다. `textFormat=plainText`로 순수 텍스트를 받는다. — [commentThreads.list](https://developers.google.com/youtube/v3/docs/commentThreads/list)
- comments.list도 호출당 1유닛이다. — [YouTube Data API 할당량 비용](https://developers.google.com/youtube/v3/determine_quota_cost)
- yt-dlp로도 댓글을 받을 수 있다. `--write-comments`는 댓글을 info.json에 넣는다. 추출 인자 `comment_sort`는 `top` 또는 `new`(기본)이고, `max_comments`는 "max-comments,max-parents,max-replies,max-replies-per-thread,max-depth" 형식이며 기본은 전부(all)다. — [yt-dlp README](https://github.com/yt-dlp/yt-dlp/blob/master/README.md)
- 개인 식별 정보(사용자 이름, 얼굴 등)를 허락 없이 수집하면 안 된다. — [YouTube 서비스 약관(한국어)](https://www.youtube.com/static?template=terms)
- API로 받은 승인 없는 데이터는 30일이 지나면 삭제하거나 새로 받아야 한다. — [YouTube API Services Developer Policies](https://developers.google.com/youtube/terms/developer-policies)

### Inferences
- 하루 한도: 10,000유닛 × 100스레드 = 최대 100만 스레드다. 영상 300편, 편당 댓글 200개인 채널은 600유닛이면 끝난다.
- "어떤 장면에 반응했는지"를 보려면 영상별로 `order=relevance`(인기 댓글 우선) 상위 100~200개를 받는 것이 효율적이다. 타임스탬프(예: 1:23)가 들어간 댓글은 반응 장면을 직접 가리킨다. 채널 전체를 빠르게 훑을 때는 `allThreadsRelatedToChannelId`를 시간순으로 쓴다.
- 댓글 한 건에서 얻는 항목(Comment 리소스의 일반적인 필드, 이번 조회에서 다시 확인하지 못함): 본문(`textDisplay`, `textOriginal`), 좋아요 수(`likeCount`), 작성 시각(`publishedAt`), 답글 수(`totalReplyCount`), 작성자 표시 이름. 분석 목적이라면 작성자 이름과 채널 ID는 저장하지 않는 편이 약관과 개인정보 측면에서 안전하다. — 참고 [Comment 리소스](https://developers.google.com/youtube/v3/docs/comments)
- 댓글이 닫힌 영상(아동용 지정 등)은 받을 수 없다고 본다(이번 조회에서 오류 코드는 확인하지 못함).
- 외국어 댓글은 원문 그대로 받는다. 번역은 수집 뒤 단계의 일이다.
- yt-dlp 경로는 API 키가 필요 없다는 장점이 있지만 약관상 자동화 수단 접근에 해당하고 차단 위험이 있다. API 할당량이 충분하므로 댓글은 공식 API로 받는 것이 낫다.

### Gaps
- `replies` 파트가 답글을 몇 개까지 주는지, 답글 전체를 받는 데 필요한 추가 호출 수는 이번에 확인하지 못했다.
- commentThreads.list의 오류 코드(댓글 사용 중지 등)는 별도 페이지에 있어 확인하지 못했다.
- Shorts 영상의 댓글도 같은 방식으로 받을 수 있는지 문서에서 명시적으로 확인하지 못했다(영상 ID 체계가 같으므로 가능하다고 추정).

## 8. 유튜브 서비스 약관과 YouTube API 서비스 약관은 자동 수집, 자막 내려받기, 영상 내려받기를 어떻게 규정하는가?

### Takeaway
서비스 약관은 사전 서면 승인 없는 자동화 수단(로봇, 스크래퍼) 접근과 콘텐츠 다운로드를 금지하고, API 개발자 정책은 스크래핑과 영상·음성 사본 저장을 금지하며 API 데이터를 30일 넘게 묵히지 못하게 한다. 약관 안에서 깨끗한 경로는 YouTube Data API(메타데이터·댓글)와 Gemini API의 유튜브 URL 입력, 그리고 화면에서 손으로 쓰는 Ask YouTube·Gemini Notebook이다.

### Cited Findings
- YouTube 서비스 약관(한국어판) 시행일은 2022년 1월 5일이다. — [YouTube 서비스 약관](https://www.youtube.com/static?template=terms)
- 콘텐츠 이용 제한: "서비스나 콘텐츠의 어떤 부분에 대해서도 액세스, 복제, 다운로드, 배포, 전송, 방송, 표시, 판매, 라이선스 부여, 변경, 수정 또는 그 밖의 사용을 금지합니다." (서비스가 명시적으로 허용하거나 사전 서면 승인이 있는 경우는 예외라는 문맥의 조항이다.) — [YouTube 서비스 약관](https://www.youtube.com/static?template=terms)
- 자동화 수단: "자동화된 수단(로봇, 봇넷 또는 스크래퍼 등)을 사용해 서비스에 액세스하면 안 됩니다." 예외는 "YouTube의 robots.txt 파일에 따른 공개 검색엔진의 경우"와 "YouTube의 사전 서면 승인을 받은 경우"다. — [YouTube 서비스 약관](https://www.youtube.com/static?template=terms)
- 개인정보: "개인 식별이 가능한 정보(예: 사용자 이름이나 얼굴 모습)를 수집해서는 안 됩니다." — [YouTube 서비스 약관](https://www.youtube.com/static?template=terms)
- API 개발자 정책 III.E.6: API 클라이언트는 직접이든 간접이든 스크래핑을 하거나 스크래핑된 YouTube 데이터·콘텐츠를 얻어서는 안 된다. — [YouTube API Services Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- III.E.1: YouTube의 사전 서면 승인 없이 YouTube 시청각 콘텐츠의 사본을 "download, import, backup, cache, or store" 해서는 안 되고, 오프라인 재생용으로 제공해서도 안 된다. — [YouTube API Services Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- III.E.4: 승인 없이 받은 통계 데이터는 30일 넘게 저장할 수 없고, 30일이 지나면 저장한 데이터를 삭제하거나 새로 받아야 한다. — [YouTube API Services Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- III.E.2.b: API 데이터를 모아 YouTube의 사용량, 수익, 그 밖의 사업 측면에 대한 통찰을 얻는 용도로 쓰면 안 된다. — [YouTube API Services Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- III.D.1.c: API 클라이언트 하나당 API 프로젝트는 정확히 하나만 만들어야 한다. — [YouTube API Services Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- III.A.2: API 클라이언트는 사용자가 개인정보처리방침에 동의하게 해야 한다(외부 사용자가 있는 앱에 해당). — [YouTube API Services Developer Policies](https://developers.google.com/youtube/terms/developer-policies)
- 공식 API로는 남의 영상 자막을 받을 수 없다(자막 편집 권한 필요). — [captions.download](https://developers.google.com/youtube/v3/docs/captions/download)
- Gemini API 문서는 유튜브 URL을 영상 입력으로 넣는 기능을 공식 기능(미리보기)으로 제공한다. 공개 영상만 가능하다. — [Gemini API 영상 이해 문서](https://aistudio.google.com/docs/video-understanding)
- 도구 쪽의 실제 장벽: 유튜브는 클라우드 IP를 차단하고, PO 토큰 없이 요청하면 403 또는 계정·IP 차단이 있을 수 있다. — [youtube-transcript-api README](https://github.com/jdepoix/youtube-transcript-api); [yt-dlp PO Token Guide](https://github.com/yt-dlp/yt-dlp/wiki/PO-Token-Guide)

### Inferences
- 경로별 약관 위치(판단):
  - 약관 안: YouTube Data API v3(메타데이터, 댓글. 30일 갱신·삭제 규칙을 지킬 것), Gemini API의 유튜브 URL 입력(Google이 제공하는 공식 기능), Ask YouTube 버튼·Gemini 앱·Gemini Notebook을 사람이 직접 쓰는 것.
  - 약관 위반 소지: yt-dlp와 youtube-transcript-api로 자막을 받는 것(비공식 엔드포인트에 대한 자동화 접근), 브라우저 자동화로 Ask YouTube 버튼을 반복 누르는 것.
  - 위반 소지가 가장 큼: 영상 파일 자체를 내려받아 프레임 추출·OCR·Whisper에 넣는 것(다운로드 금지 조항과 III.E.1).
- 개인이 소규모로 자막을 받는 일이 실제로 제재되는 일은 드물지만, 약관상 근거는 없고 계정이나 IP 차단 위험이 있다. 로그인한 계정의 쿠키를 도구에 넘기면 그 계정이 차단 대상이 될 수 있다.
- 약관과 별개로, 수집한 줄거리·캐릭터·세계관은 경쟁 채널의 창작물이다. 수집은 참고와 분석까지이며 그대로 옮겨 쓰면 저작권 문제가 생긴다(이번 조사 범위 밖이라 근거 조사는 하지 않았다).
- API 데이터 30일 규칙 때문에 조회수·좋아요 같은 수치는 장기 보관 자료가 아니라 주기적으로 다시 받는 자료로 다뤄야 한다.

### Gaps
- YouTube API Services Terms of Service 본문은 이번에 열지 않았다. 개발자 정책 문서만 확인했다.
- 개발자 정책의 최종 개정일은 페이지에 표시되지 않았다.
- 서비스 약관의 "서비스가 명시적으로 허용한 경우" 예외가 "스크립트 표시" 화면에서 손으로 복사하는 행위까지 포함하는지에 대한 공식 해석은 찾지 못했다.
- Gemini API로 남의 유튜브 영상을 분석하는 행위에 대한 별도 이용 조건(Gemini API 추가 약관)은 확인하지 않았다.
- 한국 법(저작권법, 정보통신망법)에서 본 자동 수집의 적법성은 조사 범위 밖이다.
