# AI에게 이야기 창작을 맡길 때 넘기는 문서의 구조와 진행 방식

조사일: 2026-12-17. 출처 표기 가운데 "(검색 요약)"이라고 적은 것은 원문 전체를 읽지 못하고 검색 결과의 요약만 확인한 항목이다. 2022년 논문(Dramatron, Re3, DOC)은 당시의 작은 모델(문맥 약 2,000토큰)로 실험한 것이어서, 수치보다 방향을 참고하는 것이 맞다.

## 1. AI 소설 작성 도구는 설정을 어떤 항목으로 나누어 넣는가

### Takeaway
세 도구 모두 "항상 들어가는 짧은 전체 요약"과 "필요할 때만 들어가는 항목별 설정(인물, 세계관)"을 나누고, 인물 항목에는 말투 칸을 따로 둔다. 분량은 공식 문서가 "짧게 시작해서 필요할 때 늘려라"라고 권하며, 넣은 내용은 AI가 전부 본문에 끌어다 쓰므로 뒤에 밝혀질 내용(스포일러)과 자잘한 외모 묘사는 빼라고 한다.

### Cited Findings
- Sudowrite Story Bible의 항목과 흐름: Braindump(사람이 직접 씀) → Genre(직접 씀) → Synopsis → Characters, Worldbuilding → Outline → Scenes → Draft. 앞 단계가 뒤 단계의 입력이 된다. Synopsis가 비어 있으면 뒤 항목은 Braindump를 대신 쓴다. — [Sudowrite 문서: What is Story Bible](https://docs.sudowrite.com/using-sudowrite/1ow1qkGqof9rtcyGnrWUBS/what-is-story-bible/jmWepHcQdJetNrE991fjJC)
- Sudowrite는 장면과 본문을 만들 때 "명시적으로 언급된 인물과 세계관 항목만" 참조한다. 문체는 Story Bible과 별도인 Style Guide에서 받아 Scenes와 Draft에 넣는다. — [Sudowrite 문서: What is Story Bible](https://docs.sudowrite.com/using-sudowrite/1ow1qkGqof9rtcyGnrWUBS/what-is-story-bible/jmWepHcQdJetNrE991fjJC)
- Sudowrite 인물 카드의 기본 칸은 7개다: Pronouns, Groups, Other Names, Personality, Background, Physical Description, Dialogue Style. 역할(주인공, 조연 등)을 고를 수 있고 칸을 추가할 수 있다. 문서는 Dialogue Style이 인물을 서로 구분하게 돕는다고 하고 "AI depends on specificity"라고 적는다. 칸별 글자 수 제한은 문서에 없다. — [Sudowrite 문서: Characters](https://docs.sudowrite.com/using-sudowrite/1ow1qkGqof9rtcyGnrWUBS/characters/a7tdE1ZB8KvAwMD3Mopwpd)
- NovelCrafter Codex의 권장 분량: 조연, 배경 장소, 단순한 물건은 1~3문장(많아야 1~2문단), 주요 인물과 핵심 장소는 3~4문단, 종족이나 종교 같은 복잡한 설정만 길게. — [NovelCrafter 문서: Guidelines for descriptions](https://www.novelcrafter.com/help/docs/codex/guidelines-for-descriptions)
- NovelCrafter의 주의 사항: (1) 스포일러를 넣지 않는다. AI는 이야기가 어디까지 진행됐든 설명 전체를 읽는다. (2) 머리색 같은 외모 묘사는 AI가 자꾸 반복하므로 AI에게 보이지 않는 메모로 옮긴다. (3) 같은 정보를 여러 항목에 중복해 적지 않는다. (4) 이야기 안에서 바뀌는 내용은 덮어쓰지 말고 "진행(progressions)"으로 단계별로 적는다. (5) 형식(문단, 제목, 불릿)은 자유이며, 항목 형식보다 모델 선택이 결과에 더 큰 영향을 준다. — [NovelCrafter 문서: Guidelines for descriptions](https://www.novelcrafter.com/help/docs/codex/guidelines-for-descriptions)
- NovelCrafter가 제시하는 인물 항목의 세 가지 형식: 서술형 요약, 칸으로 나눈 약력(Appearance, Personality, Key Mannerisms, Patterns of Speech, Goals), 약력 뒤에 예시 대사를 붙인 형식. — [NovelCrafter 문서: Guidelines for descriptions](https://www.novelcrafter.com/help/docs/codex/guidelines-for-descriptions)
- NovelCrafter의 Codex 유형은 시스템이 정해 둔 것이고(인물, 기타 등), 인물만 시점(POV)으로 지정할 수 있다. (검색 요약) — [NovelCrafter 문서: Codex Types](https://www.novelcrafter.com/help/docs/codex/codex-types)
- NovelAI Lorebook: 항목마다 활성화 키워드가 있고, 최근 본문에 그 키워드가 나오면 항목 글이 문맥에 들어간다. 검색 범위는 최대 10,000자. Always On으로 표시한 항목은 키워드와 상관없이 항상 들어간다. 항목 제목은 AI에게 보이지 않으므로 항목 본문 안에 이름을 다시 적으라고 한다. 권장 분량은 문서에 없다. — [NovelAI 문서: Lorebook](https://docs.novelai.net/en/text/lorebook/)

### Inferences
- 현재 초안의 "설정표"는 세 도구의 구분으로 보면 두 층으로 나누는 편이 맞다. 매 단계에 항상 넘기는 짧은 전체 요약(한 줄 요약, 장르, 형식)과, 인물·세계관처럼 항목별로 떼어 쓸 수 있는 설정이다.
- 초안에 "반전"이 고정 항목으로 들어 있다. NovelCrafter의 스포일러 경고는 도구가 본문을 쓰는 단계에 해당하는 말이지만, 같은 문제가 생길 수 있다. 반전은 줄거리 단계에서는 반드시 넘기되, "몇 화까지는 드러내지 않는다"는 공개 시점을 함께 적는 칸이 필요하다.
- 외모 묘사처럼 대본에 반복되면 곤란한 정보는 설정표에서 빼거나 "참고만, 대사와 지문에 반복하지 말 것"으로 표시하는 것이 도구들의 권고와 맞는다.
- 인물 칸에는 말투 칸을 별도로 두는 것이 세 도구 중 두 곳(Sudowrite, NovelCrafter)의 기본 구조다.

### Gaps
- Squibler는 조사하지 못했다.
- NovelAI의 Memory와 Author's Note의 공식 설명은 확인하지 못했다(Lorebook 문서에는 이름만 나온다).
- Sudowrite의 칸별 글자 수 제한은 공식 문서에서 찾지 못했다. Sudowrite 블로그에 "2,000자"와 "Write 기능은 본문 20,000단어와 Story Bible 전체를 기억한다"는 문장이 있다는 검색 요약만 있고, 원문 확인을 하지 않았으므로 근거로 쓰지 않는 편이 안전하다.

## 2. 영화·드라마 기획 문서 가운데 AI에게 맥락으로 넣었을 때 효과가 큰 것

### Takeaway
연구로 효과가 확인된 것은 로그라인(모든 단계에 다시 넣는 닻), 장면 단위 비트(장소, 서사상 위치, 일어나는 일), 그리고 전환점 목록이다. 시리즈 바이블, 트리트먼트를 문서 종류별로 비교한 연구나 믿을 만한 실무 보고는 찾지 못했다.

### Cited Findings
- Dramatron(DeepMind, 2022)은 사람이 쓴 로그라인 한 문장에서 출발해 제목, 인물(이름과 설명), 줄거리 개요(장면마다 장소, 서사 구조상 위치, 비트), 장소 설명, 장면별 대사를 차례로 만든다. 대사 프롬프트에는 그 장면의 비트, 장소 설명, 등장하는 인물의 설명, 그리고 로그라인이 다시 들어간다. — [Dramatron 논문](https://arxiv.org/html/2209.14958)
- 같은 연구에서 전문가(연극·영화 종사자 15명)의 지적: 로그라인 한 문장에 사건을 다 담는 것이 부담이라는 의견(p13), 연극 쪽은 로그라인을 영화처럼 쓰지 않는다는 의견(p9). 설문에 답한 13명 중 84%가 도움이 됐다고 했지만 결과물이 자랑스럽다고 한 비율은 46%였다. — [Dramatron 논문](https://arxiv.org/html/2209.14958)
- Tian 외(EMNLP 2024): 개요만 주고 쓰게 한 이야기보다, 전환점(turning point) 정보를 함께 준 이야기가 사람 평가에서 훨씬 많이 선택됐다. 선택 비율은 긴장감 7.9% 대 46~48%, 전체 13.5% 대 44~45%. 이야기 곡선(arc) 유형을 지정하면 이야기 사이의 다양성 평가가 23% 대 68%로 올라갔다. 단, GPT-4가 지정한 곡선을 실제로 따른 비율은 평균 54%였다. — [Are Large Language Models Capable of Generating Human-Level Narratives?](https://arxiv.org/html/2407.13248v2)
- 실무 글(대부분 도구 판매사의 블로그)은 "구조를 먼저 고정하지 않으면 AI가 쓴 장면이 흘러가 줄거리 논리를 잃는다", "비트 시트는 작가가 직접 쥐어야 한다"고 공통으로 말한다. 독립적인 검증은 없다. (검색 요약) — [StudioBinder: AI script writing](https://www.studiobinder.com/blog/ai-script-writing/)

### Inferences
- 초안의 "한 줄 요약"은 Dramatron의 로그라인과 같은 역할이다. 한 번만 적는 칸이 아니라, 화별 줄거리와 장면 대본 단계마다 다시 붙여 넘기는 닻으로 쓰는 것이 연구의 방식과 맞다.
- 초안의 "참고 구성"은 전환점을 명시하는 형태로 구체화하면 효과가 가장 크다고 볼 근거가 있다. 예: 몇 화에서 관계가 바뀌는가, 가장 큰 좌절은 몇 화인가, 절정은 몇 화인가.
- 화별 줄거리 칸의 최소 단위는 Dramatron의 장면 비트(장소, 서사상 위치, 누가 무엇을 하는가)를 따르는 것이 근거가 있다.

### Gaps
- 시놉시스, 트리트먼트, 시리즈 바이블, 캐릭터 시트를 각각 넣었을 때의 효과를 비교한 연구는 찾지 못했다.
- 작가가 ChatGPT나 Claude에 시리즈 바이블을 넣어 쓴 구체적인 실무 사례는 판매사 글 외에는 찾지 못했다.

## 3. 단계적 방식(개요 → 장 요약 → 장면)에 관한 연구와, 한 번에 쓰게 하는 것과의 비교

### Takeaway
계획을 먼저 세우고 그 계획을 매 단계 프롬프트에 다시 넣는 방식이 한 번에 쓰게 하는 것보다 줄거리 일관성과 전제 충실도에서 낫다는 결과가 여러 연구에서 반복된다. 개요를 더 자세히 만들수록 효과가 커졌다. 다만 통제된 비교 수치는 2022년 모델 기준이고, 2024~2025년 연구에서도 사람의 글에는 미치지 못했다.

### Cited Findings
- Re3(2022): 전체 계획을 세우고, 계획과 "현재 이야기 상태"를 프롬프트에 반복해 넣으며 쓰고, 후보를 줄거리 일관성과 전제 관련성으로 다시 고르고, 사실 일관성을 고친다. 같은 모델로 바로 쓴 비슷한 길이의 이야기와 비교해, 사람 평가에서 줄거리가 일관된다고 판정된 비율이 14%p, 처음 전제와 관련 있다고 판정된 비율이 20%p 올랐다. 이야기 길이는 2,000단어 이상. — [Re3 논문 초록](https://arxiv.org/abs/2210.06774)
- DOC(2022): 개요를 계층적으로 더 자세하게 만들어 창작의 부담을 계획 단계로 옮기고, 본문이 개요를 따르도록 제어한다. Re3와 비교해 줄거리 일관성 +22.5%p, 개요 충실도 +28.2%p, 흥미 +20.7%p. — [DOC 논문 초록](https://arxiv.org/abs/2212.10077)
- Dramatron(2022): 저자들은 계층적 생성이 순차적으로 한 번에 쓰는 방식보다 일관성이 높다고 주장하지만, 통제된 수치 비교는 하지 않았다. 근거는 참가자의 평("훨씬 깔끔했다", p15)이다. — [Dramatron 논문](https://arxiv.org/html/2209.14958)
- Dramatron의 한계: 장면 대사를 병렬로 만들어서 뒤 장면이 앞 장면의 대사를 보지 못했다. 참가자가 "장면 비트만으로는 앞 대사에 무엇이 있었는지 모른다"고 지적했다(p1). 참가자 전원이 같은 내용이 맴도는 반복을 목격했다. — [Dramatron 논문](https://arxiv.org/html/2209.14958)
- Agents' Room(Google DeepMind, ICLR 2025): 계획 담당과 집필 담당으로 나눈 다단계 방식이 한 번에 쓰는 기준 시스템(E2E)보다 사람 평가에서 선호됐다. 그래도 사람이 쓴 글이 전체적으로 더 선호됐다. (검색 요약, 세부 수치 미확인) — [Agents' Room](https://arxiv.org/abs/2410.02603v2)
- Tian 외(2024): 개요만 주는 것보다 전환점을 포함한 계획을 주는 쪽이 훨씬 선호됐다(2번 항목의 수치). — [Are Large Language Models Capable of Generating Human-Level Narratives?](https://arxiv.org/html/2407.13248v2)
- Anthropic 안내(2026-12 확인): 최신 모델은 여러 단계 추론을 내부에서 처리하므로 프롬프트를 나누는 일이 예전만큼 필수는 아니지만, "중간 결과를 사람이 확인하거나 정해진 순서를 지키게 해야 할 때"는 여전히 단계를 나누는 것이 유용하다고 한다. 가장 흔한 형태는 초안 → 기준에 비추어 검토 → 수정이다. — [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- Google 안내: 여러 단계 작업은 프롬프트를 이어서, 앞 단계의 출력을 다음 단계의 입력으로 쓰라고 한다. — [Google: Prompt design strategies](https://aistudio.google.com/docs/prompting-strategies)

### Inferences
- 초안의 진행 순서(질문 → 줄거리 안 3개 → 인물과 화별 줄거리 → 장면별 대본)는 연구가 지지하는 방식과 같은 방향이다. 줄거리 안 3개에서 사람이 고르는 단계는 Re3의 "후보 중에서 다시 고르기"와 Anthropic이 말한 "중간 결과 확인"에 해당한다.
- 초안에 없는 것은 두 가지다. 첫째, 대본을 쓴 뒤 설정표·화별 줄거리와 대조해 어긋난 곳을 고치는 검토 단계(Re3의 edit, Anthropic의 초안 → 검토 → 수정). 둘째, 장면 대본을 쓸 때 직전 장면의 내용을 함께 넘기라는 지시(Dramatron의 병렬 생성 실패에서 나온 교훈).
- DOC의 결과로 보면, 화별 줄거리와 대본 사이에 "장면 목록"(화마다 장면 몇 개, 장면마다 장소와 비트) 단계를 하나 더 두는 것이 근거가 있다. 초안은 화별 줄거리에서 장면별 대본으로 바로 넘어간다.

### Gaps
- 2025~2026년의 최신 모델로 "한 번에 쓰기"와 "단계별로 쓰기"를 직접 비교한 통제 실험은 찾지 못했다. 문맥이 길어진 지금도 차이가 같은 크기인지는 알 수 없다.
- 4분 분량의 짧은 영상 대본처럼 아주 짧은 형식에서 단계 나누기의 효과를 본 연구는 찾지 못했다.

## 4. AI가 쓴 이야기에서 자주 나타나는 문제와 이를 줄이는 지시 방법

### Takeaway
연구로 확인된 문제는 긍정 쪽으로 치우친 전개와 결말, 좌절과 절정이 너무 일찍 지나가는 급한 후반, 인물 관계의 갈등 부족, 이야기끼리 비슷해지는 것, 길이에 비례해 늘어나는 설정 모순이다. 줄이는 방법으로 수치가 확인된 것은 전환점과 이야기 곡선을 명시해 주는 것뿐이고, 나머지 지시법은 실무 경험 수준이다.

### Cited Findings
- 사람이 쓴 영화 줄거리 819편과 GPT-4가 쓴 819편을 비교한 결과, GPT-4는 절반 이상을 "구덩이에 빠졌다 나오는(Man in Hole)" 곡선으로 썼다. 나쁘게 끝나는 곡선은 사람 글에서 14.6%(Riches to Rags), 9.3%(Oedipus)인데 GPT-4에서는 1.3%, 1.7%였다. — [Tian 외, 2024](https://arxiv.org/html/2407.13248v2)
- 같은 연구: 전환점 1~3의 위치는 사람과 비슷하지만, 전환점 4(큰 좌절)와 5(절정)가 AI 글에서는 일찍 나온다. 사람 글은 긴장도가 더 높고 그 차이가 중반 이후에 벌어지며, AI 글은 좌절이 적고 끝으로 갈수록 더 밝아진다. 저자들은 원인으로 RLHF를 추정하지만 가설이다. — [Tian 외, 2024](https://arxiv.org/html/2407.13248v2)
- 같은 연구의 완화 결과: 전환점을 명시하면 긴장감 선택 비율이 7.9%에서 46~48%로, 곡선을 지정하면 갈등의 다양성 선택 비율이 5%에서 55%로 올랐다. 주석은 GPT-4 출력에 한정됐고 영어만 다뤘다. — [Tian 외, 2024](https://arxiv.org/html/2407.13248v2)
- Nonaka와 Perry(2025): 네 개 모델이 쓴 1,200편 이상의 이야기에서 인물 관계망을 분석하니, 사람 글보다 관계가 더 끈끈하고 갈등이 적었다. (검색 요약) — [arXiv 2510.18932](https://arxiv.org/html/2510.18932v1)
- Ismayilzada 외(2024): 모델이 쓴 단편은 새로움, 다양성, 놀라움에서 평균적인 사람 작가에 크게 못 미쳤다. 같은 논문이 인용한 다른 연구는 평균적인 사람과 차이가 없다고 보고해 결과가 엇갈린다. (검색 요약) — [Evaluating Creative Short Story Generation](https://arxiv.org/html/2411.02316v4)
- Dramatron 전문가 평: "정보가 너무 말로 다 나온다, 속뜻이 더 있어야 한다"(p6), "갈등은 인물 안에 있어야 한다"(p6), "이야기가 끝나지 않고 인물의 여정이 완결되지 않는다"(p14), 관계가 "너무 빈틈없고 정해진 대로"(p4, p5), 이름이 뜻을 그대로 드러낸다(p2). — [Dramatron 논문](https://arxiv.org/html/2209.14958)
- ConStory-Bench(2026): 8,000~10,000단어 이야기에서 설정 모순 수는 길이에 거의 비례해 늘어난다. 가장 많은 유형은 사실·세부 모순(외모 불일치, 이름 혼동)과 시간·줄거리 논리 모순이다. 원래 사실은 이야기의 15~30% 지점에서 정해지고, 모순은 40~60% 지점에 몰린다. 모델 간 차이가 크다(1만 단어당 오류 0.113건에서 3.447건). — [Lost in Stories: Consistency Bugs in Long Story Generation by LLMs](https://arxiv.org/html/2603.05890)
- 실무 지시법(판매사 블로그): 속뜻을 직접 요구하는 메모("덜 명시적으로, 속뜻을 더", "설명 말고 행동으로"), 장면의 숨은 긴장을 알려 주기("아직 터뜨릴 준비가 안 됐다"), 한 장면을 여러 판으로 받아 좋은 대사를 합치기. 독립 검증은 없다. — [Sudowrite 블로그: AI for dialogue writing](https://sudowrite.com/blog/best-ai-for-dialogue-writing-make-characters-sound-human/)

### Inferences
- 초안의 "규칙" 칸에 넣을 만한 내용이 연구에서 직접 나온다. (1) 가장 큰 좌절과 절정이 놓일 화를 사람이 정해 준다. 정하지 않으면 일찍 지나간다. (2) 장애물이 실제로 대가를 치르게 하고 쉽게 풀리지 않게 한다는 조건을 적는다. (3) 결말의 색(완전히 행복한가, 대가가 남는가)을 고정 항목으로 적는다. (4) 감정을 대사로 다 말하지 않게 한다.
- 로맨스에서는 두 주인공이 금방 사이가 좋아지는 방향으로 쏠릴 가능성이 관계망 연구와 맞는다. 초안의 "장애물" 항목에 "몇 화까지 해소되지 않는다"는 유지 기간을 함께 적는 것이 방법이다.
- GPT-4가 지정한 곡선을 따른 비율이 54%였으므로, 지시만으로 끝내지 말고 받은 줄거리가 지정한 전환점을 지켰는지 확인하는 단계가 필요하다.
- 줄거리 안을 3개 받을 때 "서로 다른 곡선과 다른 갈등 축으로"라고 요구하지 않으면 세 안이 비슷해질 가능성이 높다.

### Gaps
- "뻔한 전개를 피하라", "클리셰 금지" 같은 금지형 지시가 실제로 효과가 있는지 측정한 연구는 찾지 못했다.
- 인물 말투가 균질해지는 현상을 사람 글과 비교해 수치로 보인 연구는 찾지 못했다. Dramatron 논문에도 그런 지적은 보고되지 않았다.
- 위 연구들은 대부분 2024년 이전 모델과 영어 글이 대상이다. 2026년 모델에서 긍정 편향이 얼마나 남아 있는지는 확인하지 못했다.

## 5. Anthropic, OpenAI, Google 공식 안내 가운데 창작과 긴 문서 전달에 해당하는 권고

### Takeaway
세 회사가 공통으로 권하는 것은 (1) 긴 자료를 위에, 지시와 질문을 맨 끝에 두기, (2) 지시·맥락·예시를 태그나 제목으로 구분하고 한 가지 형식만 쓰기, (3) 예시 넣기, (4) 구체적이고 명시적으로 쓰고 이유를 함께 적기, (5) 서로 모순되는 지시 없애기다. "먼저 질문하게 하기"는 세 회사 안내에서 권고로 확인하지 못했고, OpenAI의 GPT-5 안내는 오히려 가정을 세우고 진행하게 하는 예를 든다.

### Cited Findings
- Anthropic: 긴 문서와 입력은 프롬프트 위쪽에, 질문·지시·예시는 그 아래에 둔다. "질문을 끝에 두면 응답 품질이 시험에서 최대 30% 좋아질 수 있다"고 적혀 있다. — [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- Anthropic: 지시, 맥락, 예시, 입력이 섞인 프롬프트는 종류마다 XML 태그로 감싸면 오해가 줄어든다. 문서가 여러 개면 문서마다 태그로 감싸고 내용과 출처를 하위 태그로 나눈다. — [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- Anthropic: 예시는 출력의 형식, 어조, 구조를 맞추는 가장 믿을 만한 방법 중 하나다. 3~5개를 권하고, 실제 쓰임과 가깝고, 서로 달라서 의도하지 않은 패턴을 따라 하지 않게 하고, `<example>` 태그로 감싸라고 한다. — [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- Anthropic: 명확하고 명시적으로 지시하고, 기본 이상을 원하면 추측에 맡기지 말고 직접 요구한다. 지시의 이유나 맥락을 설명하면 더 맞는 응답이 나온다. 역할은 한 문장만 정해도 차이가 난다. — [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- Anthropic: 긴 문서 작업에서는 관련 부분을 먼저 인용하게 한 뒤 과제를 하게 하면 관련 내용에 집중한다. 끝내기 전에 기준에 비추어 스스로 점검하게 하는 문장도 권한다. — [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- Anthropic: 응답 앞부분을 미리 채워 주는 방식(prefill)은 Claude 4.6 이후 모델에서 지원하지 않는다. 형식은 지시나 태그로 지정한다. — [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- OpenAI(GPT-5 안내): GPT-5는 지시를 매우 정확히 따르므로, 모순되거나 모호한 지시가 있으면 둘을 맞추려고 추론을 낭비한다. 프롬프트의 모순을 점검하라고 한다. XML 형태의 구조화된 규격이 지시 준수를 높였다는 Cursor의 사례를 싣는다. — [OpenAI: GPT-5 prompting guide](https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide)
- OpenAI(GPT-5 안내): 끈기 있게 진행시키는 예시 문구로 "가정을 확인하거나 명확히 해 달라고 사람에게 묻지 말라, 나중에 고칠 수 있다"를 든다. 긴 대화에서는 형식 지시가 흐려질 수 있어, 사용자 메시지 3~5개마다 형식 지시를 다시 붙이면 잘 지켜졌다고 한다. 이 안내는 창작을 다루지 않는다. — [OpenAI: GPT-5 prompting guide](https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide)
- Google: 맥락을 모두 먼저 주고 구체적인 지시나 질문은 프롬프트의 맨 끝에 둔다. 큰 자료 뒤에는 "위 정보를 바탕으로" 같은 연결 문구를 넣는다. — [Google: Prompt design strategies](https://aistudio.google.com/docs/prompting-strategies)
- Google: XML 태그나 마크다운 제목으로 지시, 맥락, 과제를 구분하되 "한 프롬프트 안에서는 한 가지 형식만" 쓴다. 예시는 항상 넣기를 권하지만 너무 많으면 예시에 과하게 맞춰지므로 적당히, 그리고 예시끼리 구조를 똑같이 맞춘다. — [Google: Prompt design strategies](https://aistudio.google.com/docs/prompting-strategies)
- Google: Gemini 3은 기본이 짧고 직접적인 답이라 자세한 출력을 원하면 명시해야 한다. 역할과 핵심 제약은 시스템 지시나 프롬프트 맨 앞에 둔다. Gemini 3.6 이상과 Gemini 4는 temperature 같은 값을 무시하므로 지정하지 말라고 한다. — [Google: Prompt design strategies](https://aistudio.google.com/docs/prompting-strategies)

### Inferences
- 초안의 순서(만들려는 것, 한 줄 요약, 설정표, AI가 채울 것, 규칙, 참고 구성, 진행 순서)는 설정표가 중간에 있고 지시가 앞뒤로 나뉘어 있다. 세 회사의 권고를 따르면, 설정표와 참고 구성 같은 자료를 위로 모으고, "지금 할 일"(진행 순서 가운데 이번 단계의 요청)을 맨 끝에 두는 편이 맞다. 맨 앞에는 역할과 만들려는 것 한두 문장만 둔다.
- 다른 AI에 붙여 넣는 한 묶음의 글이므로, 구획 표시는 한 가지로 통일해야 한다(전부 마크다운 제목이거나 전부 태그). 세 모델에 두루 쓰려면 둘 다 이해하지만, 섞어 쓰지 말라는 것이 Google의 권고다.
- 초안의 "고정 항목과 제안 가능 항목 구분"은 GPT-5 안내의 모순 경고와 직접 맞닿는다. 고정 항목은 "바꾸지 않는다", 제안 가능 항목은 "더 나은 안이 있으면 이유와 함께 제안한다"라고 문장으로 명시하고, 규칙 칸과 충돌하는 문장이 없는지 넘기기 전에 점검해야 한다.
- 초안의 첫 단계 "질문"은 공식 권고에서 뒷받침을 찾지 못했고, GPT 계열은 기본적으로 묻지 않고 진행하는 쪽으로 안내돼 있다. 질문 단계를 유지하려면 "줄거리를 쓰기 전에 설정에서 비어 있거나 서로 어긋나는 곳을 최대 몇 개까지 질문하고, 답을 받기 전에는 쓰지 말라"처럼 명시해야 모델에 상관없이 지켜진다. 대안은 "질문 대신 가정한 것을 목록으로 적고 진행"이다.
- 출력 형식(대본의 장면 머리글, 지문과 대사의 표기)은 예시 한 장면을 태그로 감싸 넣는 것이 가장 확실하다. 다만 예시의 내용(말투, 사건)까지 따라 할 수 있으므로, 형식 예시는 이번 이야기와 다른 소재로 쓰거나 서로 다른 예시를 여러 개 두라는 것이 Anthropic의 권고다.
- 여러 번 주고받는 대화로 진행하면 형식 지시가 흐려질 수 있으므로, 단계마다 출력 형식을 다시 붙여 넘기는 편이 안전하다.

### Gaps
- 세 회사의 안내 모두 이야기 창작을 직접 다루는 절은 확인하지 못했다. Anthropic 안내의 "창의적" 관련 내용은 화면 디자인에 관한 것이다.
- "먼저 질문하게 하라"는 권고는 이번에 읽은 세 문서에서 찾지 못했다. 다른 공식 문서에 있을 수 있으나 확인하지 않았다.
- OpenAI는 GPT-5 안내만 읽었다. 2026년 12월 기준 최신 모델(GPT-5.5 등)의 안내는 확인하지 않았다.

## 6. 여러 화에 걸친 연속성을 위해 화마다 다시 넘겨야 하는 것

### Takeaway
도구와 연구가 공통으로 쓰는 묶음은 전체 계획(로그라인과 화별 줄거리), 지금까지 일어난 일의 짧은 요약, 이번 화에 나오는 인물과 설정의 현재 상태, 직전 장면이다. 요약은 실제로 쓴 내용에 맞게 매번 고쳐야 하고, 길어지면 오히려 방해가 된다. "미해결 복선 목록"을 따로 넘기는 것의 효과를 직접 본 자료는 찾지 못했다.

### Cited Findings
- Re3: 매 단계 프롬프트에 전체 계획과 "현재 이야기 상태"를 함께 다시 넣는다. — [Re3 논문 초록](https://arxiv.org/abs/2210.06774)
- Dramatron: 대사 프롬프트에 로그라인, 그 장면의 비트, 장소 설명, 등장인물 설명을 넣고, 이후 직전 장면의 비트 요약도 넣도록 고쳤다. 앞 장면의 실제 대사는 넘기지 않아 문제가 됐다. — [Dramatron 논문](https://arxiv.org/html/2209.14958)
- NovelCrafter: 본문을 쓸 때 지금 장면보다 앞선 장면들의 요약이 맥락으로 들어간다. 요약이 실제 본문과 어긋나 있으면 모순이나 지어낸 내용이 생긴다고 하고, 계획 → 집필 → 요약 갱신의 순환을 권한다. 요약이 너무 길면 문맥을 막으므로 핵심만 남기라고 한다. (검색 요약) — [NovelCrafter 강좌: Scene summaries and the writing loop](https://www.novelcrafter.com/courses/ultimate-beginners-guide/scene-summaries-and-the-writing-loop)
- NovelCrafter: 이야기 안에서 바뀌는 인물 정보는 덮어쓰지 않고 진행 단계로 적는다. — [NovelCrafter 문서: Guidelines for descriptions](https://www.novelcrafter.com/help/docs/codex/guidelines-for-descriptions)
- Sudowrite: 장면과 본문 생성은 명시적으로 언급된 인물과 세계관 항목만 본다. — [Sudowrite 문서: What is Story Bible](https://docs.sudowrite.com/using-sudowrite/1ow1qkGqof9rtcyGnrWUBS/what-is-story-bible/jmWepHcQdJetNrE991fjJC)
- Sudowrite 블로그: 주요 장면 뒤에는 인물 프로필을 갱신해 이후 생성에 인물의 변화가 반영되게 하라고 한다. — [Sudowrite 블로그: AI for dialogue writing](https://sudowrite.com/blog/best-ai-for-dialogue-writing-make-characters-sound-human/)
- SCORE(2025): 인물과 물건의 상태를 기호로 추적하고, 화별 요약을 계층적으로 만들고, 관련된 이전 화를 검색해 넣는 구조로 일관성이 좋아졌다고 보고한다. 평가는 LLM이 했다. (검색 요약) — [SCORE](https://arxiv.org/html/2503.23512v1)
- ConStory-Bench(2026): 모순이 가장 많이 생기는 것은 사실·세부(외모, 이름)와 시간·줄거리 논리이고, 거리가 가장 먼 모순은 장소(지리)와 절대 시간에 관한 것이다. 시점 혼동은 가까운 거리에서 생긴다. — [Lost in Stories](https://arxiv.org/html/2603.05890)
- Anthropic: 여러 문맥에 걸친 긴 작업에서는 진행 상태를 구조화된 형식으로 기록해 두고, 새 문맥에서는 그 기록부터 읽게 하라고 권한다(원문은 코딩 작업 기준). — [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)

### Inferences
- 초안에는 화를 넘어갈 때 다시 넘기는 묶음이 없다. 추가할 묶음의 구성은 다음이 근거에 맞는다. (1) 한 줄 요약과 고정 설정(변하지 않는 부분), (2) 전체 화별 줄거리, (3) 지금까지의 요약(화마다 몇 문장), (4) 인물 상태표(이번 화가 시작하는 시점에 각 인물이 무엇을 알고 있고, 서로를 어떻게 부르고, 관계가 어디까지 왔는가), (5) 고정된 사실 목록(이름 표기, 나이, 직업, 장소, 날짜와 요일, 경과 시간), (6) 직전 장면의 마지막 부분 원문, (7) 이번 화의 장면 비트.
- (5)는 ConStory-Bench에서 모순이 가장 많은 유형이 세부 사실과 시간이라는 결과에서 나온다. 줄거리 요약만으로는 이 유형을 막지 못한다.
- 각 화의 대본을 받은 뒤 "이번 화에서 새로 정해진 사실과 바뀐 인물 상태"를 AI에게 정해진 표 형식으로 함께 내놓게 하면, 다음 화에 넘길 상태표를 사람이 따로 만들지 않아도 된다. 이는 NovelCrafter의 요약 갱신 순환과 Anthropic의 상태 기록 권고를 합친 것이며, 이 조합 자체의 효과를 본 자료는 없다.
- 복선 목록은 근거가 직접 있지는 않지만, 반전이 있는 이야기에서는 "심어 둔 단서와 아직 밝히지 않은 것"이 상태표의 한 칸으로 들어가는 것이 자연스럽다.

### Gaps
- 미해결 복선 목록을 넘기는 것의 효과를 다룬 연구나 공식 문서는 찾지 못했다.
- 요약의 적정 분량(화당 몇 문장)에 관한 수치 근거는 찾지 못했다. NovelCrafter는 "핵심만"이라고만 한다.
- 화 수가 적고(4분 영상, 5화 안팎) 전체가 한 문맥에 들어가는 경우에도 요약이 원문 전체를 넘기는 것보다 나은지는 확인하지 못했다.

## 7. 인물의 말투와 목소리를 구분하게 하는 인물 문서 항목

### Takeaway
도구 문서와 실무 글이 공통으로 드는 항목은 말투 설명, 말버릇, 예시 대사, 하지 않을 말, 압박을 받을 때의 반응, 상대에 따라 달라지는 말씨다. 형용사로 설명하는 것보다 실제 대사 예시가 낫다는 것이 일관된 조언이지만, 근거는 도구 회사의 문서와 블로그이며 통제된 비교 연구는 찾지 못했다.

### Cited Findings
- Sudowrite 인물 카드는 Dialogue Style 칸을 기본으로 두고, 이 칸이 인물을 서로 구분하게 돕는다고 한다. — [Sudowrite 문서: Characters](https://docs.sudowrite.com/using-sudowrite/1ow1qkGqof9rtcyGnrWUBS/characters/a7tdE1ZB8KvAwMD3Mopwpd)
- NovelCrafter의 인물 약력 예시에는 Key Mannerisms와 Patterns of Speech 칸이 있고, 약력 뒤에 예시 대사를 붙이는 형식을 따로 소개한다. — [NovelCrafter 문서: Guidelines for descriptions](https://www.novelcrafter.com/help/docs/codex/guidelines-for-descriptions)
- Sudowrite 블로그의 권고: 말하는 인물마다 목소리 설명, 주요 관계, 감정 패턴, 말버릇이나 입에 붙은 말, 격식 여부와 쓰는 속어를 적는다. 인물당 두세 문장으로 시작한다. 그 인물이 "절대 하지 않을 말"을 정한다. 압박받을 때의 행동을 적는다(예: 몰리면 농담으로 피한다). 같은 인물도 장례식, 술집, 협상 자리에서 다르게 말한다. 불완전한 문장과 끼어들기를 요구한다. — [Sudowrite 블로그: AI for dialogue writing](https://sudowrite.com/blog/best-ai-for-dialogue-writing-make-characters-sound-human/)
- 다른 Sudowrite 글은 설명보다 실제 대사를 붙여 넣는 쪽이 패턴을 더 잘 따라 한다며, 그 인물의 대사 3~5줄을 넣으라고 한다. (검색 요약, 원문 위치 미확인) — [Sudowrite 블로그](https://sudowrite.com/blog/fantasy-dialogue-ai/)
- Anthropic: 예시는 어조를 맞추는 가장 믿을 만한 방법 중 하나이며 3~5개를 권한다. 예시가 서로 달라야 의도하지 않은 패턴을 따라 하지 않는다. — [Anthropic: Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- 소설에서 인물 대사가 성격을 꾸준히 반영하게 하는 연구(2025)는, LLM 소설 연구가 줄거리 일관성에 치우쳐 있고 인물 표현의 일관성은 덜 다뤄졌다고 지적한다. (검색 요약) — [MDPI Applied Sciences 15(15), 8136](https://www.mdpi.com/2076-3417/15/15/8136/html)

### Inferences
- 초안의 설정표에 두 주인공 각각에 대한 말투 칸을 넣는다면, 항목은 다음이 근거에 맞는다. 말투 한두 문장(문장 길이, 격식, 말의 속도), 말버릇, 예시 대사 3~5줄(서로 다른 상황으로), 하지 않을 말, 몰렸을 때의 반응, 상대 주인공에게 쓰는 말씨와 호칭.
- 예시 대사는 상황을 다르게(평소, 화났을 때, 상대 주인공 앞) 잡아야 한 가지 패턴만 반복되는 것을 줄일 수 있다. Anthropic의 "예시는 서로 달라야 한다"는 권고에서 나온 추론이다.
- 두 주인공의 말투는 따로 적는 것만으로 부족하고, "두 사람의 차이"를 한 줄로 대비시켜 적는 것이 구분에 도움이 될 수 있다. 이는 근거 없는 제안이다.
- 사람이 말투를 정하지 않은 경우를 위해, 초안의 "AI가 채울 것"에 "인물별 예시 대사 3~5줄을 먼저 제안하고, 확정된 뒤 대본을 쓴다"를 넣는 것이 단계적 방식과 맞는다.

### Gaps
- 말버릇, 예시 대사, 금지 표현 가운데 무엇이 가장 효과적인지 비교한 연구는 찾지 못했다.
- 독립적인 작가(판매사가 아닌)의 검증된 실무 글은 이번 검색에서 확인하지 못했다.

## 8. 한국어로 창작을 시킬 때 알려진 주의점

### Takeaway
LLM의 한국어 소설·대본 생성에서 존댓말과 반말, 호칭의 일관성을 직접 다룬 연구는 이번 검색에서 찾지 못했다. 확인된 것은 개인 경험 수준의 글(번역투, 같은 대상을 여러 낱말로 바꿔 부르는 문제)뿐이다. 이 항목은 근거가 약하다.

### Cited Findings
- 한 실무자의 글은 AI가 쓴 한국어 글에서 번역투를 고쳐도 어색함이 남았고, 원인을 같은 대상을 자꾸 다른 낱말로 바꿔 부르는 것(elegant variation)으로 분석했다. 개인 경험이다. (검색 요약) — [LinkedIn 글](https://kr.linkedin.com/in/adam-junsuk-lee)
- 소설 번역 경험담은 AI 번역이 문법상 매끄럽지만 문체에서 아쉬움이 남는다고 적는다. (검색 요약) — [브런치](https://brunch.co.kr/@morningwalk/1298)
- 2026년 12월에 나온 논문은 영어 "you"를 다른 언어로 옮길 때 LLM이 어떤 격식의 호칭을 고르는지를 7개 언어(텔루구어, 칸나다어, 힌디어, 우르두어, 러시아어, 벵골어, 일본어)로 조사했다. 한국어는 포함되지 않았다. — [When English Says Only "You"](https://arxiv.org/abs/2612.15419)
- 이야기 품질에 관한 주요 연구(Tian 외 2024 등)는 영어만 대상으로 했다고 스스로 밝힌다. — [Tian 외, 2024](https://arxiv.org/html/2407.13248v2)
- ConStory-Bench는 이름 혼동을 흔한 모순 유형의 하나로 든다. — [Lost in Stories](https://arxiv.org/html/2603.05890)

### Inferences
- 다음은 연구 근거가 아니라 위 자료와 한국어의 특성에서 끌어낸 추론이다. 한국어 대본에서는 누가 누구에게 존댓말을 쓰고 반말을 쓰는지, 서로를 어떻게 부르는지가 관계 그 자체를 나타낸다. 로맨스에서는 말을 놓는 시점이나 호칭이 바뀌는 시점이 사건이 된다. 따라서 인물 상태표에 "A가 B를 부르는 말, 말씨(존댓말/반말)"와 "바뀌는 화"를 적는 칸을 두는 것이 합리적이다.
- 이름 표기(성을 붙이는지, 애칭)는 고정된 사실 목록에 넣는다. 같은 인물을 여러 낱말로 바꿔 부르는 문제를 줄이려면 지문에서 쓸 이름 표기를 하나로 정해 주는 것이 방법이다.
- 넘기는 문서 자체를 한국어로 쓰고, 예시 대사를 한국어 원문으로 넣는 것이 번역투를 줄이는 데 유리할 것으로 보이지만 확인된 근거는 없다.

### Gaps
- 한국어 창작에서 프롬프트를 한국어로 쓰는 것과 영어로 쓰는 것의 차이를 비교한 자료는 찾지 못했다.
- 한국 웹소설·드라마 작가의 AI 활용 실무 글은 이번 조사에서 확인하지 못했다. 국내 학술 데이터베이스(DBpia, KCI)는 검색하지 않았다.
- 모델별(ChatGPT, Claude, Gemini) 한국어 대사 품질 차이에 관한 믿을 만한 비교는 찾지 못했다.
