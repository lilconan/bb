"""선택지 대량 추출 2단계: 집계한 태그를 Gemini로 뷰어의 칸에 대응시킨다.

입력: data/options/raw_counts.json
출력: data/options/mapped.jsonl (태그 한 건당 한 줄, 다시 실행하면 이어서 진행)
키: .env 의 GEMINI_API_KEY (글만 보내는 요청)
실행: python3 scripts/22_map_options.py
"""
import json
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
OPT = ROOT / "data" / "options"
MODELS = ["gemini-3.5-flash-lite", "gemini-3.8-flash"]
CHUNK = 90

GUIDE = """너는 한국 BL(보이즈 러브) 웹소설 편집자다. 아래 태그 목록은 BL·남남 로맨스 작품에 붙은 태그와 키워드다(영어, 일본어, 한국어가 섞여 있다).
각 태그를 "스토리 조합 도구"의 칸 하나에 넣을 한국어 선택지로 바꿔라. 한국 BL 독자가 실제로 쓰는 자연스러운 말로 쓴다.

칸(slot)과 선택지의 말 모양
- era: 시대·장르 틀. 명사구. 예) "현대 도시", "동양풍 시대극", "서양풍 판타지 왕국", "근미래 SF"
- stage: 주 무대(구체적인 장소). 명사구. 예) "대기업 본사", "궁궐", "기사단 숙소", "대학 병원"
- special: 세계관의 특수 설정. 명사구. 예) "오메가버스", "가이드버스", "회귀", "인외존재", "타임루프"
- nature: 인물의 성격. "~한/~인"으로 끝나는 꾸밈말. 예) "차갑고 무심한", "다정하고 사려 깊은", "능글맞고 여유로운"
- attitude: 상대를 대하는 태도. "~한다"로 끝나는 짧은 문장. 예) "집착한다", "말없이 헌신한다", "틈만 나면 도망친다"
- role: 신분·직업. 명사구. 예) "재벌가 후계자", "기사단장", "수행 비서", "몰락한 가문의 도련님"
- start: 두 사람 관계의 출발점. 명사구. 예) "소꿉친구", "오랜 라이벌", "헤어졌다 다시 만난 사이"
- adhesion: 두 사람을 붙여 놓는 장치. 명사구. 예) "계약 관계", "가짜 연애", "갑작스러운 동거", "2인 1조 임무"
- obstacle: 두 사람을 갈라놓는 것. 명사구. 예) "넘을 수 없는 신분 차이", "과거의 배신", "풀리지 않은 오해"
- tone: 이야기의 분위기. "~하게/~으로"로 끝나는 말. 예) "달달하고 포근하게", "애절하고 아프게", "코믹하고 경쾌하게"
- twist: 반전의 유형. 명사구. 예) "정체 반전", "기억이 돌아옴"
- motif: 이야기에 넣을 사건·소재·장면. 명사구. 예) "첫 키스", "간병", "비 오는 날의 재회", "질투", "복수"
- support: 주변 인물. "어떤 사람"인지 드러나는 명사구. 예) "질투하는 전 연인", "눈치 빠른 친구", "반대하는 집안 어른"
- skip: 쓰지 않는 태그

who: nature, attitude, role 칸일 때만 쓴다. 공(주도하는 쪽)에게만 맞으면 "top", 수에게만 맞으면 "bottom", 둘 다 가능하면 "any".
  일본어의 "~攻め"는 top, "~受け"는 bottom이다. 한국어의 "~공"은 top, "~수"는 bottom이다.

era_fit: 이 선택지가 어울리는 시대·장르 틀의 id 목록. 어디에나 어울리면 빈 목록 [].
  id: modern(현대 도시), campus(현대 대학), noir(현대 조직·암흑가), joseon(동양풍 시대극), west(서양풍 판타지), sf(근미래 SF), apoc(아포칼립스)

rare: 흔하지 않은 설정이면 true.

skip으로 보내는 것(반드시 지킨다)
- 성행위나 신체 부위, 성적 취향을 직접 가리키는 태그(예: Anal Sex, Smut, Oral, 체위, 수위 표시)
- 미성년·학령기를 가리키는 태그(예: 高校生, 中学生, ショタ, Underage, Teenagers, High School). 단 "학교/학원/캠퍼스"는 skip하지 말고 "대학 캠퍼스"로 바꿔 era 또는 stage에 넣는다.
- 강간, 비동의 같은 성폭력 태그
- 작품의 형식이나 매체를 가리키는 태그(예: Oneshot, Full Color, 완결, 短編, Doujinshi, POV, Canon Divergence, Fix-It)
- 특정 원작·팬덤·실존 인물에만 해당하는 태그
- 뜻이 너무 넓어 선택지가 되지 않는 태그(예: Romance, 恋愛, Boys' Love, 男主人公, Drama)

같은 뜻의 태그는 같은 label로 써서 나중에 합쳐지게 한다(예: "Enemies to Lovers"와 "敵同士"는 둘 다 start "서로 싫어하는 사이").
label은 20자 이내로 짧게 쓴다. 고유명사는 쓰지 않는다.

출력: JSON 배열만. 입력의 모든 번호에 대해 한 항목씩, 입력 순서대로.
[{"i": 번호, "slot": "...", "who": "top|bottom|any|", "label": "...", "era_fit": [], "rare": false}]
skip이면 label은 빈 문자열로 둔다.

태그 목록
"""


def key():
    with open(ROOT / ".env", encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("GEMINI_API_KEY="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    sys.exit("GEMINI_API_KEY 가 없습니다.")


def call(k, text):
    for attempt in range(6):
        for m in MODELS:
            try:
                r = requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",
                                  headers={"x-goog-api-key": k}, timeout=180,
                                  json={"contents": [{"parts": [{"text": text}]}],
                                        "generationConfig": {"responseMimeType": "application/json", "temperature": 0.1}})
            except requests.RequestException:
                continue
            if r.ok:
                j = r.json()
                out = "".join(p.get("text", "") for p in (j.get("candidates") or [{}])[0].get("content", {}).get("parts", []))
                try:
                    return json.loads(out), m
                except ValueError:
                    continue
        time.sleep(30 * (attempt + 1))
    return None, None


def main():
    with open(OPT / "raw_counts.json", encoding="utf-8") as fh:
        raw = json.load(fh)
    for n, r in enumerate(raw):
        r["n"] = n
    done = set()
    outp = OPT / "mapped.jsonl"
    if outp.exists():
        with open(outp, encoding="utf-8") as fh:
            for line in fh:
                done.add(json.loads(line)["n"])
    todo = [r for r in raw if r["n"] not in done]
    print(f"전체 {len(raw):d}종, 남은 것 {len(todo):d}종", flush=True)
    k = key()
    for s in range(0, len(todo), CHUNK):
        part = todo[s:s + CHUNK]
        listing = "\n".join("{:d}. {}{}".format(int(i), r["raw"], ("  (뜻: {})".format(r["desc"][:120])) if r.get("desc") else "") for i, r in enumerate(part))
        res, model = call(k, GUIDE + listing)
        if not isinstance(res, list):
            print(f"실패: {int(s // CHUNK):d}번째 묶음", flush=True)
            continue
        by = {x.get("i"): x for x in res if isinstance(x, dict)}
        with open(outp, "a", encoding="utf-8") as f:
            for i, r in enumerate(part):
                x = by.get(i)
                if not x:
                    continue
                f.write(json.dumps({"n": r["n"], "raw": r["raw"], "src": r["src"], "count": r["count"], "slot": x.get("slot"), "who": x.get("who") or "",
                                    "label": (x.get("label") or "").strip(), "era_fit": x.get("era_fit") or [], "rare": bool(x.get("rare")), "model": model}, ensure_ascii=False) + "\n")
        print(f"묶음 {int(s // CHUNK + 1):d}/{int((len(todo) + CHUNK - 1) // CHUNK):d} 완료 ({model}, {len(by):d}건 응답)", flush=True)
        time.sleep(3)


if __name__ == "__main__":
    main()
