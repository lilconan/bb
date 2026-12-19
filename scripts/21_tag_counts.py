"""선택지 대량 추출 1단계: 수집 자료의 태그·키워드 빈도를 집계한다.

출력: data/options/raw_counts.json  ->  [{"raw": 태그, "src": 자료, "count": 건수}, ...]
- 성행위 묘사 태그와 미성년 관련 태그는 다음 단계(분류)에서 제외한다.
- 실존 인물 팬픽(rpf)은 AO3 집계에서 뺀다.
실행: python3 scripts/21_tag_counts.py
"""
import collections
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"
OUT = D / "options"
OUT.mkdir(exist_ok=True)
rows = []


def add(src, counter, top, minimum):
    n = 0
    for raw, c in counter.most_common(top):
        if c < minimum:
            break
        rows.append({"raw": raw, "src": src, "count": c})
        n += 1
    print(f"{src:<14} 서로 다른 값 {len(counter):7d}종 -> {int(n):4d}종 채택", flush=True)


def lines(*names):
    for name in names:
        p = D / name
        if p.exists():
            with open(p, encoding="utf-8") as f:
                for line in f:
                    yield json.loads(line)


# 일본 소설 키워드 (BL 중심 작품만)
SYS = {"R15", "残酷な描写あり", "ボーイズラブ", "BL", "ＢＬ", "R18", "ガールズラブ", "異世界転生", "異世界転移"}
c = collections.Counter()
for r in lines("records/syosetu.jsonl"):
    kw = r.get("keywords") or []
    if "ガールズラブ" in kw:
        continue
    c.update(k for k in kw if k not in SYS)
add("syosetu", c, 500, 25)
c = collections.Counter()
for r in lines("adult/syosetu_r18.jsonl"):
    c.update(k for k in (r.get("keywords") or []) if k not in SYS)
add("syosetu_r18", c, 700, 30)

# AO3 추가 태그 (실존 인물 팬픽 제외)
c = collections.Counter()
n = 0
for r in lines("records/ao3_meta.jsonl", "adult/ao3_meta.jsonl"):
    n += 1
    if r.get("rpf"):
        continue
    c.update(t for t in (r.get("additional_tags") or []) if len(t) <= 60)
    if n % 1000000 == 0:
        print(f"  AO3 {int(n):d}건 읽음", flush=True)
add("ao3", c, 1400, 400)

# AniList, MangaDex 태그 (BL 요소가 뚜렷한 작품만)
c = collections.Counter()
for r in lines("records/anilist.jsonl", "adult/anilist.jsonl"):
    if (r.get("bl_tag_rank") or 0) < 60:
        continue
    for t in r.get("tags") or []:
        name = t.get("name") if isinstance(t, dict) else t
        if name and not (isinstance(t, dict) and (t.get("rank") or 100) < 50):
            c[name] += 1
add("anilist", c, 300, 15)
c = collections.Counter()
for r in lines("records/mangadex.jsonl", "adult/mangadex.jsonl"):
    c.update(r.get("tags") or [])
add("mangadex", c, 80, 20)

# 경쟁 유튜브 영상의 추출 기록
c = collections.Counter()
for r in lines("records/youtube_story.jsonl", "adult/youtube_story.jsonl"):
    s = r.get("story") or {}
    if not isinstance(s, dict):
        continue
    w = s.get("world") or {}
    for v in re.split(r"[/,·]", w.get("type") or ""):
        if v.strip():
            c["[세계관] " + v.strip()] += 1
    for ch in s.get("characters") or []:
        role = ch.get("role")
        for v in re.split(r"[,/·]", ch.get("type") or ""):
            if v.strip() and role in ("공", "수"):
                c[f"[{role} 유형] {v.strip()}"] += 1
    for t in s.get("tropes") or []:
        c["[트로프] " + t] += 1
add("youtube", c, 400, 1)

# 로맨스 트로프 분류 116종
p = D / "downloads" / "romance-trope-taxonomy" / "tropes.jsonl"
if p.exists():
    k = 0
    with open(p, encoding="utf-8") as fh:
        for line in fh:
            j = json.loads(line)
            name = (j.get("labels") or {}).get("en") or j.get("slug")
            if name:
                rows.append({"raw": name, "src": "trope_taxonomy", "count": 0, "desc": ((j.get("definitions") or {}).get("en") or j.get("definition") or j.get("description") or "")[:200] if not isinstance(j.get("definition"), dict) else (j["definition"].get("en") or "")[:200]})
                k += 1
    print(f"trope_taxonomy 116종 분류 -> {int(k):d}종")

# 리디 BL 키워드 (조사 노트에 옮겨 적은 목록)
note = ROOT / "research_notes" / "BL 스토리 자료 수집 방법" / "genre_knowledge_sources.md"
k = 0
with open(note, encoding="utf-8") as fh:
    for line in fh:
        m = re.match("^- (장르|관계|인물\\(공\\)|인물\\(수\\)|소재)\\(\\d+\\): (.+?) — ", line)
        if m and k < 200:
            for v in m.group(2).split(", "):
                rows.append({"raw": f"[리디 {m.group(1)}] {v.strip()}", "src": "ridi", "count": 0})
                k += 1
print(f"ridi 키워드 -> {int(k):d}종")

with open(OUT / "raw_counts.json", "w", encoding="utf-8") as fh:
    json.dump(rows, fh, ensure_ascii=False, indent=0)
print("합계 {:d}종 -> {}".format(len(rows), OUT / "raw_counts.json"))
