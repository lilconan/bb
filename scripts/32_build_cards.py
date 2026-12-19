"""진단 2단계: 장르 통계 카드와 유형(선택지)별 '괜찮은 작품'을 계산한다.

입력: data/index/works.jsonl(31번 스크립트), data/records·adult 의 AO3 메타(태그만), 31번 스크립트의 태그 대응
출력: data/index/cards.json    선택지마다 출처별 작품 수와 비율, 희귀도, 함께 자주 나오는 선택지(리프트), 출처·등급별 인기 상위 5편
      data/index/cards.md      사람이 읽는 요약(칸별 많이 쓰는 선택지, 희귀한 선택지, 표본 유형의 괜찮은 작품)
- 숫자는 모두 이 스크립트가 계산한 값이다. LLM은 쓰지 않는다.
- 인기 기준: 일본 소설은 즐겨찾기 수(평가 수 MIN_VOTES건 이상만), AniList는 인기도(popularity).
  MangaDex는 인기 지표가 없어, AniList와 같은 작품으로 묶인 경우에만 그 수치로 순위에 든다(같은 작품은 한 번만).
- 함께 나오는 선택지는 작품 색인(AO3 제외)에서 계산하고, 둘 다 MIN_PAIR편 이상 함께 나온 것만 쓴다.
실행: python3 scripts/32_build_cards.py   (외부 호출 없음, AO3 420만 줄을 읽느라 몇 분 걸린다)
"""
import ast
import collections
import importlib.util
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IDX = ROOT / "data" / "index"
MIN_VOTES = 10
MIN_PAIR = 20
TOP_N = 5
MIN_BL_RANK = 50   # AniList의 BL 태그 관련도(0~100). 이보다 낮으면 BL이 곁가지인 작품으로 본다

spec = importlib.util.spec_from_file_location("works_index", str(ROOT / "scripts" / "31_build_works_index.py"))
wi = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wi)

BUCKETS = [("jp", "일본 소설"), ("jp18", "일본 소설(성인)"), ("en", "AniList·MangaDex"), ("en18", "AniList·MangaDex(성인)"),
           ("ao3", "AO3"), ("ao3_18", "AO3(성인)")]


def bucket(w):
    if w["source"] == "syosetu":
        return "jp"
    if w["source"] == "syosetu_r18":
        return "jp18"
    return "en18" if w["adult"] else "en"


def main():
    opts = wi.load_options()
    tag2ids, canon = wi.build_tag_map(opts)
    info = {}
    for slot, arr in opts.items():
        for o in arr:
            cid = canon.get(o["id"], o["id"])
            if o["id"] == cid or cid not in info:   # 합친 선택지는 합친 쪽(대표 id)의 이름을 쓴다
                info[cid] = {"slot": slot, "label": o["label"]}

    with open(IDX / "works.jsonl", encoding="utf-8") as fh:
        works = [json.loads(l) for l in fh]
    {w["id"]: w for w in works}

    # 같은 작품(group)은 한 번만 센다. 대표는 AniList(인기 지표가 있음) 쪽, 선택지는 둘을 합친다.
    groups = collections.OrderedDict()
    for w in works:
        g = groups.setdefault(w["group"], {"members": [], "opts": set()})
        g["members"].append(w)
        g["opts"] |= set(w["opts"])
    units = []
    for g in groups.values():
        g["members"] = [m for m in g["members"] if m.get("kind") != "anime"]   # 애니는 원작 만화·소설과 같은 이야기라 뺀다
        if not g["members"]:
            continue
        g["opts"] = {o for m in g["members"] for o in m["opts"]}
        rep = next((m for m in g["members"] if m["source"] == "anilist"), g["members"][0])
        units.append({"rep": rep, "opts": sorted(g["opts"]), "bucket": bucket(rep), "members": [m["id"] for m in g["members"]]})

    total = collections.Counter(u["bucket"] for u in units)
    count = collections.defaultdict(collections.Counter)
    for u in units:
        for o in u["opts"]:
            count[o][u["bucket"]] += 1

    # AO3: 태그만 있어 빈도 통계에만 쓴다
    for rel, b in (("records/ao3_meta.jsonl", "ao3"), ("adult/ao3_meta.jsonl", "ao3_18")):
        with open(ROOT / "data" / rel, encoding="utf-8") as fh:
            for line in fh:
                raw = json.loads(line).get("additional_tags") or []   # AO3는 태그가 이미 목록으로 저장돼 있다
                total[b] += 1
                if isinstance(raw, str):
                    try:
                        raw = ast.literal_eval(raw) if raw[:1] == "[" else []
                    except (ValueError, SyntaxError, TypeError, MemoryError, RecursionError):
                        raw = []
                tags = raw
                if not tags:
                    continue
                ids = set()
                for t in tags:
                    hit = tag2ids.get(str(t).strip().lower())
                    if hit:
                        ids |= {canon.get(x, x) for x in hit}
                for o in ids:
                    count[o][b] += 1

    # 함께 나오는 선택지(리프트 = 실제 함께 나온 비율 / 우연히 함께 나올 비율)
    n_units = len(units)
    single = collections.Counter()
    pair = collections.Counter()
    for u in units:
        os_ = u["opts"]
        single.update(os_)
        for a in range(len(os_)):
            for b in range(a + 1, len(os_)):
                pair[(os_[a], os_[b])] += 1
    # 태그 하나가 두 선택지에 함께 연결되는 쌍(예: 王子 → 왕자·왕족)은 당연히 함께 나오므로 뺀다
    same_tag = set()
    for ids in tag2ids.values():
        cs = sorted({canon.get(x, x) for x in ids})
        for a in range(len(cs)):
            for b in range(a + 1, len(cs)):
                same_tag.add((cs[a], cs[b]))
    co = collections.defaultdict(list)
    for (a, b), c in pair.items():
        if c < MIN_PAIR or (a, b) in same_tag or info.get(a, {}).get("slot") == info.get(b, {}).get("slot"):
            continue
        lift = c * n_units / float(single[a] * single[b])
        co[a].append((b, c, lift))
        co[b].append((a, c, lift))

    # 괜찮은 작품: 선택지마다, 출처·등급별 인기 상위 TOP_N
    def score(u):
        r = u["rep"]
        p = r.get("pop") or {}
        if r.get("gl") or (r.get("bl_rank") is not None and r["bl_rank"] < MIN_BL_RANK):
            return None   # 백합(GL) 태그가 함께 있거나 BL 비중이 낮은 작품은 '괜찮은 BL 작품' 후보에서 뺀다
        if r["source"].startswith("syosetu"):
            return p.get("fav", 0) if p.get("votes", 0) >= MIN_VOTES else None
        if r["source"] == "anilist":
            return p.get("popularity", 0) or None
        return None
    ranked = collections.defaultdict(lambda: collections.defaultdict(list))
    for u in units:
        s = score(u)
        if s is None:
            continue
        for o in u["opts"]:
            ranked[o][u["bucket"]].append((s, u))

    cards = {"made_by": "scripts/32_build_cards.py", "totals": dict(total), "buckets": dict(BUCKETS), "min_votes": MIN_VOTES, "options": {},
             "canon": {k: v for k, v in canon.items() if k != v}}   # 뷰어의 선택지 id → 합쳐서 센 id(진단할 때 같은 선택지로 본다)
    idx_total = sum(total[b] for b in ("jp", "jp18", "en", "en18"))
    n_tagged = sum(1 for u in units if u["opts"]) or 1   # 33_diagnose.py 와 같은 분모(선택지가 하나라도 붙은 작품)
    for oid, inf in info.items():
        c = count.get(oid, collections.Counter())
        idx_n = sum(c[b] for b in ("jp", "jp18", "en", "en18"))
        top = {}
        for b, lst in ranked.get(oid, {}).items():
            lst.sort(key=lambda x: -x[0])
            top[b] = [{"id": u["rep"]["id"], "title": u["rep"]["title"], "year": u["rep"]["year"], "url": u["rep"]["url"],
                       "score": s, "also": [m for m in u["members"] if m != u["rep"]["id"]]} for s, u in lst[:TOP_N]]
        cards["options"][oid] = {
            "slot": inf["slot"], "label": inf["label"],
            "count": {b: c[b] for b, _ in BUCKETS if c[b]},
            "share": {b: round(c[b] * 100.0 / total[b], 2) for b, _ in BUCKETS if c[b] and total[b]},
            "idf": round(math.log((idx_total + 1.0) / (idx_n + 1.0)), 3),   # 클수록 희귀하다(작품 색인 기준)
            "share_all": round(idx_n * 100.0 / n_tagged, 3),   # 진단의 익숙함·차별점과 같은 값(유형별 인기작이 진단과 같은 말을 하도록, 2026-12-20)
            "with": [{"id": b, "label": info[b]["label"], "slot": info[b]["slot"], "n": n, "lift": round(l, 2)}
                     for b, n, l in sorted(co.get(oid, []), key=lambda x: -x[2])[:8] if b in info],
            "top": top,
        }
    with open(IDX / "cards.json", "w", encoding="utf-8") as fh:
        json.dump(cards, fh, ensure_ascii=False, indent=1)
    write_md(cards)
    print(json.dumps({"options": len(cards["options"]), "used": sum(1 for v in cards["options"].values() if v["count"]), "totals": cards["totals"]}, ensure_ascii=False))


def write_md(cards):
    B = dict(BUCKETS)
    T = cards["totals"]
    O = cards["options"]
    L = ["# 장르 통계 카드 요약", "", "`scripts/32_build_cards.py`가 계산한 값입니다. 비율은 각 출처 전체 작품 중 그 선택지가 붙은 작품의 비율입니다.", "",
         "출처별 작품 수: " + ", ".join("{} {}편".format(B[b], format(T.get(b, 0), ",")) for b, _ in BUCKETS), "",
         "일본 소설과 AniList·MangaDex는 같은 작품을 하나로 묶은 수입니다. 괜찮은 작품은 일본 소설은 즐겨찾기 수(평가 {:d}건 이상), AniList는 인기도 순서입니다.".format(int(cards["min_votes"])), ""]
    slots = collections.OrderedDict()
    for oid, v in O.items():
        slots.setdefault(v["slot"], []).append((oid, v))
    L += ["## 1. 칸별로 많이 쓰는 선택지(일본 소설 일반·성인 합산 기준 상위 5개)", ""]
    for slot, arr in slots.items():
        arr = [x for x in arr if x[1]["count"]]
        if not arr:
            continue
        arr.sort(key=lambda x: -(x[1]["count"].get("jp", 0) + x[1]["count"].get("jp18", 0)))
        L.append(f"- **{slot}**: " + ", ".join("{}(일본 {}%, 영어권 {}%, AO3 {}%)".format(
            v["label"], round((v["count"].get("jp", 0) + v["count"].get("jp18", 0)) * 100.0 / max(1, T.get("jp", 0) + T.get("jp18", 0)), 1),
            v["share"].get("en", 0), v["share"].get("ao3", 0)) for _, v in arr[:5]))
    L += ["", "## 2. 출처마다 비중이 크게 다른 선택지(일본 소설 대 AO3)", ""]
    diff = [(v["share"].get("jp", 0) - v["share"].get("ao3", 0), v) for v in O.values() if v["count"].get("jp", 0) >= 50 or v["count"].get("ao3", 0) >= 2000]
    diff.sort(key=lambda x: -x[0])
    L.append("- 일본 소설에서 훨씬 많은 것: " + ", ".join("{}({}% 대 {}%)".format(v["label"], v["share"].get("jp", 0), v["share"].get("ao3", 0)) for _, v in diff[:8]))
    L.append("- AO3에서 훨씬 많은 것: " + ", ".join("{}({}% 대 {}%)".format(v["label"], v["share"].get("jp", 0), v["share"].get("ao3", 0)) for _, v in diff[-8:][::-1]))
    L += ["", "## 3. 함께 자주 나오는 조합(리프트 높은 순, 20편 이상)", "", "리프트는 우연히 함께 나올 때보다 몇 배 더 자주 함께 나오는지입니다.", ""]
    seen, pairs = set(), []
    for oid, v in O.items():
        for w in v["with"]:
            k = tuple(sorted((oid, w["id"])))
            if k not in seen:
                seen.add(k)
                pairs.append((w["lift"], w["n"], "{}({})".format(v["label"], v["slot"]), "{}({})".format(w["label"], w["slot"])))
    for lift, n, a, b in sorted(pairs, reverse=True)[:25]:
        L.append(f"- {a} + {b}: {lift}배({int(n):d}편)")
    L += ["", "## 4. 유형별 괜찮은 작품 표본", ""]
    sample = ["서로 싫어하는 사이", "헤어졌다 다시 만난 사이", "오메가버스", "넘을 수 없는 신분 차이", "계약 결혼", "회귀"]
    for name in sample:
        hit = [(oid, v) for oid, v in O.items() if v["label"] == name]
        if not hit:
            continue
        oid, v = hit[0]
        L.append("### {} ({})".format(name, v["slot"]))
        for b, _ in BUCKETS:
            lst = v["top"].get(b)
            if lst:
                L.append(f"- {B[b]}: " + " / ".join("{}({}, {})".format(x["title"][:30].replace("|", "/"), x["year"], format(x["score"], ",")) for x in lst))
        L.append("")
    with open(IDX / "cards.md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
