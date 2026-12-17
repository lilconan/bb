# 아이디어 조합 뷰어(단일 HTML)의 화면 설계와 구현 방식

조사 기준 시점: 2026년 12월. 표기 규칙: "Cited Findings"는 이번 조사에서 페이지를 직접 읽었거나 검색 결과로 확인한 내용이고, 출처 URL을 붙였다. 검색 결과 요약으로만 확인한 항목은 "(검색 요약)"이라고 적었다. "Inferences"는 확인한 사실에서 끌어낸 추정이며, 조사자의 기억에만 근거한 내용은 "(미확인)"이라고 적었다.

## 1. 기존 도구의 조작 방식(잠금, 부분 다시 뽑기, 기록, 즐겨찾기, 필터, 가중치)

### Takeaway
"전체 다시 뽑기 버튼 하나 + 칸마다 잠금"이 색·폰트·플롯 생성기에 공통으로 쓰이는 기본 조작이다. 저장은 항목 옆의 아이콘(별·저장)과 브라우저 저장소로 처리하는 도구가 많다. 반면 기록(history)과 되돌리기를 문서로 확인할 수 있었던 주요 도구는 없었다.

### Cited Findings
- Coolors: 스페이스바를 누를 때마다 새 팔레트가 나오고, 색 칸의 자물쇠 아이콘을 누르면 그 색이 고정된다. 완성한 팔레트는 내보내거나 계정에 저장한다. (검색 요약, 본문은 403으로 읽지 못함) — [Coolors Help](https://coolors-help.zendesk.com/hc/en-us/articles/360010581980)
- Coolors: 기본 상태는 무작위 색 5개이고 "Pressing the Spacebar produces a new random selection." 색마다 "View shades" 아이콘으로 그 색만 다른 명도로 바꿀 수 있다. 저장한 팔레트는 사이드바에서 열고, 생성기에서 수정하면 새 사본으로 저장된다. 내보내기 형식은 CSS, 이미지(SVG 포함), PDF이다. — [MakeUseOf](https://www.makeuseof.com/how-to-use-coolors-palette-inspiration/)
- Fontjoy(폰트 조합 도구): 조작이 세 가지뿐이다. "Click (Generate) to create a new font pairing", "(Lock) to lock fonts that you want to keep", "(Edit) to choose a font manually". 칸은 제목·본문·보조 3개이고, 미리보기 글은 사용자가 직접 고쳐 쓸 수 있다. — [Fontjoy](https://fontjoy.com/)
- Reedsy Plot Generator(현재 버전): 안내 문구가 "Lock your favorite beats, add your ideas, then click Generate until it feels right."이다. 입력은 장르(16종), 길이, 톤, 결말(해피·비터스위트·비극·열린 결말·반전), 구조(3막, 5막, Hero's Journey, Save the Cat, 7-Point)와 자유 입력 칸(주인공, 핵심 갈등, 걸린 것, 조연, 테마·트로프)이다. 버튼은 Generate, Reset, Save이며, 잠근 비트는 다시 생성해도 그대로 남는다. 결과는 번호와 제목이 붙은 비트 목록이다. Save는 이메일 주소를 받는 창을 연다. 현재 버전은 AI 생성 방식이다. — [Reedsy Plot Generator](https://reedsy.com/studio/generators/plot)
- Reedsy Plot Generator(이전 버전): 주인공, 보조 인물, 플롯, 반전 4칸을 조합했고 "100만 개 이상의 조합"과 "Lock" 기능을 내세웠다. 결과는 "It's a story about… It kicks off with… there's a twist!" 형태의 문장 틀로 보여 주었다. (검색 요약) — [Reedsy blog](https://blog.reedsy.com/plot-generator)
- Seventh Sanctum(스토리 생성기): 조작은 분류 선택(Free-For-All, Fantasy, Modern, Science-Fiction, Random Category)과 생성 개수(1~10)뿐이다. 결과는 인물, 배경, 사건, 분위기를 한 문단으로 합친 글의 목록이다. 저장, 잠금, 기록 기능은 없다. — [Seventh Sanctum](https://www.seventhsanctum.com/generate.php?Genname=storygen)
- Story Shack: 한 번에 10개를 생성한다. 항목을 누르거나 복사 버튼으로 복사하고, 항목 옆의 저장 아이콘으로 저장한다. FAQ에는 "Your saved names are stored in your browser's local storage"라고 되어 있지만, 저장 안내 창은 계정을 만들어 기기 간에 동기화하라고 권한다(두 설명이 서로 다르다). 저장한 항목은 "saved ideas panel"에서 본다. — [The Story Shack](https://thestoryshack.com/tools/litrpg-name-generators/)
- 다른 이름 생성기의 예: 별 아이콘으로 즐겨찾기에 넣으면 새로 고침 후에도 브라우저에 남는 방식, 주사위 아이콘으로 그 항목 하나만 다시 뽑는 방식이 있다. (검색 요약) — [Zap-Hosting](https://zap-hosting.com/en/tools/gaming-tools/fantasy-name-generator?type=tavern), [MiniWebtool](https://miniwebtool.com/fantasy-name-generator/)
- 생성 기록의 예: 오픈소스 fantasy-gen은 생성한 이름을 생성 날짜와 함께 모두 기록한다. (검색 요약) — [GitHub fantasy-gen](https://github.com/Quzzar/fantasy-gen)
- Perchance(커뮤니티 글 기준): 항목 뒤에 `^숫자`를 붙여 가중치를 준다(예: `Elf^0.2`). `consumableList`와 `selectUnique`로 중복 없이 뽑으며, `consumableList`는 변수에 한 번 담아 두고 써야 중복이 생기지 않는다. (검색 요약, 공식 튜토리얼은 403으로 읽지 못함) — [Lemmy 게시글 1](https://lemm.ee/post/11041605), [Lemmy 게시글 2](https://lemmy.world/post/15237375)
- Airtable: 수식에는 무작위 함수가 없어서 스크립트로 무작위 레코드를 뽑아야 한다(2020~2023년 커뮤니티 답변). (검색 요약) — [Airtable Community](https://community.airtable.com/other-questions-13/can-airtable-chose-a-record-randomly-12717)

### Inferences
- 잠금의 표준 형태는 "칸마다 자물쇠 아이콘 + 전체 다시 뽑기는 잠기지 않은 칸만 바꿈"이다. Coolors, Fontjoy, Reedsy가 모두 이 방식이다.
- 칸 하나만 다시 뽑는 조작은 두 가지 형태가 있다. 칸 옆의 주사위 아이콘(MiniWebtool)과, 칸을 눌러 후보 목록에서 직접 고르는 방식(Fontjoy의 Edit, Coolors의 View shades)이다. 조합 뷰어에는 둘 다 필요하다. 무작위로 뽑은 뒤 한 칸만 손으로 고치는 흐름이 자주 생기기 때문이다.
- 키보드 조작(스페이스바로 전체 다시 뽑기)은 Coolors의 핵심 사용감이므로 뷰어에도 넣을 만하다.
- 기록과 되돌리기는 주요 도구의 문서에서 확인하지 못했다. 그러나 무작위 도구에서는 "방금 지나친 조합이 더 좋았다"는 상황이 흔하므로, 최근 조합을 20~50개 쌓아 두고 이전·다음으로 오가는 기능은 직접 설계해야 한다.

### Gaps
- Coolors의 되돌리기(undo/redo), URL에 색상 코드를 담는 공유 방식, 생성 방식 설정은 공식 문서로 확인하지 못했다. (미확인: 조사자의 기억으로는 Coolors의 주소가 `coolors.co/색상코드-색상코드-…` 형식이고 되돌리기 버튼이 있다.)
- Perchance의 공식 문법(동적 가중치, 시드 플러그인, 기억 플러그인)은 공식 페이지가 403을 반환해 확인하지 못했다.
- RanGen과 Fantasy Name Generators의 실제 화면은 확인하지 못했다. Notion 기반 무작위 추출기에 관한 자료도 찾지 못했다.
- 슬롯머신형 화면과 카드 뽑기형 화면의 설계를 다룬 자료는 찾지 못했다.

## 2. 칸이 10개 이상일 때의 화면 구성

### Takeaway
칸은 성격이 같은 것끼리 묶어 목록 형태로 보여 주는 편이 읽기 쉽다. 첫 화면에는 칸의 이름과 뽑힌 값만 두고, 근거와 세부 내용은 한 단계 아래에 둔다. 단계는 2단계를 넘기지 않는다.

### Cited Findings
- 카드는 "A container for a few short, related pieces of information"이며, 서로 다른 종류의 내용을 훑어볼 때 알맞다. 성격이 같은 항목이나 비교가 필요한 항목에는 목록이 낫다. 카드 배치는 목록보다 훑어보기 어렵고("less scannable than lists") 공간을 더 차지해 한 화면에 들어가는 항목이 줄어든다. — [NN/g Cards](https://www.nngroup.com/articles/cards-component/)
- 단계적 공개(progressive disclosure)는 자주 쓰는 것만 처음에 보여 주고 나머지는 2차 화면으로 미루는 방식이다. 첫 화면에 있다는 사실이 중요도를 알려 준다. 2단계를 넘는 설계는 "typically have low usability"이고, 3단계 이상이 필요하면 설계를 단순하게 줄이라고 권한다. 2차 내용으로 가는 길은 눈에 잘 띄는 조작과 분명한 이름으로 보여 줘야 한다. — [NN/g Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/)
- 현재 Reedsy는 입력을 "Story details"(장르·길이·톤·결말), 구조 선택, 자유 입력 칸의 세 묶음으로 나누고 결과는 번호가 붙은 비트 목록으로 보여 준다. — [Reedsy Plot Generator](https://reedsy.com/studio/generators/plot)
- Seventh Sanctum은 여러 칸의 결과를 따로 보여 주지 않고 한 문단으로 합쳐 보여 준다. — [Seventh Sanctum](https://www.seventhsanctum.com/generate.php?Genname=storygen)

### Inferences
- 뷰어의 칸(세계관, 공, 수, 주변 인물, 관계, 줄거리 구조, 반전 등)은 모두 "이름 + 짧은 값"이라는 같은 형태이므로, NN/g 기준으로는 카드를 흩어 놓는 것보다 묶음별로 정렬한 행 목록이 알맞다. 묶음(세계관 / 인물 / 관계 / 전개) 자체를 큰 구획으로 두고, 그 안의 칸은 같은 위치에 같은 순서로 둔다.
- 화면 위계의 추정안: (1) 맨 위에 조합 전체를 한두 문장으로 합친 로그라인, (2) 그 아래에 묶음 4개와 칸별 값·잠금·다시 뽑기, (3) 칸을 누르면 옆 패널이나 펼침 영역에 근거 사례. 이렇게 하면 단계가 2단계에 머문다.
- 로그라인은 이전 Reedsy의 문장 틀 방식("It's a story about…")처럼 칸의 값을 끼워 넣는 틀로 만들 수 있다. 한국어는 조사(이/가, 을/를)가 값의 받침에 따라 달라지므로, 문장 틀에 조사 처리 규칙이 필요하다.

### Gaps
- 칸의 개수와 한 화면의 적정 정보량에 관한 수치 기준(예: 칸 몇 개까지 한 화면에 두는가)을 제시한 연구는 찾지 못했다.
- 생성기 화면만 다룬 UX 연구는 찾지 못했다. 위 지침은 카드와 단계적 공개에 관한 일반 지침을 적용한 것이다.

## 3. 맞지 않는 조합을 피하는 기능

### Takeaway
맞지 않는 선택지는 화면에서 지우지 말고 흐리게 표시하며 이유를 알려 주는 방식이 권장된다. 상위 칸(세계관)이 바뀌면 하위 칸의 후보를 즉시 갱신하고, 무효가 된 선택은 사용자에게 알린 뒤 지운다.

### Cited Findings
- "disable if you want the user to know a feature exists but is unavailable", 값이 지금 무관하고 쓸 수 없을 때는 숨긴다. 필터가 서로 맞지 않는 경우는 비활성화에 해당한다. 사용할 수 없는 선택지를 자동으로 없애지 말고 비활성화한 뒤 "Hide all unavailable options" 같은 접기 조작을 제공하라고 권한다. 비활성화한 이유와 다시 켜는 방법을 반드시 설명한다. — [Smashing Magazine, Hidden vs. Disabled](https://www.smashingmagazine.com/2024/05/hidden-vs-disabled-ux/)
- Yelp는 쓸 수 없는 필터 값을 지우지 않고 흐리게 남긴다. (검색 요약) — [UXmatters](https://uxmatters.com/mt/archives/2009/09/best-practices-for-designing-faceted-search-filters.php)
- 반대 근거: 15명 중 10명이 쓸 수 없는 필터를 없앤 화면을 더 선호했다는 소규모 테스트가 있다. (검색 요약, 표본이 작음) — [UX Planet](https://uxplanet.org/uplevel-your-filter-menu-9401a0023191)
- Jakob Nielsen은 비활성 조작의 처리 방식을 셋으로 나눈다. 평소처럼 보여 주고 누르면 안내하기, 비활성 상태로 보여 주기, 완전히 숨기기이다. (검색 요약) — [UX Tigers](https://www.uxtigers.com/post/inactive-buttons)

### Inferences
- 종속 필터를 쓰려면 데이터에 선택지마다 "가능한 세계관" 같은 태그가 있어야 한다. 태그가 없는 선택지는 "어디에나 가능"으로 다루는 편이 안전하다. 이 부분은 데이터 구조 설계와 연결된다.
- 구현 방식의 선택지(추정): (가) 강한 제한으로, 세계관에 맞는 선택지만 추출 대상에 넣는다. (나) 약한 제한으로, 맞지 않는 선택지의 가중치를 낮추기만 한다. (다) 표시만 하는 방식으로, 뽑힌 조합에 "어긋남" 표시와 이유를 붙인다. 아이디어를 얻는 도구에서는 의외의 조합이 가치가 있을 수 있으므로, (가)를 기본으로 하되 끌 수 있는 스위치("엄격하게 / 자유롭게")를 두는 구성이 알맞다.
- 사용자가 직접 금지 조합을 표시하는 기능은 "이 두 값은 함께 나오지 않게" 버튼으로 만들 수 있고, 금지 쌍 목록은 브라우저 저장소와 내보내기 파일에 함께 담는다.
- 궁합 점수는 수집 자료에서 두 값이 함께 나온 건수(동시 출현 건수)로 계산할 수 있다. 건수가 0인 조합에 "자료에 없는 조합"이라고 표시하면 금지가 아니라 정보로 쓰인다.

### Gaps
- 생성기에서 궁합 점수를 표시하는 실제 사례는 찾지 못했다.
- Perchance의 조건부 가중치 문법(앞에서 뽑힌 값에 따라 확률을 바꾸는 방식)은 공식 문서를 읽지 못해 확인하지 못했다.

## 4. 선택지의 근거(출처, 건수, 대표 사례)를 보여 주는 방식

### Takeaway
근거 드릴다운을 갖춘 생성기 사례는 찾지 못했다. 일반 지침을 적용하면 칸에는 값과 건수만 보여 주고, 눌렀을 때 한 단계 아래에서 대표 사례와 출처를 보여 주는 구성이 맞다.

### Cited Findings
- 카드는 세부 내용으로 들어가는 짧은 입구 역할을 하며, 카드 전체를 누를 수 있게 만들라고 권한다. — [NN/g Cards](https://www.nngroup.com/articles/cards-component/)
- 2차 내용은 한 단계 아래에만 두고, 진입 경로는 하나로 분명하게 둔다(진입 경로를 여러 개 두는 것은 "rarely a good idea"). — [NN/g Progressive Disclosure](https://www.nngroup.com/articles/progressive-disclosure/)

### Inferences
- 칸의 값 옆에 건수를 작은 숫자로 붙이면(예: "재벌 3세 · 214건") 그 선택지가 흔한 것인지 드문 것인지 바로 읽힌다. 건수는 가중치 추출의 근거로도 쓰인다.
- 드릴다운 내용의 추정안: 대표 사례 3~5개(작품 제목, 한 줄 요약, 출처 링크), 전체 건수, 자료 출처별 건수. 사례 전체를 처음부터 화면에 넣지 않고 "더 보기"로 나눈다.
- 근거 사례의 글은 선택지 본체보다 용량이 훨씬 크다. 따라서 선택지 데이터와 근거 데이터를 다른 파일로 나누고, 근거는 칸을 눌렀을 때만 불러오는 구성이 용량 면에서 유리하다(5번 항목 참조).

### Gaps
- 선택지를 누르면 실제 사례가 나오는 드릴다운을 갖춘 생성기·조합 도구의 구체 사례는 이번 조사에서 확인하지 못했다. (미확인: TV Tropes처럼 트로프마다 작품 사례 목록을 두는 구조가 가장 가까운 예이지만 페이지를 읽지 않았다.)

## 5. 단일 HTML 파일에 데이터를 넣는 방법

### Takeaway
`file://`로 연 페이지에서는 `fetch`로 옆의 JSON 파일을 읽을 수 없다. 데이터는 HTML 안에 직접 넣거나, 옆에 둔 `.js` 파일을 `<script src>`로 불러오는 방식으로 넣어야 한다. 수 MB의 데이터는 자바스크립트 객체가 아니라 `JSON.parse('…')` 문자열 형태로 넣으면 해석이 더 빠르다.

### Cited Findings
- "CORS requests may only use the HTTP or HTTPS URL scheme". `file:///`로 연 페이지에서 `fetch()`, `XMLHttpRequest`, 웹 폰트, WebGL 텍스처, XSL 스타일시트 요청이 이 오류로 실패한다. Firefox와 Chrome을 포함한 많은 브라우저가 이제 모든 로컬 파일을 불투명 출처(opaque origin)로 다룬다. 계기는 CVE-2019-11730이다. 권장 해결책은 로컬 서버를 띄우는 것이다. — [MDN, CORS request not HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors/CORSRequestNotHttp)
- `JSON.parse`로 문자열을 해석하는 방식이 같은 내용의 객체 리터럴보다 V8에서 1.7배 빠르고, 다른 주요 엔진에서도 빠르다. "A good rule of thumb is to apply this technique for objects of 10 kB or larger." 형태는 `const data = JSON.parse('{"foo":42}');`이다. 문자열을 한 번만 해석할 때 유효하다. — [V8 블로그, The cost of JavaScript in 2019](https://v8.dev/blog/cost-of-javascript-2019)
- `<input type="file">`을 쓰면 서버에 올리지 않고도 자바스크립트가 사용자가 고른 파일을 읽을 수 있다. — [Simon Willison, HTML tools](https://simonwillison.net/2025/Dec/10/html-tools/)

### Inferences
- 옆에 둔 `data.js`(내용: `window.DATA = JSON.parse('…')`)를 `<script src="data.js">`로 불러오는 방식은 `file://`에서도 동작한다고 본다. MDN이 나열한 차단 대상(fetch, XHR, 폰트, WebGL, XSL)에 일반 스크립트 태그가 없기 때문이다. 다만 이번 조사에서 이를 명시한 문서는 읽지 못했으므로 실제 브라우저에서 확인해야 한다. (미확인: `<script type="module">`과 `import`는 `file://`에서 막힌다고 알려져 있으므로 모듈 방식은 피한다.)
- 세 방식의 비교(추정):
  - HTML 안에 직접 넣기: 파일 하나만 옮기면 되고 가장 단순하다. 단점은 데이터를 갱신할 때마다 HTML 전체를 다시 만들어야 하고, 파일이 커지면 AI 코딩 도구가 HTML을 읽고 고칠 때 데이터까지 읽게 되어 느려지거나 실패할 수 있다는 점이다.
  - 옆의 `data.js`를 스크립트 태그로 불러오기: 화면 코드와 데이터가 나뉘어, JSONL에서 `data.js`를 만드는 변환 스크립트만 다시 돌리면 데이터가 갱신된다. 폴더째로 옮겨야 한다는 점이 단점이다. 비개발자가 AI 도구로 유지하기에는 이 방식이 가장 알맞다.
  - 파일 선택 창으로 JSONL을 직접 읽기: 변환 과정이 필요 없지만 열 때마다 파일을 골라야 한다.
- JSONL은 그대로 스크립트로 불러올 수 없으므로, JSONL을 `data.js`로 바꾸는 작은 변환 스크립트(Python 또는 Node)가 필요하다. 이때 뷰어에 필요한 필드만 남기고 선택지별 건수를 미리 계산해 두면 용량이 줄어든다.
- 용량 추정: 선택지 3만 개에 선택지당 100~200바이트라면 3~6MB이다. 근거 사례 글을 모두 포함하면 수십 MB가 될 수 있으므로 근거는 칸별 파일(`evidence_세계관.js` 등)로 나누고, 필요할 때 스크립트 태그를 동적으로 추가해 불러오는 방식이 알맞다.

### Gaps
- 수 MB의 JSON을 HTML이나 `.js`에 넣었을 때의 실제 로딩 시간을 측정한 자료는 찾지 못했다. V8 글은 상대 속도(1.7배)만 제시한다. 실제 데이터로 5MB, 20MB 파일을 만들어 여는 시간을 재 보는 것이 확실하다.
- Firefox의 `privacy.file_unique_origin` 설정과 적용 버전은 MDN 해당 페이지에 나오지 않아 확인하지 못했다.
- 일반 `<script src>`가 `file://`에서 허용된다는 점을 명시한 공식 문서는 읽지 못했다.

## 6. 저장한 조합과 잠금 상태를 유지하는 방법

### Takeaway
`localStorage`는 출처당 5MiB까지이고, `file://`에서의 동작은 표준이 정하지 않아 브라우저와 버전에 따라 다르다. 따라서 `localStorage`는 편의용으로만 쓰고, 저장한 조합은 JSON 파일로 내보내고 다시 불러오는 기능을 반드시 함께 둔다.

### Cited Findings
- "Browsers can store up to 5 MiB of local storage, and 5 MiB of session storage per origin." 한도를 넘으면 `QuotaExceededError`가 발생하므로 `try...catch`로 처리해야 한다. — [MDN, Storage quotas and eviction criteria](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria)
- Safari는 교차 사이트 추적 방지가 켜져 있을 때, 최근 7일간 브라우저를 사용하는 동안 사용자 상호작용이 없던 출처의 스크립트 생성 데이터를 삭제한다. — [MDN, Storage quotas and eviction criteria](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria)
- `file://`에서의 `localStorage` 동작은 표준에 정의되어 있지 않다. Firefox는 92 버전부터 파일 URL마다 다른 출처로 다뤄, 같은 폴더의 다른 파일과 저장소를 공유하지 않는다는 보고가 있다. Chrome과 Safari는 경로 기준으로 다룬다는 설명과 동작이 일관되지 않다는 보고가 함께 있다. (검색 요약, 버그 보고와 메일링 리스트 기준이어서 오래된 정보일 수 있음) — [Mozilla Bugzilla 1730419](https://bugzilla.mozilla.org/show_bug.cgi?id=1730419), [Chromium blink-dev](https://groups.google.com/a/chromium.org/g/blink-dev/c/--KjSROtcMQ/m/C7Ce13NRnRgJ), [W3C 버그 11419](https://www.w3.org/Bugs/Public/show_bug.cgi?id=11419)
- MDN은 브라우저가 `file:` URL의 `localStorage` 처리 방식을 언제든 바꿀 수 있다고 경고한다. (검색 요약) — [MDN, Window: localStorage](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage)
- 서버 없이도 "store a lot of state directly in the URL"이 가능해 북마크와 공유에 쓸 수 있다. URL에 담기 어려운 큰 상태는 `localStorage`에 둔다. 브라우저 안에서 파일을 만들어 내려받게 할 수 있다. — [Simon Willison, HTML tools](https://simonwillison.net/2025/Dec/10/html-tools/)
- URL 길이 한도: Chromium은 프로세스 간 경계에서 2MB, Firefox는 기본 1MB(기록과 북마크는 2,000자)이다. Safari는 다루지 않았다. — [Simon Willison, URL limits investigation](https://simonwillison.net/2025/Dec/23/url-limits-investigation/)
- `file://` 문서는 보안 컨텍스트(secure context)로 분류된다. — [MDN, Secure contexts](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Secure_Contexts)

### Inferences
- `file://`에서는 HTML 파일의 이름을 바꾸거나 다른 폴더로 옮기면 `localStorage`에 둔 저장 조합이 보이지 않게 될 수 있다(Firefox 92 이후 동작에서 추정). 그래서 "저장 목록 내보내기(JSON)"와 "불러오기" 버튼이 필수이다.
- 저장 조합 수백 개는 5MiB 한도에 한참 못 미친다. 조합 하나를 선택지 ID 10여 개와 메모로 저장하면 1KB 이하이기 때문이다. 선택지의 글 전체가 아니라 ID만 저장하는 것이 전제이다.
- URL 해시에는 "칸별 선택지 ID + 잠금 여부 + 시드"만 담으면 수백 자에 그치므로 길이 한도는 문제가 되지 않는다. 다만 데이터 파일이 갱신되어 ID가 바뀌면 예전 링크가 깨지므로, 선택지 ID는 순번이 아니라 내용에서 만든 고정 ID(예: 칸 이름 + 값의 해시)여야 한다.
- 내보내기 형식의 추정안: JSON은 다시 불러오기와 스크립트 연동용, 마크다운은 사람이 읽거나 LLM에 붙여 넣는 용도이다. 구현은 문자열을 `Blob`으로 만들어 `download` 속성이 있는 링크로 내려받는 방식이 일반적이다(미확인: 해당 API 문서는 이번에 읽지 않았다).
- `file://`가 보안 컨텍스트이므로 클립보드 쓰기 API(`navigator.clipboard.writeText`)도 버튼 클릭 시 동작할 것으로 본다(미확인: 클립보드 API 문서와 실제 `file://` 동작은 확인하지 않았다).

### Gaps
- 2026년 현재 Chrome과 Safari가 `file://`의 `localStorage`를 정확히 어떻게 나누는지에 관한 최신 공식 문서는 찾지 못했다. 사용자가 쓰는 브라우저에서 직접 시험해야 한다.
- Safari의 7일 삭제 규칙이 `file://` 페이지에도 적용되는지는 확인하지 못했다.
- 해시를 압축하는 라이브러리(lz-string 등)는 확인하지 못했고, ID만 담는다면 필요하지 않다고 본다.

## 7. 무작위 추출의 구현 방식(가중치, 시드, 최근 선택지 피하기)

### Takeaway
`Math.random()`은 시드를 줄 수 없으므로, 같은 조합을 다시 만들려면 mulberry32 같은 작은 시드 난수 함수를 써야 한다. 같은 선택지가 자주 반복되는 문제는 "섞은 주머니(shuffle bag)" 방식으로 줄인다.

### Cited Findings
- `Math.random()`에는 시드를 줄 수 없어 같은 순서를 다시 만들 수 없다. mulberry32는 몇 줄짜리 시드 난수 함수로 널리 쓰이고, seedrandom 라이브러리도 있다. (검색 요약) — [bryc/code PRNGs](https://github.com/bryc/code/blob/master/jshash/PRNGs.md), [Emanuele Feronato](https://emanueleferonato.com/?p=15615), [seedrandom](https://github.com/gre/seedrandom)
- 섞은 주머니 방식: 원하는 비율만큼 값을 주머니에 넣고 섞은 뒤 하나씩 꺼내며, 다 꺼내면 다시 채운다. 가중치는 같은 값을 여러 개 넣는 것으로 표현한다. 독립 추출은 결과가 고르게 나오도록 조정하지 않으므로 같은 값이 몰려 나올 수 있다. — [Envato Tuts+, Shuffle Bags](https://code.tutsplus.com/shuffle-bags-making-random-feel-more-random--gamedev-1249t)
- 중복이 없는 주머니에서도 다시 채우는 경계에서는 같은 항목이 연달아 나올 수 있다. (검색 요약) — [bevy_shuffle_bag](https://raw.githubusercontent.com/janhohenheim/bevy_shuffle_bag/main/readme.md)
- Perchance는 `^숫자` 가중치와 `consumableList`(뽑은 항목을 목록에서 빼는 방식)를 제공한다. (검색 요약) — [Lemmy 게시글](https://lemm.ee/post/11041605)

### Inferences
- 가중치 추출의 일반 구현은 가중치를 차례로 더한 누적 합 배열을 만들고, 0과 전체 합 사이의 난수가 어느 구간에 드는지 찾는 방식이다(미확인: 이번 조사에서 이 방식을 설명한 출처는 읽지 못했다. 널리 쓰이는 기본 방식이라는 조사자의 지식에 근거한다). 선택지가 수만 개여도 칸마다 한 번 계산해 두면 충분히 빠르다.
- 가중치를 건수 그대로 쓰면 흔한 선택지만 계속 나온다. 화면에 "흔한 것 위주 ↔ 드문 것 위주" 슬라이더를 두고, 가중치를 건수의 거듭제곱(지수 1 = 건수 비례, 0 = 균등, 음수 = 드문 것 우대)으로 바꾸는 방식이 조작하기 쉽다(추정).
- 시드 방식의 쓰임: 조합마다 시드 숫자를 기록하면 "시드 + 잠금 상태 + 데이터 버전"으로 같은 조합을 다시 만들 수 있다. 다만 데이터가 바뀌면 같은 시드라도 결과가 달라지므로, 저장할 때는 시드가 아니라 선택지 ID 자체를 저장하는 편이 안전하다. 시드는 URL을 짧게 만드는 용도 정도로만 쓴다.
- 최근 선택지 피하기의 추정안: 칸마다 최근 N번 나온 선택지 ID를 기억하고 추출 대상에서 잠시 빼거나, 칸별로 섞은 주머니를 쓴다. 선택지가 수천 개인 칸에서는 반복이 드물기 때문에, 선택지가 수십 개뿐인 칸(줄거리 구조 등)에만 적용해도 충분하다.

### Gaps
- 누적 합 방식과 별칭(alias) 방식 같은 가중치 추출 알고리즘을 설명한 출처는 확보하지 못했다.

## 8. 순수 HTML·CSS·JavaScript와 가벼운 라이브러리(Alpine.js·Vue)의 비교

### Takeaway
AI 코딩 도구로 만드는 단일 파일 도구에는 빌드 과정이 없는 방식이 권장된다. 인터넷 없이 더블 클릭으로 여는 조건까지 고려하면 순수 HTML·CSS·JavaScript가 가장 안전하다.

### Cited Findings
- Simon Willison의 단일 파일 도구 지침: 자바스크립트와 CSS를 한 HTML 파일에 넣는다. 프롬프트에 "No React"를 넣는다("JSX requires a build step"). 외부 라이브러리는 cdnjs나 jsDelivr에서 버전을 고정한 주소로 불러온다. 도구는 몇백 줄 규모로 유지한다("A few hundred lines means the maintainability of the code doesn't matter too much", LLM이 읽고 다시 쓰기 쉽기 때문). 복잡해지면 스스로 시험할 수 있는 코딩 에이전트로 옮긴다. 프롬프트와 대화 기록을 남겨 둔다. — [Simon Willison, HTML tools](https://simonwillison.net/2025/Dec/10/html-tools/)
- Alpine.js는 `<head>`에 `defer` 속성을 붙인 스크립트 태그 하나로 설치한다. 공식 문서는 이 방식을 "by far the simplest way to get started"라고 하고, 운영 환경에서는 CDN 주소에 버전을 고정하라고 권한다. 모듈 방식은 npm 설치와 번들이 필요하다. — [Alpine.js Installation](https://alpinejs.dev/essentials/installation)

### Inferences
- CDN에서 라이브러리를 불러오면 인터넷이 없을 때 뷰어가 열리지 않는다. 오프라인에서도 쓰려면 라이브러리 파일을 폴더에 함께 두거나 HTML 안에 넣어야 한다. 순수 자바스크립트에는 이 문제가 없다.
- 이 뷰어의 화면 갱신은 "상태 객체 하나(칸별 값, 잠금, 저장 목록) → 화면 전체를 다시 그리는 함수 하나"로 충분히 처리된다. 칸이 10여 개인 화면은 매번 전체를 다시 그려도 느리지 않으므로, 반응형 라이브러리의 이점이 크지 않다(추정).
- 유지 보수 면의 비교(추정): 순수 자바스크립트는 의존성이 없어 몇 년 뒤에도 그대로 열리고, AI 도구가 별도 지식 없이 고칠 수 있다. Alpine.js는 HTML 속성에 동작을 적어 코드가 짧아지지만, 기능이 늘면 속성 안의 식이 길어져 읽기 어려워진다. Vue는 빌드 없이도 쓸 수 있으나 이 규모에는 과하다.
- 규모 관리: 기능(잠금, 기록, 저장, 필터, 근거 패널, 내보내기)을 모두 넣으면 몇백 줄을 넘어 1,000줄 이상이 될 가능성이 높다. 이 경우 파일을 `viewer.html`(구조), `viewer.css`, `viewer.js`, `data.js`로 나누어도 스크립트 태그와 링크 태그로 불러오면 `file://`에서 열 수 있다(5번 항목의 미확인 전제와 같다). 데이터를 HTML에서 분리하는 것이 AI 도구로 수정할 때 가장 큰 도움이 된다.

### Gaps
- 비개발자가 AI 코딩 도구로 유지하는 조건에서 순수 자바스크립트와 Alpine.js·Vue를 직접 비교한 자료는 찾지 못했다. 위 비교는 추정이다.
- Alpine.js와 petite-vue의 파일 크기는 확인하지 못했다.

## 9. 조합 결과를 LLM에 넘겨 줄거리 초안을 받는 연결 방식

### Takeaway
가장 단순하고 안전한 방식은 "프롬프트 복사" 버튼이다. 브라우저에서 API를 직접 부를 수는 있지만 API 키가 노출되므로, 키를 HTML에 넣지 않고 사용자가 입력한 키를 브라우저 저장소에만 두는 경우에 한해 쓸 수 있다.

### Cited Findings
- 단일 파일 도구에서는 복사와 붙여넣기를 입출력으로 쓰고 "Copy to clipboard" 버튼을 두는 방식이 권장된다. — [Simon Willison, HTML tools](https://simonwillison.net/2025/Dec/10/html-tools/)
- OpenAI, Anthropic, Gemini의 API는 CORS를 지원해 브라우저에서 직접 부를 수 있다. 그러나 "if you bake that key into your visible HTML anyone can steal it"이므로, 키는 사용자가 입력하게 하고 `localStorage`에 둔다. — [Simon Willison, HTML tools](https://simonwillison.net/2025/Dec/10/html-tools/)
- Anthropic API를 브라우저에서 부르려면 `anthropic-dangerous-direct-browser-access: true` 헤더를 넣어야 하고, 이 방식은 API 키를 노출하므로 강하게 비권장된다. 자기 키를 자기가 쓰는 도구에는 쓸 수 있다. — [Simon Willison, 2024-08-23](https://simonwillison.net/2024/Aug/23/anthropic-dangerous-direct-browser-access)
- 헤더 없이 요청하면 "CORS requests must set 'anthropic-dangerous-direct-browser-access' header" 오류가 난다. (검색 요약) — [ChainForge 이슈 367](https://github.com/ianarawjo/ChainForge/issues/367)

### Inferences
- 연결 방식의 선택지(추정, 단순한 순서):
  1. 프롬프트 복사 버튼: 조합을 "세계관: …, 공: …, 수: …" 형태의 글로 만들고, 앞에 고정 지시문(분량, 형식, 4분 영상용 구성 등)을 붙여 클립보드에 넣는다. 사용자는 Claude 앱에 붙여 넣는다. 키와 비용 문제가 없고 구현이 가장 쉽다.
  2. 파일로 내보낸 뒤 Claude Code에서 읽기: 저장한 조합을 JSON이나 마크다운으로 내려받아 프로젝트 폴더에 두고, Claude Code에 "이 조합으로 줄거리 초안을 써 줘"라고 요청한다. 여러 조합을 한꺼번에 처리하기 좋다. 브라우저가 내려받는 위치는 기본적으로 다운로드 폴더이므로 파일을 옮기는 단계가 생긴다.
  3. 로컬 스크립트 연동: 내보낸 JSON을 읽어 API를 부르고 결과를 파일로 저장하는 스크립트를 따로 둔다. 키는 스크립트 쪽 환경 변수에만 있으므로 노출 문제가 없다.
  4. 브라우저에서 API 직접 호출: 화면 안에서 바로 초안을 받을 수 있지만, 키를 입력해 브라우저 저장소에 둬야 한다. `file://`에서 `localStorage`가 불안정하다는 점(6번 항목)과 키 노출 위험을 함께 고려해야 한다.
- 근거 사례를 프롬프트에 함께 넣는 선택 사항을 두면(선택지마다 대표 사례 1~2개), LLM이 그 트로프가 실제로 어떻게 쓰였는지를 참고할 수 있다. 다만 프롬프트가 길어진다.
- 프롬프트 틀(지시문)은 코드에 박아 두지 말고 화면에서 고칠 수 있는 글 상자로 두면, 사용자가 개발 없이 지시문을 다듬을 수 있다.

### Gaps
- `file://` 페이지에서 Anthropic API를 직접 부를 때의 실제 동작(출처가 `null`로 전달되는 경우의 CORS 처리)은 확인하지 못했다.
- Anthropic 공식 문서에서 브라우저 직접 호출의 보안 지침을 서술한 페이지는 이번 조사에서 읽지 못했다.
- 조합형 생성기와 LLM을 연결한 기존 도구 가운데 설계가 공개된 사례는 Reedsy(서버 쪽 AI 생성)뿐이었고, 내부 연결 방식은 공개되어 있지 않다.

## 10. 조합 도구를 오래 쓸 때 필요한 기능

### Takeaway
오래 쓰는 데 필요한 기능을 다룬 자료는 거의 없었다. 확인한 것은 저장 목록 패널, 브라우저 저장, 날짜가 붙은 생성 기록 정도이고, 나머지는 추정으로 정리했다.

### Cited Findings
- Story Shack은 저장한 항목을 "saved ideas panel"에서 모아 보고, 계정을 만들면 기기 간에 동기화한다. — [The Story Shack](https://thestoryshack.com/tools/litrpg-name-generators/)
- Coolors는 저장한 팔레트를 사이드바에 두고, 수정하면 새 사본으로 저장한다(원본이 덮어쓰이지 않음). — [MakeUseOf](https://www.makeuseof.com/how-to-use-coolors-palette-inspiration/)
- fantasy-gen은 생성한 항목 전체를 생성 날짜와 함께 기록한다. (검색 요약) — [GitHub fantasy-gen](https://github.com/Quzzar/fantasy-gen)
- Safari는 7일간 상호작용이 없던 출처의 스크립트 생성 데이터를 삭제할 수 있다. — [MDN, Storage quotas and eviction criteria](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria)

### Inferences
- 오래 쓸 때 필요한 기능의 추정 목록:
  - 저장 조합의 상태 구분: 후보 / 줄거리 작성 중 / 영상 제작 완료. 제작 완료한 조합에는 영상 제목과 주소, 제작 날짜를 적는 칸을 둔다.
  - 별점과 메모: 조합마다 별점(또는 좋음·보통 두 단계)과 한 줄 메모를 둔다.
  - 사용 이력 반영: 이미 영상으로 만든 조합에 쓴 선택지는 가중치를 낮추거나 "사용함" 표시를 붙여 비슷한 영상이 반복되지 않게 한다.
  - 선택지 숨김: 마음에 들지 않는 선택지를 "다시 나오지 않게" 숨긴다. 숨김 목록은 데이터 파일이 아니라 사용자 상태(브라우저 저장소와 내보내기 파일)에 둔다. 그래야 데이터를 다시 만들어도 숨김이 유지된다.
  - 선택지 추가: 직접 떠올린 선택지를 칸에 추가한다. 이것도 사용자 상태에 두고 "직접 추가" 표시를 붙인다.
  - 백업: 저장 조합, 숨김, 직접 추가, 금지 쌍, 메모를 한 JSON 파일로 내보내고 불러온다. Safari의 삭제 규칙과 `file://` 저장소의 불안정성 때문에 정기적인 내보내기가 사실상 유일한 영구 보관 수단이다.
  - 데이터 버전 표시: `data.js`에 생성 날짜와 건수를 넣어 화면 구석에 보여 주면, 어느 자료로 뽑은 조합인지 추적할 수 있다.
- 사용자 상태와 원본 데이터를 분리하는 구조(원본 `data.js`는 읽기 전용, 사용자가 바꾼 것은 모두 별도 상태 파일)가 오래 쓰는 도구의 핵심 원칙이다(추정).

### Gaps
- 생성기·조합 도구의 장기 사용 기능(사용 기록, 별점, 결과물과의 연결)을 다룬 연구나 제작자의 설계 글은 찾지 못했다.
- Notion·Airtable로 아이디어 조합과 제작 이력을 함께 관리한 사례는 확인하지 못했다.
