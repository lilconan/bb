// 조합 뷰어 첫 버전의 선택지 (손으로 채운 목록, 2026-12-17)
// - 이 파일만 고치면 뷰어의 선택지가 바뀐다. 화면 코드는 index.html 에 있다.
// - era: 이 선택지가 어울리는 시대·장르 틀의 id 목록. 없으면 어디에나 가능.
// - needs: 다른 칸이 특정 값일 때만 어울리는 선택지. 예: needs: { stage: ["hospital"] }
// - temp: 성격·태도의 결(cold 차가움 / warm 따뜻함). 성격과 태도가 반대로 나오도록 가중치에 쓴다.
// - rare: true 이면 "낯선 선택지". 기본 설정에서는 한 번에 한 칸만 낯설게 뽑는다.
// - 인물은 모두 성인으로 둔다. 특정 작품의 고유 설정이나 이름은 넣지 않는다.
window.DATA = {
  version: "0.9",
  groups: [
    { id: "world", name: "세계관" },
    { id: "top", name: "공" },
    { id: "bottom", name: "수" },
    { id: "rel", name: "관계" },
    { id: "plot", name: "줄거리" },
    { id: "side", name: "주변 인물" },
    { id: "extra", name: "켜고 끄는 칸" }
  ],
  slots: [
    { id: "era", group: "world", name: "시대·장르 틀", source: "리디 장르 키워드 14개, 경쟁 영상의 세계관", options: [
      { id: "modern", label: "현대 도시" },
      { id: "campus", label: "현대 대학 캠퍼스" },
      { id: "noir", label: "현대 느와르(조직·암흑가)" },
      { id: "joseon", label: "동양풍 시대극" },
      { id: "west", label: "서양풍 판타지 왕국" },
      { id: "sf", label: "근미래 SF", rare: true },
      { id: "apoc", label: "아포칼립스(붕괴 이후)", rare: true }
    ]},
    { id: "stage", group: "world", name: "주 무대", source: "경쟁 영상의 배경, 리디 소재 키워드", options: [
      { id: "office", label: "대기업 본사", era: ["modern"] },
      { id: "sharehouse", label: "한집(동거하게 된 집)", era: ["modern", "campus", "noir"] },
      { id: "ent", label: "연예 기획사와 촬영장", era: ["modern"] },
      { id: "hospital", label: "대학 병원", era: ["modern"] },
      { id: "circuit", label: "레이싱 서킷", era: ["modern"], rare: true },
      { id: "pool", label: "수영장과 훈련 센터", era: ["modern", "campus"] },
      { id: "dorm", label: "대학 기숙사", era: ["campus"] },
      { id: "club", label: "동아리방과 작업실", era: ["campus"] },
      { id: "casino", label: "카지노", era: ["noir"] },
      { id: "harbor", label: "항구의 조직 사무실", era: ["noir"] },
      { id: "palace", label: "궁궐", era: ["joseon", "west"] },
      { id: "manor", label: "명문가의 저택", era: ["joseon", "west"] },
      { id: "gibang", label: "저잣거리의 약방", era: ["joseon"], rare: true },
      { id: "knights", label: "기사단 숙소", era: ["west"] },
      { id: "tower", label: "마탑", era: ["west"], rare: true },
      { id: "lab", label: "기억을 다루는 연구소", era: ["sf"] },
      { id: "station", label: "궤도 정거장", era: ["sf"], rare: true },
      { id: "shelter", label: "봉쇄된 대피소", era: ["apoc"] },
      { id: "ruin", label: "폐허가 된 도심", era: ["apoc"] }
    ]},
    { id: "special", group: "world", name: "특수 설정", source: "리디 장르·소재 키워드, AO3의 세계관 태그", options: [
      { id: "none", label: "없음", weight: 4 },
      { id: "omega", label: "오메가버스(알파·오메가, 페로몬과 각인)", short: "오메가버스 세계" },
      { id: "guide", label: "가이드버스(폭주하는 능력자와 진정시키는 가이드)", short: "가이드버스 세계", era: ["modern", "noir", "sf", "apoc"] },
      { id: "regress", label: "회귀(한 번 실패한 삶을 다시 산다)", short: "한쪽이 회귀한 삶" },
      { id: "possess", label: "빙의·영혼 바뀜", short: "한쪽은 남의 몸에 들어온 영혼", rare: true },
      { id: "nonhuman", label: "인외존재(한쪽이 사람이 아니다)", short: "한쪽은 사람이 아닌 존재" },
      { id: "memory", label: "기억 상실·기억 거래", short: "한쪽의 기억이 지워진 상태", rare: true },
      { id: "loop", label: "같은 하루가 반복된다", short: "같은 하루가 반복되는 중", rare: true }
    ]},

    { id: "top_nature", group: "top", name: "성격", source: "리디 인물(공) 키워드 32개", options: [
      { id: "cold", label: "차갑고 무심한", temp: "cold" },
      { id: "sharp", label: "까칠하고 예민한", temp: "cold" },
      { id: "scheme", label: "속을 알 수 없는 계략가인", temp: "cold" },
      { id: "arrogant", label: "오만하고 거침없는", temp: "cold" },
      { id: "sly", label: "능글맞고 여유로운", temp: "warm" },
      { id: "kind", label: "다정하고 사려 깊은", temp: "warm" },
      { id: "puppy", label: "대형견처럼 솔직한", temp: "warm" },
      { id: "pure", label: "서툴고 순진한", temp: "warm", rare: true },
      { id: "wounded", label: "상처를 숨기고 사는", temp: "cold" }
    ]},
    { id: "top_attitude", group: "top", name: "상대를 대하는 태도", source: "리디 인물(공) 키워드, 경쟁 영상의 캐릭터 유형", options: [
      { id: "obsess", label: "집착한다", temp: "cold" },
      { id: "push", label: "일부러 밀어낸다", temp: "cold" },
      { id: "tease", label: "놀리며 떠본다", temp: "cold" },
      { id: "use", label: "이용하려고 접근한다", temp: "cold" },
      { id: "devote", label: "말없이 헌신한다", temp: "warm" },
      { id: "protect", label: "과하게 보호한다", temp: "warm" },
      { id: "direct", label: "숨김없이 직진한다", temp: "warm" },
      { id: "regret", label: "뒤늦게 후회하며 매달린다", temp: "warm" },
      { id: "pine", label: "티 내지 못하고 짝사랑한다", temp: "warm" }
    ]},
    { id: "top_role", group: "top", name: "신분·직업", source: "리디 키워드, 경쟁 영상의 인물 설정", options: [
      { id: "ceo", label: "재벌가 후계자", era: ["modern"] },
      { id: "boss", label: "조직의 실세", era: ["noir"] },
      { id: "actor", label: "톱배우", needs: { stage: ["ent", "sharehouse"] }, era: ["modern"] },
      { id: "doctor", label: "외과 전문의", needs: { stage: ["hospital"] }, era: ["modern"] },
      { id: "racer", label: "에이스 레이서", needs: { stage: ["circuit"] }, era: ["modern"], rare: true },
      { id: "swimmer", label: "국가대표 수영 선수", era: ["modern", "campus"], needs: { stage: ["pool"] } },
      { id: "senior", label: "복학한 선배", era: ["campus"] },
      { id: "ace", label: "체육 특기생", era: ["campus"] },
      { id: "prince", label: "세자", needs: { stage: ["palace"] }, era: ["joseon"] },
      { id: "general", label: "젊은 장군", era: ["joseon", "west"] },
      { id: "servant", label: "힘센 머슴", era: ["joseon"], rare: true, needs: { stage: ["manor", "gibang"] } },
      { id: "emperor", label: "황제", era: ["west"], needs: { stage: ["palace"] } },
      { id: "knight", label: "기사단장", era: ["west"] },
      { id: "mage", label: "마탑의 주인", era: ["west"], rare: true },
      { id: "esper", label: "S급 능력자", needs: { special: ["guide"] }, era: ["modern", "noir", "sf", "apoc"] },
      { id: "researcher", label: "수석 연구원", era: ["sf"] },
      { id: "leader", label: "생존자 무리의 리더", era: ["apoc"] }
    ]},

    { id: "bot_nature", group: "bottom", name: "성격", source: "리디 인물(수) 키워드 37개", options: [
      { id: "calm", label: "무심하고 담담한", temp: "cold" },
      { id: "prickly", label: "까칠하게 선을 긋는", temp: "cold" },
      { id: "proud", label: "자존심 강하고 도도한", temp: "cold" },
      { id: "strong", label: "겉은 유해도 속이 단단한", temp: "warm" },
      { id: "bright", label: "밝고 명랑한", temp: "warm" },
      { id: "timid", label: "소심하고 눈치 보는", temp: "warm" },
      { id: "kind", label: "다정하고 무른", temp: "warm" },
      { id: "able", label: "유능하고 냉정한", temp: "cold" },
      { id: "hurt", label: "상처가 많아 마음을 닫은", temp: "cold" }
    ]},
    { id: "bot_attitude", group: "bottom", name: "상대를 대하는 태도", source: "리디 인물(수) 키워드, 경쟁 영상의 캐릭터 유형", options: [
      { id: "run", label: "틈만 나면 도망친다", temp: "cold" },
      { id: "wall", label: "예의 바르게 벽을 친다", temp: "cold" },
      { id: "fight", label: "지지 않고 맞선다", temp: "cold" },
      { id: "scheme", label: "속셈을 감추고 접근한다", temp: "cold", rare: true },
      { id: "devote", label: "묵묵히 헌신한다", temp: "warm" },
      { id: "direct", label: "먼저 다가가 직진한다", temp: "warm" },
      { id: "pine", label: "오래 짝사랑해 왔다", temp: "warm" },
      { id: "tempt", label: "장난스럽게 유혹한다", temp: "warm" },
      { id: "trust", label: "속는 줄도 모르고 믿는다", temp: "warm" }
    ]},
    { id: "bot_role", group: "bottom", name: "신분·직업", source: "리디 키워드, 경쟁 영상의 인물 설정", options: [
      { id: "secretary", label: "수행 비서", needs: { stage: ["office", "sharehouse"] }, era: ["modern"] },
      { id: "newbie", label: "신입 사원", needs: { stage: ["office", "sharehouse"] }, era: ["modern"] },
      { id: "rookie", label: "무명 배우", needs: { stage: ["ent", "sharehouse"] }, era: ["modern"] },
      { id: "intern", label: "병원 수련의", needs: { stage: ["hospital"] }, era: ["modern"] },
      { id: "mechanic", label: "정비사", needs: { stage: ["circuit"] }, era: ["modern"], rare: true },
      { id: "trainer", label: "재활 트레이너", era: ["modern", "campus"], needs: { stage: ["pool", "hospital"] } },
      { id: "student", label: "건축학과 대학원생", era: ["campus", "noir"] },
      { id: "transfer", label: "편입생", era: ["campus"] },
      { id: "dealer", label: "카지노 딜러", era: ["noir"] },
      { id: "debtor", label: "빚을 떠안은 가장", era: ["modern", "noir"] },
      { id: "young_master", label: "몰락한 가문의 도련님", era: ["joseon", "west"] },
      { id: "physician", label: "약방의 의원", era: ["joseon"] },
      { id: "hostage", label: "볼모로 온 왕자", era: ["joseon", "west"] },
      { id: "aide", label: "황제의 시종", era: ["west"], needs: { stage: ["palace"] } },
      { id: "healer", label: "전장의 치유사", era: ["west"] },
      { id: "guide", label: "등급 미상의 가이드", needs: { special: ["guide"] }, era: ["modern", "noir", "sf", "apoc"] },
      { id: "subject", label: "실험 대상자", era: ["sf"], rare: true },
      { id: "medic", label: "대피소의 의무병", era: ["apoc"] }
    ]},

    { id: "start", group: "rel", name: "출발점", source: "리디 관계 키워드 20개, 로맨스 트로프 분류", options: [
      { id: "strangers", label: "초면" },
      { id: "enemies", label: "서로 싫어하는 사이" },
      { id: "rivals", label: "오랜 라이벌" },
      { id: "childhood", label: "소꿉친구" },
      { id: "friends", label: "가까운 친구" },
      { id: "reunion", label: "헤어졌다 다시 만난 사이" },
      { id: "firstlove", label: "한쪽만 기억하는 첫사랑" },
      { id: "master", label: "주인과 아랫사람" },
      { id: "onenight", label: "하룻밤을 보내고 모른 척하는 사이", rare: true }
    ]},
    { id: "adhesion", group: "rel", name: "붙여 놓는 장치", source: "로맨스 트로프 분류 116종, 경쟁 영상의 전개", options: [
      { id: "contract", label: "계약 관계" },
      { id: "fakedating", label: "가짜 연애" },
      { id: "marriage", label: "정략혼", era: ["modern", "joseon", "west"] },
      { id: "cohab", label: "갑작스러운 동거" },
      { id: "partner", label: "2인 1조 임무" },
      { id: "guard", label: "경호와 감시" },
      { id: "debt", label: "갚아야 할 빚" },
      { id: "secret", label: "들켜 버린 비밀" },
      { id: "isolation", label: "함께 갇힌 고립 상황" },
      { id: "only", label: "오직 서로만 가능한 치료(진정)", rare: true }
    ]},
    { id: "obstacle", group: "rel", name: "갈라놓는 것", source: "작법 체계의 외적 장애물, 리디 관계 키워드", options: [
      { id: "class", label: "넘을 수 없는 신분 차이" },
      { id: "family", label: "집안의 반대와 정해진 혼처" },
      { id: "org", label: "조직(회사)의 규율" },
      { id: "past", label: "과거의 배신" },
      { id: "misunderstand", label: "풀리지 않은 오해" },
      { id: "rivalman", label: "둘 사이에 끼어든 제삼자" },
      { id: "duty", label: "저버릴 수 없는 임무" },
      { id: "deadline", label: "끝이 정해진 시간" },
      { id: "identity", label: "숨기고 있는 정체" },
      { id: "worldrule", label: "세계의 규칙이 금지한 결합", rare: true }
    ]},

    { id: "frame", group: "plot", name: "플롯 틀", source: "경쟁 영상의 전개 추출, 로맨스 비트 구조(직접 작성)", options: [
      { id: "f1", label: "첫 충돌", desc: "위협적인 첫 만남 → 약점을 쥠 → 뜻밖의 빈틈에 흥미 → 다시 찾아오며 끝" },
      { id: "f2", label: "들킨 마음", desc: "평소처럼 다투는 둘 → 한쪽의 진심이 사고처럼 드러남 → 모른 척 → 물러설 수 없는 한마디로 끝" },
      { id: "f3", label: "하룻밤 뒤의 급변", desc: "미묘한 하룻밤 → 어색한 다음 날 → 외부 사건이 터짐 → 서로를 찾으며 끝" },
      { id: "f4", label: "질투가 여는 문", desc: "제삼자의 등장 → 서운함과 질투 → 한밤의 대면 → 억눌렀던 감정이 터지며 끝" },
      { id: "f5", label: "보호가 드러내는 진심", desc: "위기에 빠진 한쪽 → 다른 쪽이 규칙을 어기고 구함 → 대가를 치름 → 이유를 묻는 질문으로 끝" },
      { id: "f6", label: "계약의 진짜 목적", desc: "조건뿐인 관계 → 선을 넘는 순간들 → 계약의 숨은 목적이 드러남 → 선택을 요구하며 끝" },
      { id: "f7", label: "떠나려는 순간", desc: "관계를 끝내려는 한쪽 → 붙잡지 못하는 다른 쪽 → 마지막 순간의 고백 → 답을 듣기 전에 끝" },
      { id: "f8", label: "돌아온 사람", desc: "잊으려던 사람이 다시 나타남 → 달라진 지위 → 과거의 진실 한 조각 → 처음과 뒤바뀐 관계로 끝" },
      { id: "f9", label: "정체의 반전", desc: "믿고 의지하던 상대 → 작은 어긋남들 → 정체가 드러남 → 그래도 손을 놓지 못하며 끝" }
    ]},
    { id: "tone", group: "plot", name: "분위기", source: "리디 분위기 키워드, AO3 태그 상위(분위기·톤)", options: [
      { id: "sweet", label: "달달하고 포근하게" },
      { id: "tension", label: "아슬아슬한 긴장감으로" },
      { id: "angst", label: "애절하고 아프게" },
      { id: "comic", label: "코믹하고 경쾌하게" },
      { id: "dark", label: "어둡고 위태롭게" },
      { id: "calm", label: "잔잔하고 서정적으로" }
    ]},

    { id: "inner", group: "extra", name: "변하는 쪽의 내면", optional: true, on: true, source: "캐릭터 작법 체계(상처 → 거짓 믿음 → 필요), 직접 작성", options: [
      { id: "i1", label: "버려진 기억", desc: "상처: 가장 믿던 사람에게 버려졌다 / 믿음: 먼저 떠나야 다치지 않는다 / 필요: 붙잡아 달라고 말하는 것" },
      { id: "i2", label: "쓸모로만 사랑받음", desc: "상처: 능력이 있을 때만 인정받았다 / 믿음: 쓸모없어지면 버려진다 / 필요: 아무것도 하지 않아도 곁에 있어도 된다는 확인" },
      { id: "i3", label: "지키지 못한 사람", desc: "상처: 소중한 사람을 지키지 못했다 / 믿음: 가까이 두면 다치게 한다 / 필요: 혼자 지려던 짐을 나누는 것" },
      { id: "i4", label: "빚진 삶", desc: "상처: 남의 희생으로 살아남았다 / 믿음: 나는 행복할 자격이 없다 / 필요: 스스로를 위해 무언가를 원하는 것" },
      { id: "i5", label: "가면으로 살아옴", desc: "상처: 본모습을 보였다가 조롱당했다 / 믿음: 진짜 나를 알면 떠난다 / 필요: 가면을 벗고도 받아들여지는 경험" },
      { id: "i6", label: "배신의 기억", desc: "상처: 믿었던 사람에게 이용당했다 / 믿음: 호의에는 반드시 값이 있다 / 필요: 값없는 호의를 받아들이는 것" },
      { id: "i7", label: "정해진 길", desc: "상처: 한 번도 스스로 고른 적이 없다 / 믿음: 내 뜻은 중요하지 않다 / 필요: 처음으로 직접 선택하는 것" }
    ]},
    { id: "arc_owner", group: "extra", name: "변하는 쪽", optional: true, on: true, source: "한쪽만 변화하는 구성(작법 체계)", options: [
      { id: "top", label: "공" }, { id: "bottom", label: "수" }
    ]},
    { id: "twist", group: "extra", name: "반전", optional: true, on: true, source: "경쟁 영상의 반전 추출(반전 위치의 중앙값 74%), 직접 작성", options: [
      { id: "t1", label: "정체 반전", desc: "상대가 사실은 적, 은인, 또는 오래 찾던 그 사람이었다" },
      { id: "t2", label: "감정 반전", desc: "이용하려던 쪽이 먼저 진심이 되어 있었다" },
      { id: "t3", label: "시간 반전", desc: "이 만남은 처음이 아니었다(한쪽만 기억한다)" },
      { id: "t4", label: "목적 반전", desc: "묶어 둔 장치의 진짜 목적이 보호(또는 복수)였다" },
      { id: "t5", label: "장르 반전", desc: "로맨스로 가던 이야기에 전혀 다른 위기가 터진다", rare: true },
      { id: "t6", label: "지위 반전", desc: "아래에 있던 쪽이 사실은 더 큰 힘을 쥐고 있었다" }
    ]},
{ id: "motif", group: "extra", name: "넣을 장면·소재", optional: true, on: true, source: "AO3와 일본 소설의 태그에서 뽑은 장면·소재", options: [] },
    { id: "rival", group: "side", name: "라이벌 (둘 사이에 끼어드는 사람)", optional: true, on: false, source: "조연의 기능 분류(작법 체계), 직접 작성", options: [] },
    { id: "ally", group: "side", name: "조력자 (속마음을 털어놓는 사람)", optional: true, on: false, source: "조연의 기능 분류(작법 체계), 직접 작성", options: [] },
    { id: "blocker", group: "side", name: "방해자 (갈라놓는 힘을 대표하는 사람)", optional: true, on: false, source: "조연의 기능 분류(작법 체계), 직접 작성", options: [] }
  ],
  // 함께 나오지 않게 할 쌍(금지)과 잘 맞는 쌍. "칸id:선택지id" 형식.
  forbid: [
    ["start:childhood", "start:strangers"],
    ["special:guide", "adhesion:marriage"],
    ["start:strangers", "obstacle:past"],
    ["start:strangers", "frame:f8"],
    ["start:friends", "frame:f1"],
    ["start:childhood", "frame:f1"]
  ],
  boost: [
    ["special:guide", "adhesion:only"],
    ["special:guide", "top_role:esper"],
    ["special:guide", "bot_role:guide"],
    ["special:omega", "obstacle:worldrule"],
    ["start:reunion", "frame:f8"],
    ["start:enemies", "frame:f2"],
    ["adhesion:contract", "frame:f6"],
    ["adhesion:contract", "twist:t4"],
    ["obstacle:identity", "frame:f9"],
    ["obstacle:identity", "twist:t1"],
    ["obstacle:rivalman", "frame:f4"],
    ["special:regress", "twist:t3"],
    ["start:firstlove", "twist:t3"],
    ["start:master", "obstacle:class"],
    ["top_attitude:use", "twist:t2"],
    ["adhesion:guard", "frame:f5"]
  ],
  // AI로 채우기에 쓰는 Gemini 모델
  // 앞의 모델이 한도를 넘었거나 혼잡하면 다음 모델로 넘어간다.
  ai: { models: ["gemini-3.8-flash", "gemini-3.5-flash-lite"] },
  // 형식: 같은 조합을 어떤 길이와 구성으로 만들지. prompt 는 "프롬프트 복사"에 쓰인다.
  formats: [
    { id: "trailer", label: "트레일러", note: "30초~1분", prompt: "아래 조합으로 유튜브용 BL 숏드라마의 트레일러(30초~1분)를 기획해 줘.\n\n공통 조건\n- 등장인물은 모두 성인이다. 성적인 묘사는 넣지 않고, 감정선과 관계의 긴장으로 끌고 간다.\n- 특정 작품의 설정, 이름, 대사를 가져오지 않는 오리지널 이야기다.\n- 유튜브에 올리는 AI 영상이므로, 장면은 화면으로 보여 줄 수 있는 행동과 표정 중심으로 쓴다.\n\n트레일러의 목표\n- 목적은 하나다. 끝까지 보게 하고, 본편을 당장 보고 싶게 만드는 것.\n- 설명하지 않는다. 가장 센 장면부터 던지고, 컷은 빠르게 넘긴다. 한 컷은 1~3초를 넘기지 않는다.\n- 두 사람 사이의 긴장이 가장 높은 순간(닿을 듯한 거리, 위협과 끌림이 섞인 한마디, 무너지는 표정)을 아끼지 않고 쓴다.\n- 가장 궁금한 질문 하나를 만들고, 답은 절대 보여 주지 않는다. 마지막 컷은 그 질문이 가장 커진 순간에서 자른다.\n- 대사는 짧고 강한 것 2~3줄만 쓴다. 한 줄은 제목이나 썸네일에 그대로 쓸 수 있을 만큼 세야 한다.\n\n해 줄 일\n0. 첫 3초 훅을 서로 다른 방식으로 3개 제안하고(충격적인 한 장면 / 도발적인 대사 / 반전을 선언하는 자막), 가장 센 것을 골라 이유를 말한다\n1. 이야기 전체를 한두 문장으로 줄인 로그라인 3개와, 그중 하나를 고른 이유\n2. 두 주인공의 이름, 겉모습과 속마음을 각각 두 줄로\n3. 트레일러의 컷 구성: 첫 3초 훅 → 세계관을 알려 주는 한 줄과 배경 컷 → 감정이 쌓이는 컷 3~5개(시선, 거리, 손) → 반전을 암시하되 답은 보여 주지 않는 컷 → 제목. 컷마다 시간, 화면, 대사나 자막을 적는다.\n4. 트레일러가 끝났을 때 시청자에게 남는 질문 한 문장\n5. 제목 후보 3개와 썸네일로 쓸 한 컷" },
    { id: "single", label: "단편", note: "4~5분 한 편", prompt: "아래 조합으로 유튜브용 BL 숏드라마 단편(4~5분, 한 편으로 완결)을 기획해 줘.\n\n공통 조건\n- 등장인물은 모두 성인이다. 성적인 묘사는 넣지 않고, 감정선과 관계의 긴장으로 끌고 간다.\n- 특정 작품의 설정, 이름, 대사를 가져오지 않는 오리지널 이야기다.\n- 유튜브에 올리는 AI 영상이므로, 장면은 화면으로 보여 줄 수 있는 행동과 표정 중심으로 쓴다.\n\n해 줄 일\n1. 서로 다른 방향의 로그라인 5개\n2. 그중 가장 좋은 하나를 골라 이유를 말하고, 한 단락 줄거리로 늘리기\n3. 두 주인공의 이름, 겉모습과 속마음, 원하는 것을 각각 세 줄로\n4. 장면 7개(첫 3초 훅, 상황, 붙음, 가까워지는 순간, 급전, 선택, 마지막 이미지)와 대략의 시간. 반전은 전체의 60~85% 지점에 한 번만 둔다.\n5. 30초 트레일러의 컷 4개와 제목 후보 3개" },
    { id: "series5", label: "시리즈 5화", note: "화당 약 5분", episodes: 5 },
    { id: "series10", label: "시리즈 10화", note: "화당 약 5분", episodes: 10 }
  ],
  // 시리즈의 한 화를 5분 분량으로 펼칠 때 쓰는 지시문. {E} 는 화 번호, {N} 은 전체 화 수.
  episodePrompt: "아래는 유튜브용 BL 숏드라마 시리즈(전체 {N}화, 화당 약 5분)의 기획이다. 이 가운데 {E}화의 내용을 5분 분량으로 자세히 써 줘.\n\n조건\n- 등장인물은 모두 성인이다. 성적인 묘사는 넣지 않고, 감정선과 관계의 긴장으로 끌고 간다.\n- 기획에 정해진 인물의 이름, 외형, 말투와 앞뒤 화의 흐름을 그대로 지킨다. 이 화에서 관계는 한 단계만 움직인다.\n- 첫 15초 안에 붙잡는다. 앞 화의 끊긴 장면을 받아서 열거나, 이 화에서 가장 긴장된 순간으로 연다.\n- 설명만 하는 장면은 넣지 않는다. 화면으로 보여 줄 수 있는 행동과 표정, 짧은 대사로 쓴다.\n- 마지막 장면은 다음 화를 누르게 만드는 지점에서 끊는다(마지막 화라면 감정을 해소하는 장면으로 닫는다).\n\n해 줄 일\n1. {E}화의 한 줄 요약과, 이 화에서 관계가 어디에서 어디로 움직이는지\n2. 장면 7개의 표: 시간(0:00부터 약 5:00까지) / 장면의 역할(첫 훅, 상황, 붙음, 가까워지는 순간, 급전, 선택, 마지막 이미지) / 화면에 보이는 것 / 핵심 대사 / 시청자가 느낄 감정\n3. 이 화에서 깔거나 회수하는 복선\n4. 마지막 컷의 묘사와, 화면에 띄울 마지막 자막 한 줄\n5. 이 화의 제목 후보 3개와 썸네일로 쓸 한 컷",
  seriesPrompt: "아래 조합으로 유튜브용 BL 숏드라마 시리즈(전체 {N}화, 화당 약 5분)를 기획해 줘.\n\n공통 조건\n- 등장인물은 모두 성인이다. 성적인 묘사는 넣지 않고, 감정선과 관계의 긴장으로 끌고 간다.\n- 특정 작품의 설정, 이름, 대사를 가져오지 않는 오리지널 이야기다.\n- 유튜브에 올리는 AI 영상이므로, 장면은 화면으로 보여 줄 수 있는 행동과 표정 중심으로 쓴다.\n\n시리즈 조건\n- 관계를 한 번에 다 쓰지 않는다. 만남 → 끌림 → 위기(멀어짐) → 되찾음의 네 구간을 {N}화에 나누어 배치한다.\n- 조합에 있는 반전은 1화에 쓰지 않는다. 초반 화에 복선을 깔고 중반 이후에 터뜨린다.\n- 갈라놓는 것은 작은 것에서 시작해 화가 갈수록 커진다.\n- 마지막 화를 뺀 모든 화는 다음 화가 궁금해지는 장면(클리프행어)으로 끝낸다.\n\n1화의 조건 (가장 중요하다. 1화가 약하면 아무도 2화를 보지 않는다)\n- 첫 15초 안에 시청자를 붙잡는다. 배경 설명으로 시작하지 않고, 두 사람이 부딪치는 가장 긴장된 순간부터 연다.\n- 1화 안에서 이 시리즈가 주는 재미(두 사람의 관계에서만 나오는 긴장과 설렘)를 한 번은 제대로 맛보게 한다. 아껴 두지 않는다.\n- 1화가 끝날 때 시청자의 머릿속에 큰 질문 하나가 남아야 한다. 이 질문이 시리즈 전체를 끌고 간다.\n- 1화의 마지막 장면은 시리즈 전체에서 가장 강한 클리프행어 가운데 하나여야 한다.\n- 세계관과 인물 소개는 사건 속에 녹인다. 설명만 하는 장면은 넣지 않는다.\n\n해 줄 일\n0. 1화의 첫 15초 훅을 서로 다른 방식으로 3개 제안하고, 가장 센 것을 골라 이유를 말한다\n1. 시리즈 전체의 로그라인 3개와, 그중 하나를 고른 이유\n2. 전체 줄거리 한 단락(시작, 중간의 큰 사건, 결말)\n3. 고정 자산: 두 주인공의 이름, 나이, 외형, 의상, 말투와 주 무대 2~3곳. 화마다 똑같이 유지할 수 있게 구체적으로 적는다.\n4. 두 주인공의 겉모습과 속마음, 원하는 것, 숨긴 것\n5. 화별 표({N}화 전부): 화 제목 / 이번 화의 사건 / 관계가 어디에서 어디로 움직이는가 / 깔아 두는 복선 또는 회수하는 복선 / 끊는 장면\n6. 1화의 장면 7개(첫 3초 훅, 상황, 붙음, 가까워지는 순간, 급전, 선택, 마지막 이미지)와 대략의 시간. 장면마다 화면, 핵심 대사 한 줄, 시청자가 느낄 감정을 적는다. 끝에 '1화를 본 사람이 2화를 누르는 이유'를 한 문장으로 적는다\n7. 1~3화의 장면으로 만드는 30초 트레일러의 컷 4개와, 시리즈 제목 후보 3개",
  prompt: "아래 조합으로 유튜브용 BL 숏드라마의 아이디어를 만들어 줘.\n\n조건\n- 본편은 약 4분, 마지막은 다음 화가 궁금해지는 장면으로 끝낸다.\n- 등장인물은 모두 성인이다. 성적인 묘사는 넣지 않고, 감정선과 관계의 긴장으로 끌고 간다.\n- 특정 작품의 설정, 이름, 대사를 가져오지 않는 오리지널 이야기다.\n\n해 줄 일\n1. 서로 다른 방향의 로그라인(한두 문장 요약) 5개\n2. 그중 가장 좋은 하나를 골라 이유를 말하고, 한 단락 줄거리로 늘리기\n3. 두 주인공의 이름, 겉모습과 속마음, 원하는 것을 각각 세 줄로\n4. 4분 본편의 장면 7개(첫 3초 훅, 상황, 붙음, 가까워지는 순간, 급전, 선택, 마지막 이미지)와 대략의 시간\n5. 30초 트레일러의 컷 4개와 제목 후보 3개"
  ,
  // 인기작에서 시작하기. 값은 선택지 id 이거나, 목록에 없는 경우 글 그대로 적는다.
  // 작품의 이름·고유 설정·대사는 옮기지 않고, 유형 수준으로만 적는다.
  presets: [
 {
  "id": "yt_outofline",
  "title": "OUT OF LINE",
  "by": "CLIFF STUDIO",
  "views": "1화 280만 회",
  "source": "경쟁 유튜브 영상(직접 추출한 기록)",
  "summary": "한집에 사는 앙숙 + 로맨스 도중 터지는 좀비 사태",
  "values": {
   "era": "campus",
   "stage": "한집과 대학 캠퍼스",
   "special": "감염 사태가 퍼지기 시작함",
   "top_nature": "sly",
   "top_attitude": "tease",
   "top_role": "인기 많은 운동부 에이스",
   "bot_nature": "prickly",
   "bot_attitude": "wall",
   "bot_role": "그 집에 얹혀사는 동갑내기",
   "start": "enemies",
   "adhesion": "cohab",
   "obstacle": "misunderstand",
   "frame": "f3",
   "tone": "tension",
   "twist": "t5"
  },
  "note": "원작의 인물은 고등학생입니다. 이 뷰어의 기준에 맞춰 성인 대학생으로 옮겼습니다."
 },
 {
  "id": "yt_keunnom",
  "title": "큰놈을 들였다",
  "by": "MORAK STUDIO",
  "views": "2화 140만 회",
  "source": "경쟁 유튜브 영상(직접 추출한 기록)",
  "summary": "도련님과 머슴, 정략혼 앞에서 드러나는 마음",
  "values": {
   "era": "joseon",
   "stage": "manor",
   "special": "none",
   "top_nature": "묵묵하고 충직한",
   "top_attitude": "devote",
   "top_role": "servant",
   "bot_nature": "proud",
   "bot_attitude": "direct",
   "bot_role": "명문가의 도련님",
   "start": "master",
   "adhesion": "한 지붕 아래의 주종 관계",
   "obstacle": "family",
   "frame": "f4",
   "tone": "angst",
   "twist": "t2"
  },
  "note": ""
 },
 {
  "id": "yt_itsme",
  "title": "잇츠미",
  "by": "lulalula BL",
  "views": "1화 112만 회",
  "source": "경쟁 유튜브 영상(직접 추출한 기록)",
  "summary": "위험한 조직원이 평범한 대학생의 약점을 쥐고 다시 찾아옴",
  "values": {
   "era": "noir",
   "stage": "대학생의 자취방",
   "special": "none",
   "top_nature": "cold",
   "top_attitude": "use",
   "top_role": "조직의 행동대원",
   "bot_nature": "timid",
   "bot_attitude": "run",
   "bot_role": "student",
   "start": "strangers",
   "adhesion": "secret",
   "obstacle": "org",
   "frame": "f1",
   "tone": "tension",
   "twist": "t4"
  },
  "note": ""
 },
 {
  "id": "yt_water",
  "title": "물 밖에서",
  "by": "MOVEND Studios",
  "views": "1화 104만 회",
  "source": "경쟁 유튜브 영상(직접 추출한 기록)",
  "summary": "취재하는 사람과 물을 떠난 전직 선수, 느린 치유",
  "values": {
   "era": "modern",
   "stage": "pool",
   "special": "none",
   "top_nature": "wounded",
   "top_attitude": "push",
   "top_role": "부상으로 은퇴한 수영 코치",
   "bot_nature": "calm",
   "bot_attitude": "devote",
   "bot_role": "다큐멘터리 PD",
   "start": "strangers",
   "adhesion": "취재하는 사람과 취재 대상",
   "obstacle": "들추고 싶지 않은 과거의 상처",
   "frame": "f7",
   "tone": "calm"
  },
  "note": ""
 },
 {
  "id": "yt_brakeone",
  "title": "브레이크 원",
  "by": "DIRTY PLAY",
  "views": "1화 84만 회",
  "source": "경쟁 유튜브 영상(직접 추출한 기록)",
  "summary": "무패의 챔피언과 그를 꺾으려는 만년 2위",
  "values": {
   "era": "modern",
   "stage": "circuit",
   "special": "none",
   "top_nature": "arrogant",
   "top_attitude": "tease",
   "top_role": "무패의 챔피언 드라이버",
   "bot_nature": "proud",
   "bot_attitude": "fight",
   "bot_role": "만년 2위 드라이버",
   "start": "rivals",
   "adhesion": "위험한 거래",
   "obstacle": "한쪽의 일방적인 은퇴 선언",
   "frame": "f6",
   "tone": "tension"
  },
  "note": ""
 },
 {
  "id": "yt_dokbae",
  "title": "독배",
  "by": "FANTAMANTIC",
  "views": "1화 79만 회",
  "source": "경쟁 유튜브 영상(직접 추출한 기록)",
  "summary": "사라졌던 첫사랑이 톱스타가 되어, 가족으로 돌아옴",
  "values": {
   "era": "modern",
   "stage": "ent",
   "special": "none",
   "top_nature": "sly",
   "top_attitude": "direct",
   "top_role": "actor",
   "bot_nature": "prickly",
   "bot_attitude": "wall",
   "bot_role": "방송국 예능 PD",
   "start": "reunion",
   "adhesion": "부모의 재혼으로 가족이 될 처지",
   "obstacle": "past",
   "frame": "f8",
   "tone": "tension",
   "twist": "t1"
  },
  "note": ""
 },
 {
  "id": "yt_source",
  "title": "출처 미상의 사랑",
  "by": "XEFTLAS",
  "views": "1화 75만 회",
  "source": "경쟁 유튜브 영상(직접 추출한 기록)",
  "summary": "기억을 사고파는 세계, 이식된 기억 속의 낯선 사람",
  "values": {
   "era": "sf",
   "stage": "기억 이식 기업의 본사",
   "special": "memory",
   "top_nature": "cold",
   "top_attitude": "pine",
   "top_role": "기억 기술 기업의 임원",
   "bot_nature": "proud",
   "bot_attitude": "tempt",
   "bot_role": "톱모델",
   "start": "기억 속에서만 본 낯선 사람",
   "adhesion": "출처를 알 수 없는 기억",
   "obstacle": "identity",
   "frame": "f9",
   "tone": "tension",
   "twist": "t3"
  },
  "note": ""
 },
 {
  "id": "yt_bluff",
  "title": "CALL MY BLUFF",
  "by": "CLIFF STUDIO",
  "views": "1화 66만 회",
  "source": "경쟁 유튜브 영상(직접 추출한 기록)",
  "summary": "카지노 오너와 잠입한 해결사의 신경전",
  "values": {
   "era": "noir",
   "stage": "casino",
   "special": "none",
   "top_nature": "sly",
   "top_attitude": "tease",
   "top_role": "암흑가 가문의 차남이자 카지노 오너",
   "bot_nature": "able",
   "bot_attitude": "fight",
   "bot_role": "잠입한 해결사",
   "start": "enemies",
   "adhesion": "넘겨받아야 하는 표적",
   "obstacle": "duty",
   "frame": "f1",
   "tone": "tension",
   "twist": "t4"
  },
  "note": ""
 },
 {
  "id": "yt_dog",
  "title": "도망친 개",
  "by": "블루룸",
  "views": "1화 44만 회",
  "source": "경쟁 유튜브 영상(직접 추출한 기록)",
  "summary": "비 오는 밤 쓰러진 남자를 집에 들인 다정한 사람",
  "values": {
   "era": "noir",
   "stage": "유기견 센터와 수의 집",
   "special": "none",
   "top_nature": "wounded",
   "top_attitude": "push",
   "top_role": "조직에서 도망친 남자",
   "bot_nature": "kind",
   "bot_attitude": "devote",
   "bot_role": "유기견 센터 직원",
   "start": "strangers",
   "adhesion": "다친 사람을 집에 들임",
   "obstacle": "뒤쫓아 오는 조직",
   "frame": "f5",
   "tone": "angst"
  },
  "note": ""
 },
 {
  "id": "yt_still",
  "title": "STILL 스틸",
  "by": "ONGI",
  "views": "1화 41만 회",
  "source": "경쟁 유튜브 영상(직접 추출한 기록)",
  "summary": "미등록 능력자와 단속 기관의 책임자, 단 한 사람만 가능한 진정",
  "values": {
   "era": "apoc",
   "stage": "ruin",
   "special": "guide",
   "top_nature": "cold",
   "top_attitude": "protect",
   "top_role": "대응 기관의 본부장(가이드)",
   "bot_nature": "strong",
   "bot_attitude": "run",
   "bot_role": "미등록 능력자",
   "start": "한쪽만 상대를 알고 있는 사이",
   "adhesion": "only",
   "obstacle": "단속하는 쪽과 단속당하는 쪽",
   "frame": "f5",
   "tone": "angst",
   "twist": "t3"
  },
  "note": ""
 },
 {
  "id": "yt_chimhyang_au",
  "title": "침향 외전(현대물)",
  "by": "Late Blue Night",
  "views": "1화 40만 회",
  "source": "경쟁 유튜브 영상(직접 추출한 기록)",
  "summary": "논란의 스타 선수와 그를 맡은 브랜드 이사, 어디선가 본 얼굴",
  "values": {
   "era": "modern",
   "stage": "스포츠 브랜드 본사",
   "special": "전생의 인연",
   "top_nature": "sly",
   "top_attitude": "direct",
   "top_role": "논란 많은 스타 펜싱 선수",
   "bot_nature": "able",
   "bot_attitude": "wall",
   "bot_role": "스포츠 브랜드의 이사",
   "start": "strangers",
   "adhesion": "전담 관리 계약",
   "obstacle": "org",
   "frame": "f6",
   "tone": "tension",
   "twist": "t3"
  },
  "note": ""
 },
 {
  "id": "m_campus_rivals",
  "title": "시맨틱 에러 유형",
  "by": "한국 BL 소설·드라마",
  "views": "",
  "source": "널리 알려진 작품(기억에 근거한 유형 정리, 확인 필요)",
  "summary": "원칙주의 공대생과 인기 많은 선배, 조별 과제에서 시작된 악연",
  "values": {
   "era": "campus",
   "stage": "공대와 디자인과가 섞인 캠퍼스",
   "special": "none",
   "top_nature": "sly",
   "top_attitude": "tease",
   "top_role": "졸업을 앞둔 인기 많은 선배",
   "bot_nature": "원칙만 따지는 무뚝뚝한",
   "bot_attitude": "wall",
   "bot_role": "컴퓨터공학과 학생",
   "start": "enemies",
   "adhesion": "악연에서 시작된 공동 작업",
   "obstacle": "deadline",
   "frame": "f2",
   "tone": "comic"
  },
  "note": ""
 },
 {
  "id": "m_xianxia_return",
  "title": "마도조사 유형",
  "by": "중국 단메이 소설",
  "views": "",
  "source": "널리 알려진 작품(기억에 근거한 유형 정리, 확인 필요)",
  "summary": "악인으로 죽었던 사람이 돌아오고, 과묵한 옛 인연이 곁을 지킴",
  "values": {
   "era": "동양풍 선협 세계",
   "stage": "수행 문파와 강호",
   "special": "죽었던 사람이 남의 몸으로 돌아옴",
   "top_nature": "과묵하고 규율에 엄격한",
   "top_attitude": "devote",
   "top_role": "명문 문파의 모범 수행자",
   "bot_nature": "bright",
   "bot_attitude": "tempt",
   "bot_role": "악명 높던 이단의 창시자",
   "start": "reunion",
   "adhesion": "함께 사건을 추적하는 여정",
   "obstacle": "세상이 한쪽을 악인으로 기억함",
   "frame": "f9",
   "tone": "angst",
   "twist": "t1"
  },
  "note": ""
 },
 {
  "id": "m_devoted_ghost",
  "title": "천관사복 유형",
  "by": "중국 단메이 소설",
  "views": "",
  "source": "널리 알려진 작품(기억에 근거한 유형 정리, 확인 필요)",
  "summary": "몰락한 신관과, 오랜 세월 한 사람만 바라본 두려움의 대상",
  "values": {
   "era": "동양풍 신선 세계",
   "stage": "인간계와 귀신의 영역",
   "special": "nonhuman",
   "top_nature": "한 사람에게만 다정한",
   "top_attitude": "devote",
   "top_role": "모두가 두려워하는 귀왕",
   "bot_nature": "kind",
   "bot_attitude": "trust",
   "bot_role": "몰락한 태자 출신의 신관",
   "start": "firstlove",
   "adhesion": "곁을 맴도는 정체 모를 동행",
   "obstacle": "identity",
   "frame": "f9",
   "tone": "angst",
   "twist": "t1"
  },
  "note": ""
 },
 {
  "id": "m_office_mind",
  "title": "체리 마호 유형",
  "by": "일본 BL 만화·드라마",
  "views": "",
  "source": "널리 알려진 작품(기억에 근거한 유형 정리, 확인 필요)",
  "summary": "닿으면 마음이 들리는 능력, 완벽한 동료의 짝사랑을 알아 버림",
  "values": {
   "era": "modern",
   "stage": "office",
   "special": "닿으면 상대의 속마음이 들림",
   "top_nature": "kind",
   "top_attitude": "pine",
   "top_role": "모두가 인정하는 에이스 사원",
   "bot_nature": "timid",
   "bot_attitude": "상대의 마음을 알고 당황한다",
   "bot_role": "눈에 띄지 않는 회사원",
   "start": "같은 팀의 동기",
   "adhesion": "들려 버린 속마음",
   "obstacle": "자신 없는 한쪽의 망설임",
   "frame": "f2",
   "tone": "sweet"
  },
  "note": ""
 },
 {
  "id": "m_fake_dating",
  "title": "2gether 유형",
  "by": "태국 BL 드라마",
  "views": "",
  "source": "널리 알려진 작품(기억에 근거한 유형 정리, 확인 필요)",
  "summary": "가짜 연애로 시작했지만, 한쪽은 오래전부터 진심이었음",
  "values": {
   "era": "campus",
   "stage": "club",
   "special": "none",
   "top_nature": "무심해 보이는",
   "top_attitude": "pine",
   "top_role": "캠퍼스의 인기 밴드부원",
   "bot_nature": "bright",
   "bot_attitude": "direct",
   "bot_role": "부탁하러 찾아온 신입생",
   "start": "strangers",
   "adhesion": "fakedating",
   "obstacle": "misunderstand",
   "frame": "f6",
   "tone": "comic",
   "twist": "t3"
  },
  "note": ""
 }
],
  // 업데이트 내역. 뷰어를 고칠 때마다 맨 위에 한 항목을 더한다.
  changelog: [
 {
  "v": "0.9",
  "date": "2026-12-17",
  "items": [
   "수집 자료(AO3 419만 건, 일본 소설 5만 6천 건, AniList, MangaDex, 경쟁 유튜브 영상)의 태그 3,069종을 분류하고 정리하여 선택지 약 290개를 더했습니다. 선택지마다 근거 건수와 자료 이름이 표시됩니다.",
   "주변 인물 묶음을 추가했습니다(라이벌, 조력자, 방해자). 시리즈 형식을 고르면 자동으로 켜집니다.",
   "'넣을 장면·소재' 칸을 추가했습니다.",
   "칸의 선택지 목록에서 글자를 입력하면 바로 검색됩니다.",
   "칸 구성이 바뀌어도 이전에 저장된 상태 때문에 화면이 멈추지 않게 고쳤고, 직접 입력한 글자가 화면을 깨뜨리지 않게 고쳤습니다."
  ]
 },
 {
  "v": "0.8",
  "date": "2026-12-17",
  "items": [
   "시리즈의 화별 표에서 화를 하나 눌러 그 화의 5분 분량(장면 7개, 대사, 마지막 컷)을 AI로 펼칠 수 있습니다."
  ]
 },
 {
  "v": "0.7",
  "date": "2026-12-17",
  "items": [
   "트레일러 프롬프트를 '당장 보고 싶게 만든다'는 목표에 맞춰 고쳤습니다(첫 3초 훅 3안, 빠른 컷, 답을 숨긴 질문).",
   "시리즈 프롬프트에 1화의 조건을 넣었습니다(첫 15초 훅, 재미를 아끼지 않기, 큰 질문 하나, 가장 강한 클리프행어).",
   "AI로 채우기가 한도를 넘은 모델 대신 다음 모델로 넘어갑니다."
  ]
 },
 {
  "v": "0.6",
  "date": "2026-12-17",
  "items": [
   "왼쪽 설정의 이름을 쉬운 말로 바꿨습니다(뻔하지 않은 설정 섞기, 어울리는 것끼리만 뽑기).",
   "화면에 쓰인 용어 전체를 용어집.md 로 내보냈습니다."
  ]
 },
 {
  "v": "0.5",
  "date": "2026-12-17",
  "items": [
   "인기작에서 시작하기: 경쟁 유튜브 영상 11편과 널리 알려진 작품 5편의 유형 조합을 불러올 수 있습니다.",
   "업데이트 내역 보기를 추가했습니다."
  ]
 },
 {
  "v": "0.4",
  "date": "2026-12-17",
  "items": [
   "'이 조합으로 만들기'를 추가했습니다. 형식 탭(트레일러, 단편, 시리즈 5화, 시리즈 10화)을 누르면 뼈대가 바로 나옵니다.",
   "'AI로 채우기'로 Gemini가 쓴 줄거리를 화면에서 받을 수 있습니다.",
   "낯선 선택지와 궁합 규칙을 바꾸면 바로 다시 뽑습니다."
  ]
 },
 {
  "v": "0.3",
  "date": "2026-12-17",
  "items": [
   "칸을 눌러 여는 패널에서 직접 입력할 수 있습니다. 입력한 값은 목록에 남습니다."
  ]
 },
 {
  "v": "0.2",
  "date": "2026-12-17",
  "items": [
   "loom의 디자인 기준(흰 바탕, 초록 포인트, Pretendard, 왼쪽 사이드바)으로 화면을 다시 구성했습니다.",
   "형식 선택과 형식별 프롬프트를 추가했습니다."
  ]
 },
 {
  "v": "0.1",
  "date": "2026-12-17",
  "items": [
   "첫 버전. 칸 18개와 손으로 채운 선택지 168개, 다시 뽑기, 칸 잠금, 저장, 프롬프트 복사."
  ]
 }
]
};
