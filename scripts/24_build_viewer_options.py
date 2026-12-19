"""선택지 대량 추출 4단계: 정리된 선택지를 사람이 한 번 더 거르고 viewer/options.js 로 내보낸다.

입력: data/options/curated.json
출력: viewer/options.js  (window.EXTRA = {칸 id: [선택지]})
- 뷰어는 data.js 의 손으로 채운 선택지에 이 파일의 선택지를 더해 쓴다(이름이 같으면 근거만 붙인다).
- count 는 그 표현이 붙은 작품 수(여러 자료의 합), src 는 자료 이름이다.
실행: python3 scripts/24_build_viewer_options.py
"""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
with open(ROOT / "data" / "options" / "curated.json", encoding="utf-8") as fh:
    cur = json.load(fh)

SRC_NAME = {"ao3": "AO3", "syosetu": "일본 소설", "syosetu_r18": "일본 소설(성인)", "anilist": "AniList", "mangadex": "MangaDex",
            "youtube": "경쟁 유튜브 영상", "trope_taxonomy": "로맨스 트로프 분류", "ridi": "리디 키워드"}
SLOT_MAP = {"era": "era", "stage": "stage", "special": "special", "nature_top": "top_nature", "nature_bottom": "bot_nature", "attitude_top": "top_attitude",
            "attitude_bottom": "bot_attitude", "role_top": "top_role", "role_bottom": "bot_role", "start": "start", "adhesion": "adhesion",
            "obstacle": "obstacle", "tone": "tone", "twist": "twist", "motif": "motif"}

# 사람이 거른 것: 빼는 이름
DROP = set("""문신이 있는|잔인하고 가해적인|끼를 부리는|가족애가 깊은|건강한 체격의|외국인인|사투리를 쓰는|중년의|마음이 꼬인
흡연|체중 변화|공황 발작|환각|마사지|코스튬 플레이|연락|날씨 배경|나이 차이|종교적 상징|각인|정서적 교감|액션과 모험|몸싸움|부상|흉터|불면증|심리 상담|안경|사투리|전쟁|음악|꽃|눈물|티격태격
마인드 컨트롤|돔섭 세계관|상식 개변 세계관|신체 변이|역순 서사|아포칼립스|현대 판타지|운명적 만남|비밀 신분|의인화|마법 세계관
타임 스킵|예측 불가 반전|인큐버스|호스트|오타쿠|평범한 사람|악역|고아|복수자|도망자|세계 최강자|인외 존재
헤이세이 레트로|대체역사|전쟁 후|미래 SF|서양풍 판타지|현대 범죄물|대학 캠퍼스|현대 도시|동양풍 시대극|아포칼립스
제 감정을 부정한다|서로 신뢰한다|순종적이다|속박한다|거칠게 다룬다|상대의 외모에 반한다|역습한다
정체성 혼란|깊은 트라우마|소중한 사람의 상실|지독한 협박과 위협|대재앙
정의하기 애매한 사이|가족 같은 사이|인간과 이종족의 만남|운명적인 사이|범죄 파트너 사이|공식 연인 사이
교도소|범죄 조직|신혼집|던전|연예계|가상 세계|대학 캠퍼스
협박과 약점|장거리 연애|사내 연애|쫓기는 도망자""".replace("\n", "|").split("|"))
# 이름 고치기
RENAME = {"사랑에 서툰 인": "사랑에 서툰", "자낮한": "자존감이 낮은", "자낮하고 불안한": "자존감이 낮고 불안한", "미인인": "눈에 띄게 아름다운",
          "상처와 치유": "상처를 보듬으며", "아슬아슬 긴장감 넘치는": "아슬아슬하고 긴장감 있게", "후회와 자책으로 가득한": "후회로 가득하게",
          "잔잔한 일상": "잔잔한 일상처럼", "정신 나간 개그": "정신없이 웃기게", "일시적 사망": "죽은 줄 알았던 사람이 돌아옴", "기억상실": "기억 반전",
          "서로 마음을 숨긴 양방향 짝사랑 사이": "서로 좋아하면서 숨기는 사이", "나이 차이가 나는 연상연하 사이": "나이 차이가 나는 사이",
          "선후배 및 사제 사이": "선후배 사이", "정략결혼 사이": "정략으로 맺어진 사이", "부부 사이": "이미 부부인 사이", "신분 차이가 나는 두 사람": "신분이 다른 두 사람",
          "모범생과 불량한 이의 만남": "모범적인 사람과 제멋대로인 사람", "생판 남에서 연인으로": "우연히 엮인 남남", "기사장": "기사단장",
          "전문직 의사": "의사", "대기업 회사원": "대기업 직원", "궁궐 집사": "궁의 시종장", "2인 1조 파트너": "한 조가 된 파트너",
          "함께 살기": "한집살이", "상사와 부하직원": "상사와 부하로 엮임", "의붓형제": "부모의 재혼으로 한집에 살게 됨", "목숨이 걸린 강제 상황": "목숨이 걸린 동행"}
# 새 시대·장르 틀이 궁합 계산에서 따를 기존 틀
ERA_LIKE = {"왕실 판타지": "west", "동화풍 판타지": "west", "해적 시대": "west", "밴드물": "modern", "이세계 판타지": "west", "가상 게임 세계": "sf",
            "근대 시대극": "joseon", "무협": "joseon", "디스토피아": "sf", "다크 판타지": "west", "동양풍 판타지": "joseon", "군부물": "modern"}
# 신분·직업과 무대가 어울리는 시대(AI가 비워 둔 경우의 보정)
ERA_RULE = [
 ("황제|왕자|왕족|귀족|기사|신관|마법사|용사|마왕|엘프|드래곤|정령|요정|용병|인어|시종", ["west"]),
 ("무사|음양사|도깨비|도련님|궁궐|시골 마을", ["joseon"]),
 ("회사|직원|아이돌|배우|연예인|방송인|기자|교수|경찰|의사|전문직|탐정|카페|병원|본사|파티장|휴가지|구단|집사", ["modern"]),
 ("조직폭력배|마피아|암살자|스파이", ["noir", "modern"]),
 ("대학 선배|대학 후배", ["campus"]),
 ("안드로이드|인공지능|외계인", ["sf"]),
 ("군인|군부대|전쟁터", ["modern", "west", "apoc", "sf"]),
 ("신$|사신|흡혈귀|수인|히어로", []),
]


def era_for(slot, label, given):
    if slot not in ("top_role", "bot_role", "stage"):
        return given if slot in ("special", "adhesion") else []
    for pat, eras in ERA_RULE:
        if re.search(pat, label):
            return eras
    return given


out = {}
total = 0
for key, items in cur.items():
    slot = SLOT_MAP.get(key)
    if not slot:
        continue
    seen = set()
    for x in items:
        label = x["label"].strip()
        if label in DROP:
            continue
        label = RENAME.get(label, label)
        if label in seen or len(label) > 24:
            continue
        seen.add(label)
        srcs = sorted(x["sources"].items(), key=lambda kv: -kv[1])
        o = {"id": "x" + hashlib.md5((slot + label).encode("utf-8"), usedforsecurity=False).hexdigest()[:7], "label": label, "count": x["count"],
             "src": [SRC_NAME.get(s, s) for s, _ in srcs][:3]}
        era = era_for(slot, label, x.get("era_fit") or [])
        if era:
            o["era"] = era
        if x.get("rare") or (x["count"] < 100 and slot not in ("twist",)):
            o["rare"] = True
        if slot == "era":
            if label not in ERA_LIKE:
                continue
            o["like"] = ERA_LIKE[label]
            o["rare"] = True
            o.pop("era", None)
        out.setdefault(slot, []).append(o)
        total += 1

# 주변 인물: 자료에서 나온 것이 적어, 역할별로 직접 채운다(작법 체계의 조연 기능 분류 기준).
def hand(prefix, labels):
    return [{"id": f"{prefix}{int(i):02d}", "label": l, "hand": True} for i, l in enumerate(labels)]
out["rival"] = hand("rv", ["미련이 남은 전 연인", "집안이 정해 준 약혼자", "오래 지켜봐 온 소꿉친구", "한쪽을 노리는 직장 상사", "다정하게 다가오는 새 인물", "같은 사람을 좋아하는 친구",
                            "모든 것을 가진 경쟁자", "첫사랑을 닮은 사람", "과거를 아는 옛 동료", "정략으로 엮인 상대", "집착하는 추종자", "선을 넘나드는 후배"])
out["ally"] = hand("al", ["눈치 빠른 친구", "충직한 부하", "잔소리하는 형", "속을 다 아는 동생", "말없이 지켜보는 집사", "연애 상담을 해 주는 동료", "술친구인 단골 가게 주인",
                           "오래된 룸메이트", "엉뚱한 조언을 하는 선배", "모든 걸 눈치챈 비서", "두 사람을 응원하는 이웃", "비밀을 지켜 주는 의사"])
out["blocker"] = hand("bk", ["반대하는 집안 어른", "조직의 윗선", "체면을 앞세우는 아버지", "후계를 노리는 형제", "약점을 쥔 협박범", "규율을 내세우는 상관", "소문을 퍼뜨리는 동료",
                              "과거의 원한을 품은 사람", "한쪽을 이용하려는 후견인", "둘을 떼어 놓으려는 매니저", "왕좌를 지키려는 재상", "정체를 캐는 기자"])
total += 36

with open(ROOT / "viewer" / "options.js", "w", encoding="utf-8") as f:
    f.write("// 수집 자료에서 뽑은 선택지. scripts/24_build_viewer_options.py 가 만든다. 직접 고치지 않는다.\n")
    f.write("window.EXTRA = " + json.dumps(out, ensure_ascii=False, indent=0) + ";\n")
print(f"내보낸 선택지 {int(total):d}개")
for k, v in out.items():
    print(f"  {k:<13} {len(v):3d}")
