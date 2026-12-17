# 조합식 스토리 생성 방법론 (칸에 든 선택지를 어떻게 조합해야 쓸 만한 아이디어가 나오는가)

조사 기준 시점: 2026년 12월. 조사 방법에 대한 주의: 아래 "Cited Findings"의 상당수는 검색 결과 요약에서 확인한 내용이다. 원문 전체를 직접 연 것은 Story Engine Deck 공식 튜토리얼, Alyssa Jarrett의 트로프 조합 글, Emily Short의 블로그 글, 위키백과 형태 분석 항목 4건이다. Ritchey 논문 2건(swemorph.com, philarchive.org)과 Perchance 공식 튜토리얼은 접속이 거부되어 원문을 확인하지 못했다. 원문 미확인 항목에는 "(검색 요약)"이라고 표시했다.

## 1. 형태 분석법(Zwicky의 morphological analysis)과 교차 일관성 평가(CCA)

### Takeaway
형태 분석법은 문제를 여러 칸(매개변수)으로 나누고 칸마다 선택지를 나열한 표(형태 상자)에서 칸마다 하나씩 골라 조합을 만드는 방법이며, 사용자가 만들려는 도구와 구조가 같다. 엉터리 조합을 막는 핵심 장치는 교차 일관성 평가로, 선택지를 "두 개씩 짝지어" 함께 있을 수 있는지 미리 표시해 두고 모순되는 짝이 든 조합을 통째로 제외한다.

### Cited Findings
- 형태 분석법(일반 형태 분석, GMA)은 수치로 나타낼 수 없는 다차원 복합 문제의 가능한 해를 탐색하는 방법이며, 공학 설계·기술 예측·조직 개발·정책 분석에 쓰였다. 스위스 천체물리학자 프리츠 츠비키(Caltech)가 개발해 천문학과 제트·로켓 추진 체계에 적용했다. — [Wikipedia: Morphological analysis (problem-solving)](https://en.wikipedia.org/wiki/Morphological_analysis_(problem-solving))
- 형태 상자의 예: 빵을 밀가루·발효 방식·모양·껍질·첨가물·굽는 방식 6개 칸으로 나누고 칸마다 선택지 4개를 두면, 칸마다 하나씩 골라 바게트나 올리브 치아바타 같은 특정 빵이 나온다. (6칸 × 4선택지면 조합 수는 4^6 = 4,096개로 계산된다. 이 수치는 계산값이며 원문에 적힌 숫자는 아니다.) — [Wikipedia: Morphological analysis (problem-solving)](https://en.wikipedia.org/wiki/Morphological_analysis_(problem-solving))
- 교차 일관성 평가(CCA)는 형태 상자 안에서 실제로 가능한 조합을 가려내고 비논리적인 조합을 제거한다. 칸(변수)의 수를 줄이지 않으면서 해 공간을 줄인다. — [Wikipedia: Morphological analysis (problem-solving)](https://en.wikipedia.org/wiki/Morphological_analysis_(problem-solving))
- Ritchey는 GMA를 "이산적인 범주 변수를 사용해 문제의 전체 구성(configuration) 집합을 찾아내고 조사하는, 컴퓨터 지원 비계량 모델링 방법"으로 정의하며, CCA는 서로 모순되는 조건이 든 구성을 걸러 내는 단계다. (검색 요약) — [Ritchey, General Morphological Analysis 개요 (PhilArchive)](https://philarchive.org/archive/RITGMA)
- CCA의 역할은 두 가지다. (1) 사용한 개념의 무결성과 명확성을 점검한다. (2) 큰 문제 공간을 다룰 수 있는 크기의 해 공간으로 줄인다. 방법은 교차 일관성 행렬로, 칸마다 "이 선택지 쌍이 공존할 수 있는가"를 기록한다. (검색 요약) — [Ritchey 2015, Acta Morphologica Generalis 4(2)](https://www.swemorph.com/pdf/amg-4-2-2015.pdf)
- 쌍별(2개씩) 이진 판정(가능/불가능)을 넘어서, 선택적으로 3개 조합을 평가하거나 가능/불가능 대신 단계가 있는 일관성 값을 쓰는 확장 방식이 제안되어 있다. (검색 요약) — [Kempf, 자를란트 대학 학사 논문](https://www.se.cs.uni-saarland.de/theses/JuliusKempfBA.pdf)
- 실무 적용 예: 팀이 조합을 상업적·운영상 양립 불가능성 기준으로 걸러 낸다. (검색 요약) — [Umbrex: Morphological Analysis](https://umbrex.com/resources/frameworks/problem-solving-frameworks/morphological-analysis/)

### Inferences
- 사용자의 도구에 그대로 옮기면 CCA는 "선택지 쌍 금지 목록"이 된다. 조합 전체(수천~수만 개)를 검사하지 않고 선택지 쌍만 검사하므로 작업량이 훨씬 적다. 예를 들어 칸 4개에 선택지가 각 10개면 조합은 10,000개지만 검사할 쌍은 칸 쌍 6개 × 100 = 600개다(계산값).
- 이야기에서는 "논리적으로 불가능한 짝"(예: 세계관이 현대 한국 회사인데 관계가 '황제와 호위무사')뿐 아니라 "가능하지만 재미가 없는 짝"도 있으므로, 가능/불가능 2단계보다 "금지 / 보통 / 잘 맞음" 3단계 값(자를란트 논문의 단계형 일관성 값)을 쓰는 편이 맞다. 3단계 값은 그대로 가중치로 쓸 수 있다.
- CCA의 첫째 역할(개념 점검)도 중요하다. 두 선택지가 맞는지 판단할 수 없다면 그 선택지의 뜻이 모호하다는 신호이므로 선택지 문구를 고쳐야 한다.
- 형태 상자를 완성한 뒤 "일부 칸을 고정하고 나머지 칸에서 남는 선택지를 본다"는 사용법은 사용자가 원하는 "일부 칸 고정 + 나머지만 바꾸기"와 같은 발상이다. Ritchey가 이를 "추론 모델(입력을 고정하면 가능한 출력이 남는다)"로 설명한다는 것은 기억에 의존한 내용이며 이번 조사에서 원문으로 확인하지 못했다(추정).

### Gaps
- Ritchey 원문 접속이 거부되어 모순의 3유형(논리적 모순, 경험적 제약, 규범적 제약) 구분, 문제 공간이 보통 몇 %로 줄어드는지에 대한 수치, GMA의 단계별 절차를 원문으로 확인하지 못했다. 이 3유형 구분은 Ritchey 문헌에 있는 것으로 기억하지만 출처를 붙일 수 없어 Gaps에 둔다.
- 형태 분석법을 "소설·영상 스토리 창작"에 직접 적용한 사례 문헌은 찾지 못했다. 디자인·제품 콘셉트 기획 적용은 교재에 흔하나 이번 조사에서 개별 출처를 확보하지 못했다.

## 2. 이야기를 조합 단위로 나눈 고전 체계(프로프, 폴티, 토비아스, Plotto)와 생성기 사례

### Takeaway
프로프의 기능과 폴티의 극적 상황은 "수가 적고 추상적인 단위"이고 Plotto는 "수가 많고 구체적인 조각"이다. 프로프를 구현한 생성기 연구(Gervás의 Propper 등)는 실제로 있으나, 기능 사이의 장거리 의존(앞에서 생긴 결핍이 뒤에서 해소되어야 함)을 처리해야 하고 범용 이야기 생성에는 이르지 못했다는 평가가 연구자 자신에게서 나온다.

### Cited Findings
- Pablo Gervás의 Propper는 프로프가 서술한 이야기 생성 절차를 컴퓨터로 구현한 시스템으로, 등장인물 기능(character function)을 구성 단위로 쓴다. (검색 요약) — [Gervás 2015, Cognitive Computation](https://link.springer.com/article/10.1007/s12559-015-9338-8)
- Gervás의 후속 연구는 "플롯 드라이버"(기능의 순서열)와 "파불라 생성기"(기능을 구체적 사건으로 채우는 단계)를 나누며, 기능의 순서와 의존 관계를 다룬다. (검색 요약) — [Gervás, ICCC 2025](https://computationalcreativity.net/iccc25/papers/iccc25-gervas2025adapting.pdf)
- 한 이야기 안의 등장인물 기능들은 동기와 지시 대상(누가 누구인가)에 관한 장거리 의존으로 서로 묶여 있어, 기능을 독립적으로 뽑아 나열할 수 없다. (검색 요약) — [Gervás 2013, CMN 워크숍](https://drops.dagstuhl.de/storage/01oasics/oasics-vol032-cmn2013/OASIcs.CMN.2013.106/OASIcs.CMN.2013.106.pdf)
- Gervás는 프로프 형식에 기반한 이야기 생성 시스템이 범용 이야기 생성 능력을 제공하는 데 이르지 못했다고 적었다. (검색 요약) — [Gervás, AISB50 논문](https://www.doc.gold.ac.uk/aisb50/AISB50-S04/AISB50-S4-Gervas-paper.pdf)
- ProtoPropp(Peinado·Gervás)는 다른 길을 택해, 프로프 방식으로 분석해 둔 기존 이야기 사례집에서 사례 기반 추론으로 플롯을 만든다. Lang의 Joseph, Turner의 MINSTREL은 프로프에서 느슨하게 영감을 받은 시스템이다. (검색 요약) — [A generative and case-based implementation of Proppian morphology](https://dh-abstracts.library.virginia.edu/works/7907)
- William Wallace Cook의 Plotto(1928)는 펄프 작가가 생각할 수 있는 플롯을 목록화한 책이며 플롯 수는 1,462개로 알려져 있다. — [The Marginalian: Plotto](https://www.themarginalian.org/2012/01/06/plotto/); 다른 수치로 "플롯 조각 1,852개"라고 적은 논문이 있다 — [AIIDE 논문 (AAAI)](https://ojs.aaai.org/index.php/AIIDE/article/download/12835/12682/16351). 두 수치의 차이는 세는 방식이나 판본 차이로 보이나 확인하지 못했다.
- Plotto의 핵심 공식은 "목적(Purpose)이 장애(Obstacle)에 막혀 갈등(Conflict)이 생긴다"이다. 프로프와 폴티가 소수의 상위 개념을 기술한 데 비해 Plotto는 훨씬 구체적인 조각을 많이 담고 있어 입자 크기가 다르다. (검색 요약) — [AIIDE 논문 (AAAI)](https://ojs.aaai.org/index.php/AIIDE/article/download/12835/12682/16351)
- Plotto는 무작위 생성기가 아니며 이야기를 대신 써 주거나 구조를 잡아 주지 않는다. 제안을 줄 뿐이고 사용자가 자기 이야기에 맞게 고쳐야 한다. (검색 요약) — [Wikipedia: Story generator](https://en.wikipedia.org/wiki/Story_generator)
- Plotto 본문을 XML로 옮긴 공개 저장소가 있어 생성기 재료로 쓸 수 있다. — [eykd/plottoxml](https://github.com/eykd/plottoxml)

### Inferences
- 사용자 도구에 주는 교훈은 두 가지다. (1) 줄거리 칸은 서로 독립인 칸이 아니다. "발단에서 생긴 문제 → 결말에서 그 문제의 해소"처럼 짝이 맞아야 하므로, 줄거리는 낱개 사건을 따로 뽑지 말고 "문제-해소가 이미 짝지어진 묶음"(플롯 틀)을 한 선택지로 넣는 편이 안전하다. (2) 선택지의 입자 크기는 프로프·폴티 수준(추상)과 Plotto 수준(구체) 중 하나로 통일해야 한다. 추상 단위는 어떤 세계관에도 붙지만 결과가 밋밋하고, 구체 단위는 생생하지만 다른 칸과 충돌이 잦다.
- Plotto의 "목적 + 장애 = 갈등" 공식은 4분 영상의 줄거리 칸을 "원하는 것 / 막는 것" 두 칸으로 쪼개는 근거로 쓸 수 있다.

### Gaps
- 폴티의 36가지 극적 상황과 토비아스의 20가지 플롯 자체의 목록·정의, 그리고 이를 직접 쓴 생성기 사례는 이번 검색에서 출처를 확보하지 못했다. 프로프의 기능이 31개라는 점, 폴티가 36개 상황을 제시했다는 점은 과제 설명에 주어진 전제이며 이번 조사에서 별도 출처로 재확인하지 않았다.
- Plotto의 A·B 조항 연결 방식(각 갈등 조각이 앞뒤로 이어질 수 있는 조각 번호를 지정하는 구조)은 기억하고 있는 내용이나 이번 조사에서 출처를 확인하지 못했다(추정). 사실이라면 "조건부 연결 규칙"의 가장 이른 사례다.

## 3. 이야기 생성 도구와 놀이 도구의 조합 방식(칸 수, 가중치, 조건부 규칙)

### Takeaway
도구는 세 부류로 나뉜다. (가) 칸이 없이 그림·낱말을 던져 주고 사람이 해석하는 도구(Story Cubes, 타로, Mythic의 의미 표), (나) 문장 틀의 빈칸에 품사별 카드를 끼우는 도구(Story Engine Deck), (다) 가중치와 조건식을 쓸 수 있는 프로그래밍형 생성기(Perchance). 엉터리 결과를 막는 장치는 대부분 "사람의 해석"과 "카드를 돌리거나 다시 뽑기"이며, 궁합 규칙을 기계적으로 넣을 수 있는 것은 Perchance류뿐이다.

### Cited Findings

#### 도구별 비교

| 도구 | 칸(슬롯) 구조 | 가중치·조건부 규칙 | 엉터리 방지 장치 |
|---|---|---|---|
| Rory's Story Cubes | 칸 구분 없음. 주사위 9개, 주사위마다 그림 6개, 총 54개 그림 | 없음(균등) | 사람의 해석. "나쁜 해석은 없다"는 규칙 |
| Story Engine Deck | 카드 5종(행위자, 동력, 닻, 갈등, 속성) | 없음(균등). 카드마다 단서 2개 또는 4개 중 고름 | 카드를 돌려 단서를 바꿈. 문장 틀이 문법을 보장 |
| Writer Emergency Pack | 칸 없음. 그림 카드 26장 + 짝이 되는 상세 카드 | 없음 | 막힌 원고에 질문을 던지는 용도라 조합하지 않음 |
| Fabula | 영웅의 여정 단계가 칸 | 확인 못 함 | 구조(단계 순서)가 고정 |
| 타로 플롯 | 스프레드의 자리(예: 영웅의 여정 12단계 = 12칸) | 없음(균등) | 자리의 뜻이 고정되어 있고 카드를 그 자리에 맞게 해석 |
| TV Tropes Pitch Generator | 문서 종류별 칸에서 무작위 선택(칸 수 확인 못 함) | 확인 못 함 | "전부 쓰거나 일부만 쓰라"는 안내 |
| Perchance | 사용자가 정의(목록과 하위 목록) | 있음. `^`로 가중치, `^[조건]`으로 조건부 가중치, 중복 없는 뽑기 | 조건식으로 궁합 규칙을 직접 구현 |
| Mythic GM Emulator | 예/아니오 운명표 + 사건 초점표(d100) + 의미 표 2개(d100 낱말 2개) | 있음. 혼돈 지수 1~9가 확률을 옮김 | 맥락에 맞춰 두 낱말을 해석. 맞지 않으면 다시 굴림 |
| Ironsworn 오라클 | 행동(Action) 표 + 주제(Theme) 표, d100 | 표 안의 범위 폭이 가중치 | "상황에 맞추기 어려우면 다시 굴린다"는 명시 규칙 |
| RanGen 플롯 생성기 | 시작·중간·끝 3칸 | 확인 못 함 | 제작자가 스스로 "일관된 플롯을 내기 어렵다"고 인정 |

- Story Cubes: 주사위 9개에 면마다 다른 그림이 있어 총 54개 그림이며, 한 번 굴릴 때 조합이 1,000만 개를 넘는다. 9개를 모두 굴려 "옛날 옛적에"로 시작해 9개 그림을 모두 잇는다. 변형 규칙으로 시작·중간·끝에 3개씩 나누는 방식, 3개를 먼저 굴려 주인공을 만든 뒤 9개로 그 주인공의 이야기를 짓는 방식이 있다. (검색 요약) — [Story Cubes 공식 규칙 PDF](https://www.zygomatic-games.com/wp-content/uploads/2020/02/storycubesclassic_en_rules.pdf); [Story Cubes Ways to Play](https://www.cadl.org/application/files/6615/7262/1456/Story_Cubes_Ways_to_Play.pdf)
- Story Engine Deck의 카드 5종: 행위자(Agent, 선택을 하는 인물), 동력(Engine, 동기와 관계), 닻(Anchor, 사물·장소·사건), 갈등(Conflict, 장애·대가·딜레마), 속성(Aspect, 다른 카드를 꾸미는 형용사). 카드마다 "단서(cue)"가 여러 개 있고(행위자·닻은 4개, 동력은 2개), 카드를 돌려 쓸 단서를 고른다. — [Story Engine Deck 공식 튜토리얼](https://storyenginedeck.com/tutorial)
- Story Engine Deck의 기본 조합 "이야기 씨앗"은 5종을 1장씩 써서 한 문장을 만든다. 예: "한 생존자가 타락한 낙원의 비밀을 폭로하고 싶어 하지만 그러면 공동체가 그를 버릴 것이다." — [Story Engine Deck 공식 튜토리얼](https://storyenginedeck.com/tutorial)
- Story Engine Deck의 복합 틀 3가지: "운명의 고리"(동력 카드 6장을 원형으로 놓아 인물들을 관계로 잇는다), "의지의 충돌"(10장, 두 문장. 두 인물이 같은 대상에 대해 양립할 수 없는 동기를 갖는다), "갈라진 영혼"(9장, 한 문장. 한 인물이 서로 다투는 두 동기 사이에서 골라야 한다. 이때 갈등 카드를 빼고 두 동기 사이의 선택 자체를 갈등으로 삼아도 된다). — [Story Engine Deck 공식 튜토리얼](https://storyenginedeck.com/tutorial)
- Story Engine Deck은 총 180장(종류별 36장)이라는 설명이 있고, 제작자 조언으로 속성 카드는 낱말의 분위기가 서로 크게 다를 때 잘 작동한다고 한다. (검색 요약) — [Story Engine Deck: Guide to Card Creation](https://storyenginedeck.com/blogs/news/guide-to-card-creation)
- Writer Emergency Pack(John August)은 그림 카드 26장으로 이루어지며 카드마다 막힌 곳을 푸는 아이디어가 하나씩 있고, 그림 카드마다 더 구체적인 제안을 담은 상세 카드가 짝으로 있다. XL판은 52장이다. (검색 요약) — [johnaugust.com: Writer Emergency Pack](https://johnaugust.com/writer-emergency-pack); [No Film School: Writer Emergency Pack XL](https://nofilmschool.com/john-august-writer-emergency-pack-xl)
- Fabula(Matteo di Pascale, 출판사 Sefirot)는 영웅의 여정에 기반한 소설가·시나리오 작가용 아날로그 틀이다. 어린이판은 34장이다. (검색 요약) — [Kicktraq: Fabula Storytelling Cards](https://www.kicktraq.com/projects/1015648452/fabula-storytelling-cards/); [Fabula Deck for Kids](https://schoolreadinglist.co.uk/resources/fabula-deck-for-kids/)
- 타로: 영웅의 여정 12단계마다 한 장씩 12장을 뽑는 방식이 쓰이고, Arwen Lynch는 단계마다 3장 읽기를 권한다. 영웅의 여정, Save the Cat 비트 시트, 3막 구조 등 어떤 플롯 구조든 스프레드(자리 배치)로 쓸 수 있다. Corrine Kenner의 Tarot for Writers(2009, Llewellyn)에 영웅의 여정과 프라이타크 피라미드에 기반한 스프레드가 있다. (검색 요약) — [DIY MFA: Tarot Cards for Storytellers Part 2](https://diymfa.com/writing/tarot-cards-for-storytellers-part-2); [Writers in the Storm: 3 Steps for Using Tarot in Your Writing](https://writersinthestormblog.com/2017/09/3-steps-for-using-tarot-in-your-writing/); [Aeclectic: Tarot for Writers 서평](https://www.aeclectic.net/tarot/books/for-writers/)
- TV Tropes Pitch Generator는 사이트의 문서들에서 무작위로 골라 피치 형태로 보여 주며, "요소를 전부 쓰거나 일부만 쓰라", "브레인스토밍의 출발점일 뿐 나머지는 당신 몫"이라고 안내한다. 같은 페이지가 Story Generator로 연결된다. (검색 요약) — [TV Tropes Pitch Generator](https://tvtropes.org/pmwiki/pitchgenerator.php)
- 다른 생성기(Film Crux)는 요소를 하나씩 눌러 마음에 들 때까지 그 요소만 바꾸게 한다. (검색 요약) — [No Film School: Film Crux Story Idea Generator](https://nofilmschool.com/Story-idea-generator)
- Seventh Sanctum은 1999년부터 운영된 무작위 생성기 모음 사이트이며(제작자 Steven Savage), 로맨스 플롯·커플 생성기도 있다. (검색 요약) — [Seventh Sanctum 소개](https://www.seventhsanctum.com/about.php); [Seventh Sanctum 글쓰기 생성기 목록](https://www.seventhsanctum.com/index-writ.php)
- RanGen 플롯 생성기는 시작·중간·끝 요소로 개요를 내며, 제작자는 이를 "아주 오래되고 미완성이며 제한적이고 대체로 상투적인 제안을 낸다", "시작·중간·끝이 말이 되는 일관된 플롯을 내게 하기가 까다롭다"고 적었다. (검색 요약) — [RanGen Plot Generator](https://rangen.co.uk/writing/plotgen.php); [RanGen 업데이트 글](https://www.rangen.co.uk/updates/the-plot-gen-gen-updates-2/)
- Perchance 문법(커뮤니티 글에서 확인, 공식 문서는 접속 거부): 항목 뒤에 `^숫자`로 가중치를 준다(예: `Human^1.5`, `Elf^0.2`). 항목 아래에 들여쓰기로 하위 목록을 둔다. `^[x == 'brownpinkBase']`처럼 조건식을 가중치 자리에 쓰면 조건이 참일 때만 그 항목이 후보가 된다. `consumableList`는 한 번 뽑은 항목을 목록에서 빼서 중복 없이 뽑게 하고(`[x = colors.consumableList, ''] [x.selectOne], [x.selectOne]`), `selectUnique(3)`은 서로 다른 항목 3개를 뽑는다. if/else 조건문도 쓸 수 있다. (검색 요약) — [Lemmy: Perchance 가중치 예시 글](https://lemmy.dbzer0.com/post/22597598); [Lemmy: consumableList 관련 글](https://thelemmy.club/post/27434708)
- Mythic GM Emulator: 운명표(Fate Chart)는 예/아니오 질문을 판정하며, 혼돈 지수(Chaos Factor, 1~9)가 높을수록 "예" 쪽으로 기운다. 백분율 주사위에서 같은 숫자 쌍이 나오고 그 숫자가 혼돈 지수 이하이면 무작위 사건이 생긴다. 사건 초점표(d100)가 사건의 종류(먼 곳의 사건, NPC 행동, 새 NPC 등)를 정하고, d100 낱말 표 2개에서 낱말 2개를 뽑아 초점과 맥락에 맞게 해석한다. (검색 요약, 판본마다 표 내용이 다름) — [Paul Walker: Rolling Without a GM](https://paulwalker71.substack.com/p/rolling-without-a-gm-when-mythic); [Old Hob's Game Room: Mythic RPG Project ch.6](https://oldhobsgameroom.blogspot.com/2025/04/mythic-rpg-project-chapter-6-randomness.html)
- Ironsworn: 행동(Action) 표와 주제(Theme) 표를 함께 굴려 낱말 쌍을 얻고 그것이 인물을 어떻게 움직이는지 상상한다. "대가를 치르다(Pay the Price)"는 (1) 가장 뻔한 부정적 결과를 고르거나 (2) d100 표를 굴리는 둘 중 하나이며, 결과를 상황에 맞추기 어려우면 다시 굴린다. (검색 요약) — [Ironsworn SRD](https://tedtschopp.github.io/Ironsworn-SRD/Ironsworn%20SRD.html); [Ironsworn: Pay the Price](https://celestialisle.pages.dev/systems/Ironsworn/Pay-the-Price)

### Inferences
- 사용자 도구에 가장 직접 옮길 수 있는 설계는 세 가지다. (1) Story Engine Deck의 "문장 틀": 뽑은 선택지를 낱말 묶음으로 보여 주지 않고 "[인물]이 [대상]을 [동기]하고 싶어 하지만 [갈등]" 같은 문장에 끼워 보여 주면 결과가 곧바로 로그라인 초안이 된다. (2) Perchance의 조건부 가중치: "세계관 칸이 X일 때만 이 관계 선택지가 후보가 된다"를 구현하는 표준 문법이 이미 있으므로 같은 구조(선택지마다 가중치 + 조건)를 데이터 형식으로 쓰면 된다. (3) Film Crux·Story Engine의 "한 요소만 다시 뽑기": 전체를 다시 굴리는 버튼과 칸 하나만 다시 굴리는 버튼을 따로 둔다.
- Story Engine Deck의 복합 틀 세 가지는 로맨스에 바로 쓸 수 있는 "관계 틀"이다. "의지의 충돌"은 두 주인공이 같은 대상을 두고 맞서는 구도, "갈라진 영혼"은 한 주인공이 사랑과 다른 무엇 사이에서 고르는 구도다. 칸을 뽑기 전에 "틀"을 먼저 뽑는 2단계 구조의 근거가 된다.
- Mythic의 혼돈 지수는 "무작위의 세기를 조절하는 다이얼"의 선례다. 사용자 도구에서는 "익숙함 ↔ 낯섦" 슬라이더(6번 항목 참조)로 옮길 수 있다.
- Ironsworn의 "가장 뻔한 것을 고르거나 굴린다 / 맞지 않으면 다시 굴린다"는 규칙은, 무작위 결과를 의무로 만들지 않는 것이 관행임을 보여 준다. 도구 화면에 "이 조합 버리기"와 "이 칸만 직접 고르기"가 있어야 한다.
- 조사한 도구 가운데 선택지 사이의 궁합을 미리 평가해 둔 것은 없었다(Perchance는 수단만 제공). 궁합 규칙은 형태 분석법의 CCA에서 가져와야 하는 부분이다.

### Gaps
- TV Tropes Story Generator의 칸 구성(설정, 플롯, 서사 장치, 주인공, 악당 등으로 알려져 있음)과 칸 잠금 기능 여부를 직접 확인하지 못했다.
- Perchance 공식 튜토리얼(perchance.org/tutorial)은 403으로 접속이 거부되어, 위 문법은 커뮤니티 글에 나온 예시에 근거한다.
- Plot Generator(plot-generator.org.uk)와 팬픽 프롬프트 생성기(AO3 계열)는 이번 검색에서 신뢰할 만한 설명 자료를 찾지 못했다.
- Fabula 일반판의 카드 수와 구성은 확인하지 못했다.
- Mythic과 Ironsworn은 공식 규칙서가 아니라 2차 자료로 확인했다.

## 4. 로맨스 장르의 트로프 조합(트로프 쌓기) 실무 지침

### Takeaway
작가들의 지침은 "트로프는 여러 개를 겹쳐 쓰는 것이 기본이며, 겹친 트로프가 같은 갈등을 함께 키울 때 잘 맞는다"로 모인다. 체계적인 궁합표는 찾지 못했으나, "한 트로프를 고르면 다른 트로프가 배제된다"는 충돌 사례는 확인된다.

### Cited Findings
- 한 이야기에 트로프를 하나만 써야 한다는 규칙은 없으며, 성공한 로맨스 작가들은 여러 트로프를 조합한다. (검색 요약. 아래 글 가운데 하나에서 나온 문장이며 정확한 페이지는 특정하지 못함) — [Reedsy: Romance Tropes](https://reedsy.com/blog/romance-tropes); [Kindlepreneur: List of Romance Tropes](https://kindlepreneur.com/list-of-romance-tropes/)
- 겹치기 예시: "까칠남/햇살남(grumpy/sunshine)"을 바탕으로 두고 그 위에 라이벌 관계와 계약 결혼을 얹는다. "강제 동거 + 침대가 하나뿐 + 원수에서 연인으로". "금지된 사랑 + 가짜 연애". (검색 요약, 정확한 페이지 미특정) — [Jericho Writers: 20 Powerful Romance Tropes](https://jerichowriters.com/20-powerful-romance-tropes-and-how-to-make-them-original/); [Dabble: Romance Tropes](https://www.dabblewriter.com/romance-tropes-the-heartbeat-of-a-genre/)
- "침대가 하나뿐" 같은 상황 설정 하나로 장편 전체를 세우지 말라는 조언이 있다. 그 상황을 어색하고 긴장되고 견딜 수 없게 만드는 무언가가 더 있어야 한다. (검색 요약, 정확한 페이지 미특정) — [Reedsy: Romance Tropes](https://reedsy.com/blog/romance-tropes)
- 이야기를 트로프에 억지로 맞추지 말고 트로프가 이야기의 자산이 되게 하라, 트로프의 비트를 기계적으로 찍지 말고 감정의 진실에 집중하라는 경고가 있다. (검색 요약, 정확한 페이지 미특정) — [Jericho Writers: 20 Powerful Romance Tropes](https://jerichowriters.com/20-powerful-romance-tropes-and-how-to-make-them-original/)
- Alyssa Jarrett가 꼽은 조합과 이유: (1) 원수에서 연인으로 + 까칠/햇살: 성격이 부딪쳐 긴장이 생긴다("땅콩버터와 잼이 아니라 기름과 물"). (2) 강제 동거 + 침대가 하나뿐: 서로에게서 도망칠 수 없어 불꽃이 튀고, 조연이 줄어든다. (3) 유명인 로맨스 + 혼합 매체 형식(타블로이드, 유출된 메일, 단체 대화방): 평판이 걸려 있어 몰입이 커진다. (4) 재벌 + 사내 연애. (5) 성 긍정 + 첫눈에 반함. — [Alyssa Jarrett: Romance Trope Combos I'm Most Thankful For](https://alyssajarrett.substack.com/p/romance-trope-combos-im-most-thankful)
- 충돌 사례: 같은 글에서 "정반대 끌림"을 선호하면 "재회(second chance)"와 "친구에서 연인으로"가 배제된다고 한다. 뒤의 둘은 신뢰와 존중에서 출발하기 때문이다. 또 트로프 이름은 유동적이어서, 핵심 긴장이 맞으면 독자가 같은 관계를 다른 이름으로 불러도 된다. — [Alyssa Jarrett: Romance Trope Combos I'm Most Thankful For](https://alyssajarrett.substack.com/p/romance-trope-combos-im-most-thankful)
- 한국어권: 웹소설 키워드는 장르·소재·주인공·분위기 등으로 나뉘며 두 주인공의 관계를 설명하는 "관계 키워드"가 따로 분류된다. 웹소설 키워드 정보를 수집해 주요 모티프와 트렌드를 파악한 연구, 학원 로맨스 웹드라마의 반복 클리셰를 기승전결 구조에 따라 목록화한 연구가 있다. (검색 요약) — [KoreaScience 논문 (2020)](https://koreascience.kr/article/JAKO202005653789483.pdf); [KoreaScience 논문 (2023)](https://koreascience.kr/article/JAKO202326257739383.pdf)

### Inferences
- 확인된 사례를 모으면 트로프는 역할이 서로 다른 세 종류로 나뉜다(이 분류는 조사자의 정리다). (가) 관계의 출발점을 정하는 트로프: 원수에서 연인으로, 친구에서 연인으로, 재회. 서로 배타적이므로 한 편에 하나만 뽑아야 한다. (나) 두 사람을 붙여 두는 상황 트로프: 강제 동거, 가짜 연애, 계약 결혼, 침대가 하나뿐. 출발점 트로프와 자유롭게 겹칠 수 있다. (다) 성격 대비 트로프: 까칠/햇살, 정반대 끌림. 인물 칸에 속한다.
- 따라서 "트로프"를 한 칸에 몰아넣고 2~3개를 무작위로 뽑으면 (가)끼리 충돌한다. 종류별로 칸을 나누고 (가) 1개 + (나) 1개 + (다) 1개를 뽑는 구조가 "잘 맞는 겹치기"를 자동으로 보장한다. 이는 형태 분석법에서 "같은 칸의 선택지는 서로 배타적이어야 한다"는 원칙과 같다.
- "같은 갈등을 함께 키우는가"라는 판정 기준은 CCA의 3단계 값을 매길 때 쓸 질문이 된다. 예: "가짜 연애 + 금지된 사랑"은 둘 다 "들키면 안 된다"는 한 갈등을 키우므로 "잘 맞음".
- 4분 영상에서는 "상황 하나로 장편을 세우지 말라"는 경고가 반대로 적용될 수 있다. 짧은 분량에는 상황 트로프 하나가 한 편의 뼈대로 충분할 가능성이 있다(추정, 근거 문헌 없음).

### Gaps
- 트로프 사이의 궁합과 충돌을 체계적으로 정리한 표나 지침은 찾지 못했다. 위 내용은 개별 작가의 선호와 작법 블로그의 예시다.
- BL·팬픽 분야에 특화된 트로프 조합 지침(AO3 태그 조합 관행 등)과 일본어 자료는 이번 조사에서 확보하지 못했다. 한국어 자료도 "키워드 분류"까지만 확인했고 조합 원리를 다룬 글은 찾지 못했다.
- 검색 요약에서 나온 일부 문장은 어느 페이지의 문장인지 특정하지 못했다(위에 표시).

## 5. 조합의 품질을 높이는 원리(대비, 아이러니, 익숙함 + 낯섦, 제약)

### Takeaway
가장 강한 실증 근거는 "대부분은 매우 관습적인 조합 + 낯선 조합을 조금 섞기"가 영향력이 가장 크다는 Uzzi 등의 연구(논문 1,790만 편)다. 제약과 창의성의 관계는 뒤집힌 U자 모양으로, 제약이 너무 없어도 너무 많아도 나쁘다. 로그라인 작법에서는 "아이러니"가 좋은 콘셉트의 필수 조건으로 꼽힌다.

### Cited Findings
- Uzzi·Mukherjee·Stringer·Jones(2013, Science 342)는 논문 1,790만 편을 분석해, 영향력이 큰 연구는 대부분 매우 관습적인 선행 연구 조합에 기반하면서 낯선 조합을 조금 주입한 것이라고 보고했다. 관습성과 참신함을 함께 갖춘 논문은 많이 인용될 가능성이 약 2배다. 참신함은 학술지 쌍이 우연 기대치보다 함께 인용되는 빈도(z 점수)로 측정했다. (검색 요약) — [Uzzi et al. 2013, Atypical Combinations and Scientific Impact](https://www.kellogg.northwestern.edu/faculty/uzzi/htm/papers/Science-2013-Uzzi-468-72.pdf); [Kellogg Insight: A Virtuous Mix Allows Innovation to Thrive](https://insight.kellogg.northwestern.edu/article/a_virtuous_mix_allows_innovation_to_thrive)
- Acar·Tarakci·van Knippenberg(2019, Journal of Management 45(1))의 문헌 검토는 제약을 투입·과정·산출 제약으로 분류하고, 제약이 창의성과 혁신에 뒤집힌 U자 효과를 갖는다고 제안한다. (검색 요약) — [Acar et al., Creativity and Innovation under Constraints (City Research Online)](https://openaccess.city.ac.uk/id/eprint/20459/)
- Blake Snyder(Save the Cat)는 이상적인 로그라인이 네 가지 요건을 갖춰야 한다고 했고, 제3자 요약에 따르면 그 넷은 분명한 주인공, 분명한 목표, 분명한 장애 또는 적대자, 그리고 아이러니(훅)다. 하이 컨셉은 잠재 관객에게 쉽게 피치할 수 있는 작품을 가리킨다. (검색 요약, 책 원문 미확인) — [Wikipedia 미러: Save the Cat!](https://wiki.riteme.site/wiki/Save_the_Cat); [Save the Cat: How and Why to Write a Good Logline](https://savethecat.com/tips-and-tactics/how-and-why-to-write-a-good-logline)
- Save the Cat 사이트는 장르를 "영화들이 어떻게 서로 다르면서 같을 수 있는가"라는 틀로 설명하며, 2차 자료는 이를 "관객은 순수한 새로움이 아니라 익숙한 설정의 새로운 변주를 원한다"로 풀이한다. (검색 요약) — [Save the Cat: What is Save the Cat?](https://savethecat.com/?p=18172)
- Story Engine Deck 제작자의 조언: 속성(형용사) 카드는 낱말의 분위기가 서로 크게 다를 때 잘 작동한다. 공식 예시도 "타락한 낙원"처럼 형용사와 명사가 어긋나는 조합이다. — [Story Engine Deck: Guide to Card Creation](https://storyenginedeck.com/blogs/news/guide-to-card-creation); [Story Engine Deck 공식 튜토리얼](https://storyenginedeck.com/tutorial)
- 생성기는 구체성에 반응한다. "악당"보다 "1920년대 역사 스릴러의, 매력적이고 지위에 집착하는 악당"이 생성기가 다루기 쉽다. (검색 요약) — [Reedsy: Writing Generators](https://reedsy.com/studio/generators/)
- Botelho의 이야기 생성 서베이는 시스템을 창의성의 종류(조합적, 탐색적, 변형적. Boden의 분류)로 나누고, 핵심 아이디어의 자율적 선택과 창의성 기준의 자율적 설계를 미해결 과제로 꼽는다. (검색 요약) — [Botelho, arXiv 2110.11167](https://arxiv.org/abs/2110.11167)

### Inferences
- Uzzi의 결과를 도구 규칙으로 옮기면 "칸 대부분은 잘 맞는 조합(가중치 높은 쌍)으로 뽑고, 딱 한 칸만 드문 선택지로 뽑는다"가 된다. 모든 칸을 균등 무작위로 뽑으면 낯선 것이 여러 개 겹쳐 이해하기 어려운 조합이 나오고, 모든 칸을 인기순으로 뽑으면 흔한 이야기만 나온다. 다만 Uzzi의 연구 대상은 과학 논문이므로 이야기 아이디어에 그대로 성립한다는 보장은 없다.
- 아이러니와 대비는 무작위에 맡기지 말고 칸의 구조로 강제할 수 있다. 예: 인물 칸을 "겉모습"과 "비밀/속사정" 두 칸으로 나누고, 선택지마다 성질 태그(강함/약함, 차가움/따뜻함 등)를 붙여 두 칸에서 반대 태그가 나오게 뽑는다. 두 주인공의 "결핍"과 "줄 수 있는 것"을 맞물리게 하려면 선택지에 같은 태그 체계를 쓰고 A의 결핍 태그 = B의 강점 태그가 되게 뽑는다. 이 구현 방식은 조사자의 제안이며 선례 문헌은 찾지 못했다.
- "의지의 충돌", "갈라진 영혼" 틀(3번 항목)은 갈등을 선택지로 뽑지 않고 구조에서 만들어 내는 방법이다. 갈등 칸을 따로 두는 것보다 "두 사람의 동기가 같은 대상에서 부딪치게" 뽑는 규칙이 더 인과가 있는 결과를 낸다.
- 뒤집힌 U자 결론은 고정 칸의 수에 적용된다. 고정이 전혀 없으면 결과가 흩어지고, 거의 다 고정하면 변주가 없다. 적정 지점은 문헌이 수치로 주지 않으므로 써 보면서 정해야 한다.

### Gaps
- 개념 혼성(conceptual blending, Fauconnier·Turner)과 Boden의 조합적 창의성 원전에 대한 출처는 이번 검색에서 확보하지 못했다. Boden의 3분류는 Botelho 서베이를 거쳐 간접 확인했다.
- "캐릭터의 겉모습과 비밀이 반대되게", "두 주인공의 결핍이 맞물리게"라는 규칙을 직접 다룬 작법 자료(예: 로맨스 작법의 상처·결핍 맞물림 논의)는 출처를 확보하지 못했다.
- Snyder의 로그라인 4요건과 "같지만 다르게"라는 문구는 책 원문으로 확인하지 못했다.
- 제약이 창의성을 높인다는 개별 실험 연구는 확인하지 못했고 문헌 검토 1건만 확인했다.

## 6. 동시 출현 빈도 가중치와 드문 조합 뽑기의 장단점, 참신함과 그럴듯함의 균형 연구

### Takeaway
자주 함께 나오는 조합에 가중치를 주면 그럴듯하지만 흔한 결과가 나오고, 드문 조합을 뽑으면 참신하지만 어긋날 위험이 커진다. 추천 시스템 분야는 이를 정확도와 "정확도 너머 지표"(참신함, 다양성, 뜻밖의 발견) 사이의 절충 문제로 다루며, 한쪽을 최적화하지 않고 받아들일 만한 균형점을 찾는 것이 일반적 결론이다.

### Cited Findings
- 추천 시스템 연구는 순수 정확도 중심에서 다양성·뜻밖의 발견(serendipity)·참신함·포괄 범위로 넓어졌으며, 재순위화(먼저 정확도로 후보를 뽑은 뒤 다양성·참신함 기준으로 다시 줄 세우기) 전략이 쓰인다. (검색 요약) — [Kaminskas & Bridge 2016 서베이 (UCC)](https://research.ucc.ie/en/publications/diversity-serendipity-novelty-and-coverage-a-survey-and-empirical/)
- 정확도와의 절충 때문에 두 가지를 모두 만족하는 알고리즘을 만들기 어렵고, 대부분의 알고리즘은 받아들일 만한 균형을 찾는다. 사용자 만족은 주관적이어서 오프라인 평가가 어렵다. (검색 요약) — [IEICE Transactions 서베이](https://global.ieice.org/en_transactions/information/10.1587/transinf.2017EDR0003/_pdf)
- 뜻밖의 발견(serendipity)은 참신함과 달리 관련성을 함께 요구한다. 목표는 "새롭고 예상 밖이면서도 관련 있는" 항목이다. 추천 시스템에서 이 개념의 정의에는 합의가 없다. (검색 요약) — [Fu, Niu, Maher 2023 서베이 (arXiv 2310.02294)](https://arxiv.org/abs/2310.02294v1)
- Uzzi 등은 조합의 참신함을 "우연 기대치보다 덜 함께 나오는 쌍"(z 점수)으로 정의했고, 관습적 조합 다수 + 비전형 조합 소수의 혼합이 가장 영향력이 컸다. (검색 요약) — [Uzzi et al. 2013](https://www.kellogg.northwestern.edu/faculty/uzzi/htm/papers/Science-2013-Uzzi-468-72.pdf)
- 이야기 생성 분야에서 신경망 방식은 기호 방식의 참신함 부족을 해결했지만 통제 가능성과 플롯 일관성을 잃는 대가가 따랐다. (검색 요약) — [Automatic Story Generation: Challenges and Attempts (arXiv 2102.12634)](https://ar5iv.labs.arxiv.org/html/2102.12634)
- Gervás(2009)의 서베이는 이야기 생성 시스템의 창의성을 이야기의 참신함과 사용자 관여 정도로 측정해 정리했다. (검색 요약) — [arXiv 2102.12634 안의 인용](https://ar5iv.labs.arxiv.org/html/2102.12634)

### Inferences
- 두 방식의 장단점 정리(조사자의 종합):

| 방식 | 장점 | 단점 |
|---|---|---|
| 동시 출현 빈도를 가중치로 사용 | 독자가 이미 좋아한다고 검증된 조합이 나옴. 궁합 규칙을 손으로 만들지 않아도 됨 | 인기 조합으로 쏠려 결과가 비슷해짐. 수집 자료의 편향(유행, 특정 플랫폼)을 그대로 물려받음. 자료가 적은 선택지는 거의 안 뽑힘 |
| 드문 조합을 일부러 뽑기 | 겹치지 않는 아이디어. 차별화 | 드문 이유가 "아무도 안 해 봐서"인지 "안 맞아서"인지 빈도만으로는 구분 못 함. 해석 부담이 큼 |

- 두 방식을 합치는 방법은 추천 시스템의 "재순위화"와 같다. 1단계에서 금지 쌍(CCA)으로 불가능한 조합을 거르고, 2단계에서 빈도 가중치로 후보 여러 개를 뽑고, 3단계에서 "이전에 쓴 조합과 얼마나 다른가"로 다시 줄 세워 보여 준다.
- "드문 조합"의 위험을 줄이려면 드문 것을 한 번에 한 쌍만 허용한다(5번 항목의 Uzzi 규칙). "익숙함 ↔ 낯섦" 슬라이더를 두면, 슬라이더가 가중치의 지수(가중치를 평평하게 하거나 뾰족하게 하는 값)를 조절하는 방식으로 구현할 수 있다. 언어 모델의 온도(temperature) 조절과 같은 원리다(구현 방식은 조사자의 제안).
- 수집 자료가 수십~수백 건 수준이면 동시 출현 빈도는 통계적으로 불안정하다. 초기에는 사람이 직접 매긴 3단계 궁합 값이 빈도보다 믿을 만하다(추정).

### Gaps
- 이야기·트로프 데이터(예: AO3 태그, 웹소설 키워드)의 동시 출현을 생성기의 가중치로 쓴 구체적 사례나 연구는 찾지 못했다.
- 계산적 창의성 분야에서 "참신함 × 가치(그럴듯함)"를 함께 측정하는 평가 틀(예: Ritchie의 기준)이 있는 것으로 알고 있으나 출처를 확보하지 못했다.

## 7. 조합 결과(키워드 묶음)를 줄거리로 발전시키는 절차

### Takeaway
확인된 절차는 모두 "한 문장 → 한 단락 → 인물 → 비트" 순서로 한 단계씩 불리는 방식이다. LLM을 쓸 때도 같은 순서를 단계별 프롬프트로 이어 붙이는(프롬프트 체이닝) 편이 한 번에 통째로 쓰게 하는 것보다 일관성이 높다고 보고되어 있다.

### Cited Findings
- 스노플레이크 방법(Randy Ingermanson)은 10단계 계획 절차다. 1단계는 한 문장 요약으로, 약 15낱말 길이이며 큰 그림과 개인의 이야기를 함께 묶어야 하고 "10초짜리 판매 도구"가 된다. 2단계는 그 문장을 한 단락으로 늘린다. 10단계가 초고 쓰기다. 단계는 지침이며 깨뜨릴 수 없는 규칙이 아니다. (검색 요약) — [Reedsy: Snowflake Method](https://reedsy.com/blog/snowflake-method); [Plottr: Snowflake Method Template](https://plottr.com/snowflake-method-project-template/); [Ingermanson, How to Write a Novel 발췌 PDF](https://www.advancedfictionwriting.com/wp-content/uploads/2017/07/Chapters-19-and-20-1.pdf)
- Dramatron(Mirowski·Mathewson 외, CHI 2023)은 사람이 준 로그라인 한 줄에서 출발해 인물 목록 → 플롯 → 플롯에 나온 장소 묘사 → 대사 순으로 생성한다. 프롬프트 체이닝으로 구조적 맥락을 쌓아 가며, 저자들은 이 방식이 "평평한" 순차 생성보다 이야기 일관성이 높다고 보고했다. 사용자는 어느 단계에서든 개입할 수 있고, 단계별로 다시 쓰기(rewrite)가 가능하다. (검색 요약) — [Mirowski et al., Co-Writing Screenplays and Theatre Scripts with Language Models (arXiv 2209.14958)](https://ar5iv.labs.arxiv.org/html/2209.14958); [google-deepmind/dramatron](https://github.com/google-deepmind/dramatron)
- Save the Cat 사이트는 장르별 로그라인 틀을 제공한다. — [Save the Cat: Your Logline Template for Each Genre](https://savethecat.com/genre/your-logline-template-for-each-save-the-cat-genre)
- Story Engine Deck은 조합을 만든 다음 단계를 "해석"으로 명시한다. 한 프롬프트가 여러 이야기를 암시하며, 예시로 "생존자 + 타락한 낙원" 조합을 "종말 이후 생존자가 어두운 비밀을 가진 피난처 공동체를 발견한다"로 풀이한다. — [Story Engine Deck 공식 튜토리얼](https://storyenginedeck.com/tutorial)
- Doshi·Hauser(2024, Science Advances 10, eadn5290)의 실험에서 LLM이 준 아이디어를 받은 작가의 단편은 더 창의적이고 잘 쓰였고 재미있다고 평가되었고 효과는 덜 창의적인 작가에게서 더 컸다. 그러나 AI 도움을 받은 이야기들은 서로 더 비슷해졌다. 참가자는 약 300명(전문 작가 아님), 평가자는 600명이다. (검색 요약) — [Doshi & Hauser 2024 (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11244532); [NPR 보도](https://www.npr.org/2024/07/12/nx-s1-5033988/research-ai-chatbots-creativity-writing)

### Inferences
- 사용자에게 맞는 절차(조사자의 종합):
  1. 조합 결과를 문장 틀에 끼워 한 문장(로그라인 초안)으로 만든다. Story Engine Deck의 "이야기 씨앗" 틀이나 Plotto의 "목적 + 장애" 틀을 쓴다. 문장이 만들어지지 않으면 그 조합은 버린다(1차 선별).
  2. 한 문장을 한 단락(시작, 전환점, 결말)으로 늘린다(스노플레이크 2단계).
  3. 두 주인공 각각의 "원하는 것, 두려워하는 것, 숨기는 것"을 한 줄씩 적는다.
  4. 4분 분량의 비트 목록(장면 5~8개 정도. 이 숫자는 조사자의 추정)으로 나눈다. 30초 트레일러는 1번의 한 문장과 아이러니가 드러나는 장면에서 뽑는다.
- LLM에 넘길 때는 Dramatron처럼 단계를 나눈다. 1단계 프롬프트에는 (가) 채널 고정 요소, (나) 이번 조합의 칸별 선택지, (다) 문장 틀, (라) "서로 다른 방향의 로그라인 5~6개"라는 요청을 넣고, 사람이 하나를 고른 뒤 다음 단계로 넘어간다. 한 번에 여러 안을 받아 고르는 방식은 사용자의 평소 작업 방식(5~6개 안 비교)과도 맞는다.
- Doshi·Hauser의 결과는 LLM이 같은 입력에 비슷한 답을 낸다는 경고다. 조합 도구는 이 문제의 보완책이 된다. LLM에 "BL 이야기 아이디어를 줘"라고 열어 두지 않고 매번 다른 조합을 입력으로 주면, 다양성은 조합에서 얻고 LLM은 조합을 인과가 있는 문장으로 잇는 데만 쓰게 된다. 여러 안을 받을 때는 "안마다 조합의 다른 칸을 중심에 두라"처럼 차이의 축을 지정한다(추정, 실증 근거는 확인하지 못함).

### Gaps
- 스노플레이크 3~9단계의 세부 내용은 원문으로 확인하지 못했다.
- "키워드 조합 → LLM → 여러 변형"이라는 흐름 자체를 평가한 연구, 그리고 여러 안의 다양성을 높이는 프롬프트 기법에 대한 실증 연구는 이번 조사에서 확보하지 못했다.
- 4분 길이 영상에 맞는 비트 수에 대한 근거 자료는 찾지 못했다(다른 조사 범위일 수 있음).

## 8. 조합식 생성의 한계와 보완 방법

### Takeaway
확인된 한계는 세 가지다. (1) 수학적으로는 다 다른데 사람 눈에는 다 같아 보이는 "오트밀 1만 그릇" 문제, (2) 시작·중간·끝이 인과로 이어지지 않는 나열, (3) 도구가 이야기를 대신 써 주지 않는다는 점. 보완의 공통 방향은 "차이가 결과에 실제로 영향을 주게 만들 것"과 "사람의 해석 단계를 절차에 넣을 것"이다.

### Cited Findings
- "오트밀 1만 그릇 문제"는 Kate Compton이 만든 말로, 절차적 생성 실무자 사이에서 가장 잘 알려진 표현 중 하나다. 생성 결과가 수학적으로는 고유하지만 지각적으로는 고유하지 않은 문제를 가리킨다. 귀리 알갱이의 위치와 방향이 모두 다른 오트밀 그릇은 엄밀히는 고유하지만 보는 사람에게는 그저 많은 오트밀이다. 처방은 "보는 사람이 결과물 사이의 차이를 알아볼 수 있어야 한다"는 지각적 차별화다. (검색 요약) — [Why Oatmeal is Cheap: Kolmogorov Complexity and Procedural Generation (arXiv 2305.02131)](https://ar5iv.labs.arxiv.org/html/2305.02131); [Compton, Practical Procedural Generation for Everyone (Game Developer)](https://gamedeveloper.com/design/practical-procedural-generation-for-everyone-)
- Emily Short는 생성된 글이 "절차적 오트밀"처럼 느껴지는 때는 그 변주가 수용자에게 아무 영향도 주지 않을 때라고 본다. 판정 기준은 생성이 "기계적인 무엇과 연결되어 있는가"다. 장식에 불과한 결과(하이쿠, 웃긴 마을 이름)는 영향이 없다는 것을 알아챈 순간 무시된다. 절차적 생성은 "콘텐츠를 설계하는 한 방법"이며 콘텐츠 설계를 대신하지 않고, 다른 방법만큼 노동이 들며 추상화 능력과 분명한 미적 목표가 필요하다. 플롯 생성은 글 생성보다 어려운 "전혀 다른 과제"다. — [Emily Short: Bowls of Oatmeal and Text Generation](https://emshort.blog/2016/09/21/bowls-of-oatmeal-and-text-generation/)
- 인과의 문제: 프로프 기능은 동기와 지시 대상에 관한 장거리 의존으로 묶여 있어 독립적으로 뽑을 수 없다. — [Gervás 2013](https://drops.dagstuhl.de/storage/01oasics/oasics-vol032-cmn2013/OASIcs.CMN.2013.106/OASIcs.CMN.2013.106.pdf). RanGen 제작자도 시작·중간·끝이 말이 되는 플롯을 무작위로 내기가 까다롭고 결과가 대체로 상투적이라고 인정한다. — [RanGen 업데이트 글](https://www.rangen.co.uk/updates/the-plot-gen-gen-updates-2/)
- 도구는 출발점일 뿐이라는 한계는 여러 도구가 스스로 밝힌다. Plotto는 이야기를 써 주거나 구조를 잡아 주지 않는다. — [Wikipedia: Story generator](https://en.wikipedia.org/wiki/Story_generator). TV Tropes는 "브레인스토밍의 출발점이며 나머지는 당신 몫"이라고 한다. — [TV Tropes Pitch Generator](https://tvtropes.org/pmwiki/pitchgenerator.php)
- 트로프의 비트를 기계적으로 찍지 말고 감정의 진실에 집중하라는 작법 경고가 있다. (검색 요약, 정확한 페이지 미특정) — [Jericho Writers: 20 Powerful Romance Tropes](https://jerichowriters.com/20-powerful-romance-tropes-and-how-to-make-them-original/)
- LLM 창작의 한계: 사람과 LLM의 다섯 문장 창작 이야기를 참신함·놀라움·다양성으로 비교한 연구는, LLM이 문체는 복잡하지만 창의성에서 평균적인 인간 작가에 못 미치는 경향이 있다고 보고했다. (검색 요약) — [Evaluating Creative Short Story Generation in Humans and LLMs (arXiv 2411.02316)](https://arxiv.org/html/2411.02316v2)

### Inferences
- 한계와 보완책의 대응(조사자의 종합):

| 한계 | 원인 | 보완 |
|---|---|---|
| 결과가 다 비슷해 보임 | 차이가 겉치레 칸(직업 이름, 장소 이름)에서만 생기고 이야기의 뼈대는 같음 | 뼈대를 바꾸는 칸(관계의 출발점, 갈등의 종류, 결말의 방향)을 따로 두고 이 칸이 반드시 바뀌게 함. 겉치레 칸만 다른 조합은 "같은 이야기"로 취급 |
| 인과 없는 나열 | 줄거리 조각을 서로 독립으로 뽑음 | 문제-해소가 짝지어진 플롯 틀을 한 단위로 뽑음. 문장 틀("…하고 싶어 하지만 …")에 끼워 인과 접속사를 강제 |
| 내적 동기가 빠짐 | 칸이 겉으로 보이는 설정(직업, 외모, 상황)뿐임 | 인물 칸에 "원하는 것", "결핍·상처", "숨기는 것"을 포함. 결핍이 상대의 강점과 맞물리게 뽑음(5번 항목) |
| 흔한 결과 | 인기 가중치 쏠림 | 드문 선택지를 한 칸만 허용. 사용 기록으로 중복 배제(9번 항목) |
| 해석 부담 | 조합은 낱말 묶음일 뿐임 | 해석 단계(한 문장 쓰기)를 절차에 넣고, 문장이 안 되면 버리게 함 |

- Emily Short의 기준을 영상 채널에 옮기면, 시청자가 차이를 알아보는 층은 썸네일·첫 장면·관계 구도다. 조합의 차이가 이 층에 드러나지 않으면 조합이 달라도 "같은 영상"으로 보인다(추정).

### Gaps
- "조합식 아이디어 도구를 쓴 작가의 결과물이 실제로 더 나은가"를 평가한 실증 연구는 찾지 못했다.
- 내적 동기 누락 문제를 직접 다룬 문헌은 확보하지 못했다. 위 표의 해당 줄은 조사자의 추론이다.

## 9. 여러 편을 계속 만들 때 겹치지 않게 관리하는 방법

### Takeaway
확인된 지침은 "시리즈 바이블에 고정 요소를 적어 두고, 정해진 에피소드 틀 안에서 내용을 변주한다"는 방송·유튜브 관행과, 뽑은 항목을 목록에서 빼는 "소모형 목록"이라는 생성기 기법 두 가지다. 사용한 조합의 기록과 변주 규칙에 관한 구체적 지침은 찾지 못했다.

### Cited Findings
- 시리즈 바이블은 에피소드 사이의 연속성·관례·규칙을 담는 참조 문서이며, 유튜브 시리즈용은 TV용보다 짧다(한 자료는 5~15쪽을 제안. 업계 표준이 아니라 이 자료의 제안). 고정 항목으로 에피소드 틀(모든 편이 따르되 변주가 있는 표준 구조), 진행자 페르소나, 시작과 끝인사 관례, 반복 코너를 든다. (검색 요약) — [Storyflow: How to Plan a YouTube Series with AI](https://storyflow.so/blog/how-to-plan-a-youtube-series-with-ai-2026)
- 구글의 채널 전략 지침은 인트로·아웃트로처럼 작은 조각을 매번 같은 방식으로 반복하거나 특정 코너를 다시 쓰라고 권하며, 일관된 포맷은 팀이 오래 유지할 수 있을 때만 효과가 있다고 경고한다. (검색 요약) — [Think with Google: Programming and Channel Strategy](https://www.thinkwithgoogle.com/intl/en-gb/marketing-strategies/video/programming-and-channel-strategy)
- 한 시리즈 작법 틀은 구성 요소를 인물, 탐구(quest), 긴장, 반복 가능한 포맷 네 가지로 든다. (검색 요약) — [Social Media Examiner 글](https://www.socialmediaexaminer.com/?p=279610)
- Tubefilter의 유튜브 포맷 분류는 문체 요소를 걷어 내고 영상의 구조적 특성을 찾는 방식으로, 무엇을 고정하고 무엇을 바꿀지 나누는 데 쓸 수 있다. (검색 요약) — [Tubefilter: Taxonomy of YouTube Videos](https://www.tubefilter.com/2019/02/12/taxonomy-youtube-videos-develop-original-content-that-works/amp/)
- Perchance의 `consumableList`는 뽑은 항목을 목록에서 제거해 같은 항목이 다시 나오지 않게 한다. (검색 요약) — [Lemmy: consumableList 관련 글](https://thelemmy.club/post/27434708)
- Story Cubes는 여러 세트의 주사위를 섞어 새 조합을 만드는 방식으로 변주를 늘린다. (검색 요약) — [Story Cubes Ways to Play](https://www.cadl.org/application/files/6615/7262/1456/Story_Cubes_Ways_to_Play.pdf)
- 고전적인 플롯 생성기는 "에피소드 사이에 큰 논리적 연결이 없어도 되는 연속물"의 플롯을 대는 장치로 쓰였다. Plotto의 저자 Cook은 1910년에 주당 한 권 이상, 총 54권의 다임 노블을 썼다. (검색 요약) — [Wikipedia: Story generator](https://en.wikipedia.org/wiki/Story_generator); [Wikipedia: William Wallace Cook](https://en.wikipedia.org/wiki/William_Wallace_Cook)

### Inferences
- 고정과 변동을 나누는 기준(조사자의 종합): 채널 정체성에 해당하는 것(화풍, 분위기, 본편 4분의 비트 구조, 트레일러 형식, 결말의 정서)은 고정하고, 세계관·인물·관계의 출발점·상황 트로프는 변동으로 둔다. 이는 "에피소드 틀은 고정, 내용은 변주"라는 시리즈 바이블 관행과 형태 분석법의 "일부 칸 고정"을 합친 것이다.
- 겹침 관리 규칙 제안(선례 문헌 없음, 조사자의 설계 제안):
  - 사용 기록: 제작한 편마다 칸별 선택지를 기록하고, 새 조합이 기존 편과 "뼈대 칸"(관계의 출발점, 상황 트로프, 갈등 종류) 3개 중 2개 이상 같으면 경고하거나 다시 뽑는다.
  - 쉬는 기간: 한 번 쓴 선택지는 다음 N편 동안 가중치를 낮춘다. 완전히 빼는 소모형 목록보다, 일정 기간 뒤에 돌아오는 방식이 선택지가 적을 때 맞다.
  - 시리즈 변주: 반응이 좋았던 편은 칸 하나만 바꿔 자매편을 만든다(일부 고정 + 한 칸 다시 뽑기). 5번 항목의 "익숙함 다수 + 낯섦 하나" 원칙과 같은 구조다.
  - 선택지 보충: Story Cubes의 세트 섞기처럼 주기적으로 새 자료에서 선택지를 추가해 조합 공간을 넓힌다. 추가할 때마다 기존 선택지와의 궁합 값만 매기면 된다.
- 겹침을 판단하는 단위는 8번 항목의 "지각적 차이"여야 한다. 직업 이름만 다른 조합은 기록상 새 조합이어도 시청자에게는 같은 이야기다.

### Gaps
- 사용한 조합의 기록 방식, 시리즈별 변주 규칙에 관한 구체적 지침(작가·제작자의 실무 글이나 연구)은 찾지 못했다. 위 규칙은 추론이다.
- AI 스토리 영상 채널이나 쇼트 드라마 제작사가 소재 중복을 실제로 어떻게 관리하는지에 대한 자료는 확보하지 못했다.
- 일본어 자료(BL 작법, 동인 설정 조합 관행 등)는 이번 조사에서 검색하지 못했다.
