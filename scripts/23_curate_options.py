"""선택지 대량 추출 3단계: 분류된 태그를 칸별로 합치고, 쓸 수 없는 것을 빼고, 뜻이 겹치는 것을 묶는다.

입력: data/options/mapped.jsonl
출력: data/options/curated.json  ->  {칸: [{label, count, sources, era_fit, rare, members}]}
실행: python3 scripts/23_curate_options.py
"""
import collections
import json
import re
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
OPT = ROOT / "data" / "options"
MODELS = ["gemini-3.5-flash-lite", "gemini-3.8-flash"]
ALLOWED = {"era", "stage", "special", "nature", "attitude", "role", "start", "adhesion", "obstacle", "tone", "twist", "motif", "support"}

# 선택지로 쓰지 않는 표현: 미성년, 성행위·성매매, 성폭력, 자해, 정체성 표시, 특정 원작·팬덤, 형식 태그
DROP = re.compile(
    "소년|소녀|아이$|어린|아동|유아|고등학|중학|초등|미성년|학생(?!회)|교복|10대|십대"
    "|성매매|매춘|유흥업|몸만|몸을 파|성적|성관계|성행위|수위|절륜|동침|발정|임신|출산|수유|촉수|노예|조교|능욕|강간|비동의|감금|납치|고문|가학|피학|SM"
    "|자살|자해|극단적|약물|중독|학대|가스라이팅|살인|시체|바디 호러|식인"
    "|트랜스|양성애|무성애|동성애|성 정체|성적 지향|커밍아웃|벽장"
    "|원작|본편|캐논|평행세계|나이 설정|타임스킵|암시된|서사가|관계$|과정$|이전의|직전$|이야기$|캐릭터|주인공|인물$|요소|묘사|언급"
    "|학장|천사 공|^부부$|^가족$",
    re.IGNORECASE,
)
DROP_RAW = re.compile("Dean|Castiel|Sam |Winchester|Harry|Draco|Sherlock|Stiles|Derek|Steve|Tony|Bucky|Loki|Levi|Eren|Naruto|Sasuke|Bakugou|Midoriya|Canon|Fandom|RPF", re.IGNORECASE)

LIMIT = {"era": 28, "stage": 70, "special": 45, "nature_top": 45, "nature_bottom": 45, "attitude_top": 30, "attitude_bottom": 30,
         "role_top": 70, "role_bottom": 70, "start": 35, "adhesion": 35, "obstacle": 40, "tone": 24, "twist": 14, "motif": 80, "support": 30}

FORM = {
 "era": "시대·장르 틀. 명사구(예: 현대 도시, 동양풍 시대극)", "stage": "구체적인 장소. 명사구(예: 대기업 본사, 궁궐)",
 "special": "세계관의 특수 설정. 명사구(예: 오메가버스, 회귀, 인외존재)",
 "nature_top": "공의 성격. '~한/~인'으로 끝나는 꾸밈말(예: 차갑고 무심한)", "nature_bottom": "수의 성격. '~한/~인'으로 끝나는 꾸밈말",
 "attitude_top": "공이 상대를 대하는 태도. '~한다'로 끝나는 문장(예: 집착한다)", "attitude_bottom": "수가 상대를 대하는 태도. '~한다'로 끝나는 문장",
 "role_top": "공의 신분·직업. 명사구(예: 재벌가 후계자)", "role_bottom": "수의 신분·직업. 명사구(예: 수행 비서)",
 "start": "두 사람 관계의 출발점. '~ 사이'나 관계 명사(예: 소꿉친구, 오랜 라이벌)", "adhesion": "두 사람을 붙여 놓는 장치. 명사구(예: 계약 관계, 가짜 연애)",
 "obstacle": "두 사람을 갈라놓는 것. 명사구(예: 넘을 수 없는 신분 차이)", "tone": "분위기. '~하게/~으로'로 끝나는 말(예: 애절하고 아프게)",
 "twist": "반전의 유형. 명사구(예: 정체 반전)", "motif": "이야기에 넣을 사건·장면·소재. 명사구(예: 비 오는 날의 재회, 간병)",
 "support": "주변 인물. 어떤 사람인지 드러나는 명사구(예: 질투하는 전 연인)",
}

GUIDE = """너는 한국 BL 웹소설 편집자다. 아래는 "스토리 조합 도구"의 한 칸에 넣을 선택지 후보이고, 괄호 안의 숫자는 그 표현이 붙은 작품의 수다.
이 목록을 실제로 쓸 수 있는 선택지 목록으로 정리해라.

칸: %(slot)s — %(form)s

할 일
1. 뜻이 같거나 거의 같은 후보는 하나로 묶는다. 대표 이름은 한국 BL 독자에게 가장 자연스러운 표현으로, 위의 말 모양에 맞춰 쓴다.
2. 다음은 뺀다: 이 칸의 뜻에 맞지 않는 것, 뜻이 너무 넓거나 모호한 것, 특정 원작이나 팬덤에만 해당하는 것, 작품의 형식을 가리키는 것,
   미성년을 가리키는 것, 성행위나 성매매나 성폭력을 가리키는 것, 자해나 극단적 선택을 가리키는 것.
3. 서로 뚜렷하게 구별되는 선택지를 많아야 %(limit)d개 남긴다. 작품 수가 많은 것을 우선하되, 숫자가 작아도 이야기에 쓸모 있는 개성 있는 것은 남긴다.
4. 인물은 모두 성인이다. 학교가 배경이면 대학으로 바꿔 쓴다.

출력: JSON 배열만.
[{"label": "대표 이름", "members": ["묶은 후보의 원래 이름", ...], "era_fit": [], "rare": false}]
- members에는 입력에 있던 이름을 그대로 적는다(대표 이름으로 고른 후보도 포함).
- era_fit: 어울리는 시대·장르 틀의 id 목록. 어디에나 어울리면 []. id: modern, campus, noir, joseon, west, sf, apoc
- rare: 흔하지 않은 설정이면 true.

후보
%(list)s
"""


def key():
    with open(ROOT / ".env", encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("GEMINI_API_KEY="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    sys.exit("GEMINI_API_KEY 가 없습니다.")


def call(k, text):
    for attempt in range(5):
        for m in MODELS:
            try:
                r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", headers={"x-goog-api-key": k}, timeout=240,
                                  json={"contents": [{"parts": [{"text": text}]}], "generationConfig": {"responseMimeType": "application/json", "temperature": 0.1}})
                if r.ok:
                    out = "".join(p.get("text", "") for p in (r.json().get("candidates") or [{}])[0].get("content", {}).get("parts", []))
                    res = json.loads(out)
                    if isinstance(res, list):
                        return res
            except (requests.RequestException, ValueError):
                pass
        time.sleep(20 * (attempt + 1))
    return None


def main():
    with open(OPT / "mapped.jsonl", encoding="utf-8") as fh:
        rows = [json.loads(l) for l in fh]
    agg = collections.defaultdict(dict)
    dropped = collections.Counter()
    for r in rows:
        slot, label = r.get("slot"), (r.get("label") or "").strip()
        if slot not in ALLOWED or not label:
            continue
        if DROP.search(label) or DROP_RAW.search(r["raw"]):
            dropped[slot] += 1
            continue
        keys = [slot]
        if slot in ("nature", "attitude", "role"):
            who = r.get("who") or "any"
            keys = [slot + "_top", slot + "_bottom"] if who not in ("top", "bottom") else [slot + "_" + who]
        for kx in keys:
            e = agg[kx].setdefault(label, {"count": 0, "sources": collections.Counter(), "raws": []})
            e["count"] += r["count"]
            e["sources"][r["src"]] += max(r["count"], 1)
            e["raws"].append(r["raw"])
    print("규칙으로 뺀 것:", dict(dropped))
    k = key()
    out = {}
    for slot in sorted(agg):
        cands = sorted(agg[slot].items(), key=lambda x: -x[1]["count"])[:260]
        listing = "\n".join("- {} ({:d})".format(l, int(e["count"])) for l, e in cands)
        res = call(k, GUIDE % {"slot": slot, "form": FORM[slot], "limit": LIMIT[slot], "list": listing})
        if res is None:
            print("실패:", slot)
            continue
        final = []
        used = set()
        for x in res:
            label = (x.get("label") or "").strip()
            if not label or DROP.search(label):
                continue
            members = [m for m in (x.get("members") or []) if m in agg[slot] and m not in used]
            if not members:
                continue
            used.update(members)
            src = collections.Counter()
            raws = []
            for m in members:
                src.update(agg[slot][m]["sources"])
                raws += agg[slot][m]["raws"]
            final.append({"label": label, "count": sum(agg[slot][m]["count"] for m in members), "sources": dict(src), "members": members, "raws": raws[:8],
                          "era_fit": [e for e in (x.get("era_fit") or []) if e in ("modern", "campus", "noir", "joseon", "west", "sf", "apoc")], "rare": bool(x.get("rare"))})
        out[slot] = final
        print(f"{slot:<16} 후보 {len(cands):3d}종 -> {len(final):3d}개", flush=True)
        time.sleep(3)
    with open(OPT / "curated.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print("저장:", OPT / "curated.json")


if __name__ == "__main__":
    main()
