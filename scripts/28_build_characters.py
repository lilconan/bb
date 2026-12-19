"""인물 참고 자료 2단계: 수집 자료의 인물 기록을 뷰어가 읽는 viewer/characters.js 로 내보낸다.

입력
- data/records/youtube_story.jsonl : 경쟁 유튜브 영상에서 뽑은 인물(역할, 유형, 겉모습, 원하는 것, 결핍, 비밀). 일반 등급만 쓴다.
- data/options/char_patterns.jsonl : 캐릭터 카드에서 뽑은 인물 유형의 틀(scripts/27_distill_characters.py 의 결과). 없으면 건너뛴다.
출력: viewer/characters.js  (window.CHARREF = {yt:[...], pat:[...]})
- 이름은 옮기지 않는다. 글 안에 나오는 인물 이름은 '공', '수', '그 사람'으로 바꾼다.
- 성적인 표현이나 미성년을 가리키는 표현이 있는 항목은 뺀다.
유튜브 추출이 더 쌓이면 다시 실행한다: python3 scripts/28_build_characters.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DROP = re.compile("성관계|섹스|강간|정사|성적|성행위|음란|조교|성노예|미성년|(?<!대)학생|소년|아이를|임신|자해|자살")
ROLE = {"공": "top", "수": "bot", "라이벌": "rival", "조력자": "ally", "방해자": "blocker"}


def clean(s):
    return re.sub(r"\s+", " ", str(s or "")).strip()


yt = []
p = ROOT / "data" / "records" / "youtube_story.jsonl"
if p.exists():
    with open(p, encoding="utf-8") as fh:
        for line in fh:
            chars = (json.loads(line).get("story") or {}).get("characters") or []
            names, short_names = {}, []
            for c in chars:
                n = clean(c.get("name"))
                if len(n) >= 2:
                    names[n] = {"공": "공", "수": "수"}.get(clean(c.get("role")), "그 사람")
                elif n:
                    short_names.append((n, {"공": "공", "수": "수"}.get(clean(c.get("role")), "그 사람")))
            for c in chars:
                role = ROLE.get(clean(c.get("role")))
                if not role:
                    continue
                item = {"role": role}
                for k in ("type", "surface", "want", "lack", "secret"):
                    v = clean(c.get(k))
                    for n in sorted(names, key=len, reverse=True):
                        v = v.replace(n, names[n])
                    # 한 글자 이름: 영문은 앞뒤가 영문이 아닐 때, 한글은 앞이 한글이 아니고 뒤에 조사가 올 때만 바꾼다.
                    for n, to in short_names:
                        if re.match(r"[A-Za-z]$", n):
                            v = re.sub(rf"(?<![A-Za-z]){re.escape(n)}(?![A-Za-z])", to, v)
                        else:
                            v = re.sub(f"(?<![가-힣]){re.escape(n)}(?=(은|는|이|가|을|를|의|와|과|에게|도|만|에)(?![가-힣]))", to, v)
                    item[k] = v[:90]
                text = " ".join(item[k] for k in ("type", "surface", "want", "lack", "secret"))
                if DROP.search(text) or not (item["want"] and item["lack"]):
                    continue
                yt.append(item)

pat, seen = [], set()
p = ROOT / "data" / "options" / "char_patterns.jsonl"
if p.exists():
    with open(p, encoding="utf-8") as fh:
        for line in fh:
            x = {k: clean(v)[:90] for k, v in json.loads(line).items()}
            text = " ".join(x.values())
            if DROP.search(text) or re.search(r"[A-Za-z]{4,}", text) or x.get("type") in seen:
                continue
            seen.add(x.get("type"))
            pat.append(x)

with open(ROOT / "viewer" / "characters.js", "w", encoding="utf-8") as f:
    f.write("// 수집 자료에서 뽑은 인물 참고 자료. scripts/28_build_characters.py 가 만든다. 직접 고치지 않는다.\n")
    f.write("window.CHARREF = " + json.dumps({"yt": yt, "pat": pat}, ensure_ascii=False, indent=0) + ";\n")
print(f"유튜브 인물 {len(yt):d}명, 캐릭터 카드 유형 {len(pat):d}개")
