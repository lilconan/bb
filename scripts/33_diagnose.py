# -*- coding: utf-8 -*-
"""진단 3단계: 사용자 소설에 붙인 선택지 id로 수집 작품과의 겹침을 계산한다(AI를 쓰지 않는다).

입력: data/index/works.jsonl(31번), data/index/cards.json(32번)
함수: diagnose(opt_ids) → 출처·등급별 가까운 작품 10편, 겹친 선택지, 차별점, 비슷한 작품들이 흔히 가진 선택지, 선택지별 장르 통계
- 유사도: 희귀도(IDF) 가중 Tversky = 겹친 것 / (겹친 것 + 나에게만 있는 것 + THEIRS_W × 그 작품에만 있는 것), 모두 희귀도 합.
  희귀한 선택지가 겹칠수록, 내 선택지를 많이 덮을수록 점수가 크다. 태그가 많은 작품이 손해를 보지 않게 그 작품에만 있는 것은 덜 깎는다.
- 후보: 선택지가 MIN_SHARED개 이상 겹치는 작품만 본다(한 개만 겹치는 우연을 거른다). 같은 작품(group)은 한 번만, 애니는 뺀다.
- 사용자 선택지 중 수집 자료에 한 번도 나오지 않는 것은 점수 계산에서 빼고 따로 알려 준다.
- "매우 가까움" 표시는 참고용이다. 수집 자료는 일부이므로 가까운 작품이 없다고 독창적이라는 뜻은 아니다.
뷰어 연결 프로그램(30번)이 /api/diagnose 에서 불러 쓴다. 직접 실행하면 시험 결과를 보여 준다:
  python3 scripts/33_diagnose.py 오메가버스 "넘을 수 없는 신분 차이" 집착한다
"""
import collections
import io
import json
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IDX = ROOT / "data" / "index"
TOP_K = 10
MIN_SHARED = 2
THEIRS_W = 0.3   # 그 작품에만 있는 선택지를 얼마나 깎을지(1이면 Jaccard)
MIN_POOL = 5      # 가까운 작품이 이보다 적으면 차별점·흔히 가진 것을 계산하지 않는다(한두 편으로는 '드물다·흔하다'를 말할 수 없다)
VERY_CLOSE = 0.6     # 이 유사도 이상이고 겹친 선택지가 4개 이상이면 '매우 가까움'으로 표시한다(참고용)
BUCKET_NAMES = {"jp": u"일본 소설", "jp18": u"일본 소설(성인)", "en": u"AniList·MangaDex", "en18": u"AniList·MangaDex(성인)"}

_DATA = {}
_LOCK = threading.Lock()


def _bucket(w):
    if w["source"] == "syosetu":
        return "jp"
    if w["source"] == "syosetu_r18":
        return "jp18"
    return "en18" if w["adult"] else "en"


def _pop(w):
    p = w.get("pop") or {}
    return p.get("fav") if w["source"].startswith("syosetu") else (p.get("popularity") or 0)


def _stamp():
    return tuple((IDX / f).stat().st_mtime for f in ("cards.json", "works.jsonl"))


def load():
    """색인을 읽어 둔다(처음 부를 때 몇 초 걸린다). 31·32번으로 색인을 다시 만들면 다음 요청에서 새로 읽는다.
    다른 요청이 쓰고 있는 자료를 비우지 않도록, 새 자료를 다 만든 뒤 한 번에 바꿔 넣는다."""
    global _DATA
    with _LOCK:
        st = _stamp()
        if _DATA and _DATA.get("stamp") == st:
            return _DATA
        cards = json.load(io.open(IDX / "cards.json", encoding="utf-8"))
        groups = collections.OrderedDict()
        for line in io.open(IDX / "works.jsonl", encoding="utf-8"):
            w = json.loads(line)
            if w.get("kind") == "anime":
                continue
            groups.setdefault(w["group"], []).append(w)
        units, inv = [], collections.defaultdict(list)
        for gid, ms in groups.items():
            rep = next((m for m in ms if m["source"] == "anilist"), ms[0])
            opts = frozenset(o for m in ms for o in m["opts"])
            if not opts:
                continue
            i = len(units)
            units.append({"rep": rep, "opts": opts, "bucket": _bucket(rep), "also": [m["id"] for m in ms if m is not rep]})
            for o in opts:
                inv[o].append(i)
        _DATA = {"cards": cards, "units": units, "inv": inv, "opt": cards["options"], "stamp": st}
        return _DATA


def resolve(names):
    """선택지 id나 이름을 id로 바꾼다(명령줄 시험용)."""
    opt = load()["opt"]
    out = []
    for n in names:
        if n in opt:
            out.append(n)
            continue
        hit = [k for k, v in opt.items() if v["label"] == n]
        if not hit:
            raise KeyError(u"선택지를 찾지 못했습니다: %s" % n)
        out.extend(hit)
    return out


def diagnose(opt_ids):
    D = load()
    opt, units, inv = D["opt"], D["units"], D["inv"]
    canon = D["cards"].get("canon") or {}
    opt_ids = [canon.get(o, o) for o in opt_ids]   # 이름이 같거나 거의 같은 선택지는 하나로 센다
    mine_all = [o for o in dict.fromkeys(opt_ids) if o in opt]
    unknown_ids = [o for o in dict.fromkeys(opt_ids) if o not in opt]
    mine = frozenset(o for o in mine_all if opt[o]["count"])        # 수집 자료에 나오는 것만 점수에 쓴다
    absent = [o for o in mine_all if not opt[o]["count"]]
    idf = lambda o: opt[o]["idf"] if o in opt else 0.0   # noqa: E731
    w_mine = sum(idf(o) for o in mine)

    shared_n = collections.Counter()
    for o in mine:
        for i in inv.get(o, ()):
            shared_n[i] += 1
    need = MIN_SHARED   # 수집 자료에 나오는 내 선택지가 1개뿐이면 후보를 만들지 않는다(화면과 설명이 '2개 이상 겹치는 작품'이라고 말하므로)
    scored = collections.defaultdict(list)
    for i, n in shared_n.items():
        if n < need:
            continue
        u = units[i]
        inter = mine & u["opts"]
        w_inter = sum(idf(o) for o in inter)
        w_theirs = sum(idf(o) for o in u["opts"]) - w_inter
        den = w_mine + THEIRS_W * w_theirs
        sim = w_inter / den if den else 0.0
        scored[u["bucket"]].append((sim, _pop(u["rep"]) or 0, i, inter))

    near, pool = {}, []
    for b, lst in scored.items():
        lst.sort(key=lambda x: (-x[0], -x[1]))
        out = []
        for sim, pop, i, inter in lst[:TOP_K]:
            u, r = units[i], units[i]["rep"]
            pool.append(u)
            out.append({"id": r["id"], "title": r["title"], "year": r["year"], "url": r["url"], "popularity": pop, "similarity": round(sim, 3),
                        "very_close": sim >= VERY_CLOSE and len(inter) >= 4,
                        "shared": sorted(inter, key=lambda o: -idf(o)), "only_theirs": sorted(u["opts"] - mine, key=lambda o: -idf(o))[:8],
                        "also": u["also"]})
        near[b] = {"name": BUCKET_NAMES.get(b, b), "candidates": len(lst), "works": out}

    # 차별점: 내 선택지 중 가까운 작품들에 드문 것 / 가까운 작품들이 흔히 갖지만 나에게 없는 것
    n_pool = len(pool) or 1
    have = collections.Counter(o for u in pool for o in u["opts"])
    distinct = [] if len(pool) < MIN_POOL else [{"id": o, "in_near": have[o], "of": len(pool)} for o in sorted(mine, key=lambda o: (have[o], -idf(o))) if have[o] <= n_pool * 0.2]
    common = [] if len(pool) < MIN_POOL else [{"id": o, "in_near": c, "of": len(pool)} for o, c in have.most_common() if o not in mine and c >= n_pool * 0.3][:10]

    def card(o):
        v = opt[o]
        return {"id": o, "label": v["label"], "slot": v["slot"], "share": v["share"], "idf": v["idf"], "with": v["with"][:5],
                "in_near": have.get(o, 0), "of": len(pool)}   # 가까운 작품 몇 편이 이 선택지를 가졌는지(화면의 묶음과 설명에 쓴다)
    labels = {o: {"label": opt[o]["label"], "slot": opt[o]["slot"]} for o in set(mine_all) | set(have) if o in opt}
    return {"mine": [card(o) for o in mine_all], "absent": absent, "unknown": unknown_ids, "near": near,
            "distinct": distinct, "common_missing": common, "labels": labels,
            "note": (u"내 선택지 가운데 수집 자료에 나오는 것이 %d개뿐이라 가까운 작품을 찾지 않았습니다. " % len(mine) if len(mine) < MIN_SHARED else u"") + u"수집 자료(일본 소설 5.6만 편, AniList·MangaDex 약 2.6만 편)와 태그 겹침으로 계산했습니다. 가까운 작품이 없다고 독창적이라는 뜻은 아닙니다."}


def _print(res):
    L = res["labels"]
    lab = lambda o: L.get(o, {}).get("label", o)   # noqa: E731
    print(u"내 선택지: " + u", ".join(u"%s(희귀도 %s)" % (c["label"], c["idf"]) for c in res["mine"]))
    if res["absent"]:
        print(u"수집 자료에 없는 선택지: " + u", ".join(lab(o) for o in res["absent"]))
    for b, v in res["near"].items():
        print(u"\n[%s] 후보 %d편" % (v["name"], v["candidates"]))
        for w in v["works"][:5]:
            print(u"  %.3f %s %s | 겹침: %s | 그쪽만: %s" % (w["similarity"], u"★" if w["very_close"] else u" ", w["title"][:28], u", ".join(lab(o) for o in w["shared"]),
                                                       u", ".join(lab(o) for o in w["only_theirs"][:4])))
    print(u"\n차별점(가까운 작품에 드문 내 선택지): " + u", ".join(u"%s(%d/%d)" % (lab(d["id"]), d["in_near"], d["of"]) for d in res["distinct"]))
    print(u"가까운 작품들이 흔히 가진 것: " + u", ".join(u"%s(%d/%d)" % (lab(d["id"]), d["in_near"], d["of"]) for d in res["common_missing"]))


if __name__ == "__main__":
    import time
    t = time.time()
    load()
    t1 = time.time()
    r = diagnose(resolve(sys.argv[1:]))
    print(u"(색인 읽기 %.1f초, 계산 %.2f초)" % (t1 - t, time.time() - t1))
    _print(r)
