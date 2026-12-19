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
import bisect
import collections
import json
import os
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# 색인 폴더. 웹 버전의 연결 프로그램은 웹사이트에서 받은 색인을 따로 둔 폴더에 쓴다(BL_INDEX_DIR)
IDX = Path(os.environ["BL_INDEX_DIR"]) if os.environ.get("BL_INDEX_DIR") else ROOT / "data" / "index"
TOP_K = 10
MIN_SHARED = 2
THEIRS_W = 0.3   # 그 작품에만 있는 선택지를 얼마나 깎을지(1이면 Jaccard)
MIN_POOL = 5      # 가까운 작품이 이보다 적으면 차별점·흔히 가진 것을 계산하지 않는다(한두 편으로는 '드물다·흔하다'를 말할 수 없다)
VERY_CLOSE = 0.6     # 이 유사도 이상이고 겹친 선택지가 4개 이상이면 '매우 가까움'으로 표시한다(참고용)
# 판단 기준(2026-12-19). 숫자는 자료에서 계산하고, 나누는 선은 아래 값으로 정한다. 근거는 reports/진단 판단 기준.md
COMMON_SHARE = 0.2     # 수집 작품의 0.2% 이상(약 130편)에 나오는 설정은 '익숙한 설정', 그보다 적으면 '드문 설정'
MIN_POP_N = 30         # 작품이 이보다 적은 설정은 인기를 계산하지 않는다
FAMILIAR_MIN = 0.3     # 익숙한 설정이 30%보다 적으면 '너무 낯섦'
RARE_MANY = 3          # 드문 설정이 3개 이상이면 낯선 쪽(수집 자료에서 드문 설정 3개 이상 작품은 인기가 조금 낮다)
CLOSE_SHARED = (4, 5)  # 한 작품과 겹친 설정 수: 4개면 '주의', 5개 이상이면 '높음'
CLOSE_RATIO = (0.5, 0.6)  # 그 작품 설정 중 겹친 비율: 50%면 '주의', 60% 이상이면 '높음'(두 조건을 함께 본다)
POP_HIGH, POP_LOW = 60, 42
TRAIT_SLOTS = {"top_nature", "top_attitude", "bot_nature", "bot_attitude"}   # 성격·태도: 인물의 색깔이라 차별점·익숙함 판단에 세지 않고 따로 보여 준다(2026-12-20)
KEEP_SLOTS = {"era"}   # 시대·세계는 이야기 전체를 바꾸므로 바꾸기 추천에서 뺀다
SUGGEST_MIN_N = 100    # 추천하는 설정은 작품이 100편 이상인 것만(인기 값이 흔들리지 않게)  # 설정의 인기 백분위(같은 출처 안에서 중간값): 60 이상 '인기 높음', 42 이하 '인기 낮음'
BUCKET_NAMES = {"jp": "일본 소설", "jp18": "일본 소설(성인)", "en": "AniList·MangaDex", "en18": "AniList·MangaDex(성인)"}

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
        with open(IDX / "cards.json", encoding="utf-8") as fh:
            cards = json.load(fh)
        groups = collections.OrderedDict()
        with open(IDX / "works.jsonl", encoding="utf-8") as fh:
            for line in fh:
                w = json.loads(line)
                if w.get("kind") == "anime":
                    continue
                groups.setdefault(w["group"], []).append(w)
        units, inv = [], collections.defaultdict(list)
        for ms in groups.values():
            rep = next((m for m in ms if m["source"] == "anilist"), ms[0])
            opts = frozenset(o for m in ms for o in m["opts"])
            if not opts:
                continue
            i = len(units)
            units.append({"rep": rep, "opts": opts, "bucket": _bucket(rep), "also": [m["id"] for m in ms if m is not rep]})
            for o in opts:
                inv[o].append(i)
        # 인기 백분위: 같은 출처 안에서 몇 %의 작품보다 인기 있는가(같은 값은 가운데 순위)
        pops = collections.defaultdict(list)
        for u in units:
            pops[u["bucket"]].append(_pop(u["rep"]) or 0)
        for b in pops:
            pops[b].sort()
        for u in units:
            L, p = pops[u["bucket"]], _pop(u["rep"]) or 0
            u["pct"] = 50.0 * (bisect.bisect_left(L, p) + bisect.bisect_right(L, p)) / len(L)
        ostat = {}
        for o, ix in inv.items():
            ps = sorted(units[i]["pct"] for i in ix)
            ostat[o] = {"n": len(ix), "share": round(100.0 * len(ix) / len(units), 3),
                        "pop": round(ps[len(ps) // 2], 1) if len(ps) >= MIN_POP_N else None}
        _DATA = {"cards": cards, "units": units, "inv": inv, "opt": cards["options"], "ostat": ostat, "stamp": st}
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
            raise KeyError(f"선택지를 찾지 못했습니다: {n}")
        out.extend(hit)
    return out


def diagnose(opt_ids, verify=True):
    D = load()
    opt, units, inv = D["opt"], D["units"], D["inv"]
    canon = D["cards"].get("canon") or {}
    opt_ids = [canon.get(o, o) for o in opt_ids]   # 이름이 같거나 거의 같은 선택지는 하나로 센다
    mine_all = [o for o in dict.fromkeys(opt_ids) if o in opt]
    unknown_ids = [o for o in dict.fromkeys(opt_ids) if o not in opt]
    mine = frozenset(o for o in mine_all if opt[o]["count"])        # 수집 자료에 나오는 것만 점수에 쓴다
    absent = [o for o in mine_all if not opt[o]["count"]]
    idf = lambda o: opt[o]["idf"] if o in opt else 0.0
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
                        "n_theirs": len(u["opts"]), "pop_pct": round(u["pct"]),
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
    judge = _judge(D, mine_all, absent, near, have, len(pool))
    # 추천마다 바꾼 뒤의 판단을 실제로 다시 계산해, 판단이 나빠지는 추천(예: 겹침 위험이 '높음'이 됨)은 내지 않는다(2026-12-20)
    def ok(frm, to):
        if not verify:
            return True
        after = diagnose([o for o in mine_all if o != frm] + [to], verify=False)["judge"]
        return _rank(after) >= _rank(judge)
    sug = _suggest(D, mine_all, judge, ok=ok)
    labels = {o: {"label": opt[o]["label"], "slot": opt[o]["slot"]} for o in set(mine_all) | set(have) | {x["to"] for x in sug if x.get("to")} if o in opt}
    return {"judge": judge, "suggest": sug, "mine": [card(o) for o in mine_all], "absent": absent, "unknown": unknown_ids, "near": near,
            "distinct": distinct, "common_missing": common, "labels": labels,
            "note": (f"내 선택지 가운데 수집 자료에 나오는 것이 {len(mine):d}개뿐이라 가까운 작품을 찾지 않았습니다. " if len(mine) < MIN_SHARED else "") + "수집 자료(일본 소설 5.6만 편, AniList·MangaDex 약 2.6만 편)와 태그 겹침으로 계산했습니다. 가까운 작품이 없다고 독창적이라는 뜻은 아닙니다."}


def _judge(D, mine_all, absent, near, have, n_pool):
    """네 가지 기준과 종합 판단. 화면은 이 값을 그대로 보여 주고, Claude 설명도 이 값을 근거로 쓴다."""
    ost = D["ostat"]
    # 수집 작품에 한 번도 나오지 않은 설정(n=0)도 드문지 알 수 없으므로 '판단에서 뺀 설정'으로 둔다
    absent = list(absent) + [o for o in mine_all if o not in absent and not ost.get(o, {}).get("n")]
    known = [o for o in mine_all if o not in absent]
    rows = []
    for o in known:
        st = ost[o]
        trait = D["opt"].get(o, {}).get("slot") in TRAIT_SLOTS
        familiar = st["share"] >= COMMON_SHARE
        # 차별점은 수집 작품의 0.2% 미만인 설정만 센다. 예전에는 '가까운 작품 중 20% 이하만 가진 설정'도 셌는데,
        # 소설에서는 설정을 20개 넘게 뽑아서 가까운 작품과 겹치는 설정이 몇 개뿐이라 흔한 설정까지 거의 다 차별점이 됐다(2026-12-20)
        rows.append({"id": o, "n": st["n"], "share": st["share"], "pop": st["pop"], "trait": trait,
                     "familiar": familiar and not trait, "rare": not familiar and not trait})
    story = [r for r in rows if not r["trait"]]
    n = len(story)
    fam = [r for r in story if r["familiar"]]
    rare = [r for r in story if r["rare"]]
    pops = [r["pop"] for r in rows if r["pop"] is not None]
    demand = round(sum(pops) / len(pops), 1) if pops else None
    # 가장 닮은 작품: 겹친 설정 수가 많고, 그 작품 설정 중 겹친 비율이 큰 순서
    best = None
    for b, v in near.items():
        for w in v["works"]:
            k = (len(w["shared"]), len(w["shared"]) / max(1, w["n_theirs"]))
            if best is None or k > best[0]:
                best = (k, b, w)
    risk = "낮음"
    if best:
        (sh, ratio), _, _ = best
        if sh >= CLOSE_SHARED[1] and ratio >= CLOSE_RATIO[1]:
            risk = "높음"
        elif sh >= CLOSE_SHARED[0] and ratio >= CLOSE_RATIO[0]:
            risk = "주의"
    fam_ratio = len(fam) / n if n else 0
    if risk == "높음":
        verdict = "너무 닮음"
    elif n and fam_ratio < FAMILIAR_MIN:
        verdict = "너무 낯섦"
    elif not rare:
        verdict = "흔함"
    else:
        verdict = "적당함"
    lean = "낯선 쪽" if verdict == "적당함" and len(rare) >= RARE_MANY else ("익숙한 쪽" if verdict == "적당함" and len(rare) == 1 else "")
    return {
        "verdict": verdict, "lean": lean,
        "familiar": {"n": len(fam), "of": n, "ids": [r["id"] for r in fam]},
        "rare": {"n": len(rare), "ids": [r["id"] for r in rare]}, "absent": absent,
        "trait": {"n": len(rows) - n, "ids": [r["id"] for r in rows if r["trait"]]},
        "demand": {"avg": demand, "level": None if demand is None else ("높음" if demand >= POP_HIGH else "낮음" if demand <= POP_LOW else "보통"),
                   "rows": sorted([{"id": r["id"], "pop": r["pop"]} for r in rows if r["pop"] is not None], key=lambda r: -r["pop"])},
        "overlap": {"level": risk, "bucket": best[1] if best else None, "work": best[2]["id"] if best else None,
                    "shared": len(best[2]["shared"]) if best else 0, "of_mine": n, "of_theirs": best[2]["n_theirs"] if best else 0,
                    "shared_ids": best[2]["shared"] if best else []},
        "rows": rows,
        "rules": {"common_share": COMMON_SHARE, "familiar_min": FAMILIAR_MIN, "rare_many": RARE_MANY, "close_shared": CLOSE_SHARED,
                  "close_ratio": CLOSE_RATIO, "pop_high": POP_HIGH, "pop_low": POP_LOW},
    }


def _rank(J):
    """판단의 좋고 나쁨: 적당함 2, 적당함(낯선 쪽·익숙한 쪽) 1, 너무 닮음·너무 낯섦·흔함 0."""
    return 2 if J["verdict"] == "적당함" and not J["lean"] else 1 if J["verdict"] == "적당함" else 0


def _suggest(D, mine_all, J, limit=4, ok=None):
    """같은 칸의 다른 설정으로 바꿨을 때 판단이 좋아지는 것을 고른다(AI 없이 계산)."""
    opt, ost, inv = D["opt"], D["ostat"], D["inv"]
    mine = set(mine_all)
    slots_used = {opt[o]["slot"] for o in mine_all if o in opt}
    by_slot = collections.defaultdict(list)
    for o, v in opt.items():
        st = ost.get(o)
        if st and st["pop"] is not None and st["n"] >= SUGGEST_MIN_N and o not in mine:
            by_slot[v["slot"]].append(o)
    # 내 다른 설정과 함께 잘 나오는 정도(맞지 않는 조합을 추천하지 않으려고)
    def fit(o):
        s = set(inv.get(o, ()))
        return sum(1 for m in mine_all if m != o and s.intersection(inv.get(m, ()))) if s else 0
    # 시대·세계와 어울리는가: 그 설정을 가진 작품 중 내 시대·세계인 작품 비율이 전체 비율의 절반은 되어야 한다(현대물에 '기사단장'을 추천하지 않게)
    keep = [m for m in mine_all if m in opt and opt[m]["slot"] in KEEP_SLOTS and inv.get(m)]
    def era_ok(c):
        s = set(inv.get(c, ()))
        return all(len(s.intersection(inv[m])) / len(s) >= 0.5 * len(inv[m]) / len(D["units"]) for m in keep) if s else False
    out = []
    verdict = J["verdict"]
    soften = J["lean"] == "낯선 쪽"
    for r in sorted(J["rows"], key=lambda r: (r["pop"] is not None, r["pop"] or 0)):
        o, slot = r["id"], opt[r["id"]]["slot"]
        if slot in KEEP_SLOTS:
            continue
        base = r["pop"] if r["pop"] is not None else 50
        want_familiar = verdict == "너무 낯섦" and not r["familiar"] and not r["trait"]
        want_rare = verdict == "흔함" and r["familiar"]
        want_pop = r["pop"] is not None and r["pop"] <= POP_LOW
        want_break = verdict == "너무 닮음" and o in J["overlap"]["shared_ids"]
        want_soft = soften and r["rare"] and not r["familiar"]   # 드문 설정이 많으면 하나쯤 익숙한 설정으로
        want_familiar = want_familiar or want_soft
        if not (want_familiar or want_rare or want_pop or want_break):
            continue
        cands = []
        for c in by_slot.get(slot, ()):
            st = ost[c]
            fam_c = st["share"] >= COMMON_SHARE
            if want_familiar and not fam_c:
                continue
            if want_rare and fam_c:
                continue
            # 반응이 좋다는 이유만으로 판단을 거꾸로 밀지 않는다(2026-12-20): 익숙한 설정을 드문 설정으로 바꿔 차별점을 늘리거나,
            # 알맞은 수(1~2개)의 차별점을 익숙한 설정으로 바꿔 줄이지 않는다. 성격·태도는 판단에 세지 않으므로 상관없다
            if not r["trait"] and not (want_familiar or want_rare):
                if r["familiar"] and not fam_c:
                    continue
                if r["rare"] and fam_c and J["rare"]["n"] < RARE_MANY:
                    continue
            gain = st["pop"] - base
            if gain < 8 and not (want_familiar or want_rare or want_break):
                continue
            f = fit(c)
            if f < 2 or not era_ok(c):   # 내 다른 설정과 함께 나온 적이 거의 없으면 어울리지 않는 조합일 수 있다
                continue
            cands.append((f, gain, c))
        cands.sort(key=lambda x: -x[1])
        for f, gain, c in cands[:3]:   # 앞 후보가 판단을 나쁘게 하면 다음 후보를 본다
            if ok and not ok(o, c):
                continue
            why = ("드문 설정이 많아 하나를 익숙한 설정으로 바꿉니다" if want_soft else "익숙한 설정을 늘립니다" if want_familiar else "차별점을 하나 만듭니다" if want_rare
                   else "가장 닮은 작품과 겹치는 설정을 바꿉니다" if want_break else "독자 반응이 더 좋은 설정입니다")
            out.append({"from": o, "to": c, "slot": slot, "pop_from": r["pop"], "pop_to": ost[c]["pop"], "fits": f, "why": why})
            break
    # 흔한 조합이면 아직 비어 있는 칸에 인기 있는 드문 설정을 더해 보기
    if verdict == "흔함":
        extra = [(ost[c]["pop"], c) for s, lst in by_slot.items() if s not in slots_used for c in lst
                 if ost[c]["share"] < COMMON_SHARE and ost[c]["pop"] >= POP_HIGH and era_ok(c) and fit(c) >= 2]
        for p, c in [x for x in sorted(extra, reverse=True)[:4] if not ok or ok(None, x[1])][:2]:
            out.append({"from": None, "to": c, "slot": opt[c]["slot"], "pop_from": None, "pop_to": p, "fits": fit(c), "why": "비어 있는 칸에 드물지만 반응이 좋은 설정을 더합니다"})
    out.sort(key=lambda x: -((x["pop_to"] or 0) - (x["pop_from"] or 50)))
    return out[:limit]


_SYN = {}
SYN_FILES = [("syosetu", "records/syosetu.jsonl", "story"), ("syosetu_r18", "adult/syosetu_r18.jsonl", "story"),
             ("anilist", "records/anilist.jsonl", "description"), ("anilist", "adult/anilist.jsonl", "description"),
             ("mangadex", "records/mangadex.jsonl", "description"), ("mangadex", "adult/mangadex.jsonl", "description")]
SYN_MAX = 1500   # 작품 한 편의 줄거리는 이만큼만 쓴다


def data_root(path=None):
    """원자료 폴더(records/, adult/ 가 든 'data' 폴더)를 찾는다. 'data' 폴더나 그 위 폴더(BL)를 줘도 된다. 없으면 None."""
    base = Path(path).expanduser() if path else ROOT / "data"
    for c in (base, base / "data"):
        if (c / "records" / "syosetu.jsonl").exists() or (c / "adult" / "syosetu_r18.jsonl").exists():
            return c
    return None


def synopsis(ids, data_dir=None):
    """작품 id('출처:번호')로 원자료의 줄거리를 돌려준다. 줄거리 비교(표절 점검)에 쓴다. 처음 부를 때 원자료를 한 번 읽어 둔다(몇 초).
    data_dir: 원자료 폴더(없으면 이 프로젝트의 data/). 원자료를 찾지 못하면 LookupError."""
    base = data_root(data_dir)
    if base is None:
        raise LookupError("원자료 폴더를 찾지 못했습니다")
    with _LOCK:
        if _SYN.get("_base") != str(base):
            _SYN.clear()
            _SYN["_base"] = str(base)
            import re
            tag = re.compile(r"<[^>]+>")
            for name, rel, field in SYN_FILES:
                f = base / rel
                if not f.exists():
                    continue
                with open(f, encoding="utf-8") as fh:
                    for line in fh:
                        try:
                            r = json.loads(line)
                        except ValueError:
                            continue
                        t = r.get(field)
                        if isinstance(t, str) and t.strip() and r.get("source_id") is not None:
                            _SYN["{}:{}".format(name, r["source_id"])] = tag.sub("", t).strip()[:SYN_MAX]
    return {i: _SYN.get(i, "") for i in ids}


def _print(res):
    L = res["labels"]
    lab = lambda o: L.get(o, {}).get("label", o)
    print("내 선택지: " + ", ".join("{}(희귀도 {})".format(c["label"], c["idf"]) for c in res["mine"]))
    if res["absent"]:
        print("수집 자료에 없는 선택지: " + ", ".join(lab(o) for o in res["absent"]))
    for v in res["near"].values():
        print("\n[{}] 후보 {:d}편".format(v["name"], int(v["candidates"])))
        for w in v["works"][:5]:
            print("  {:.3f} {} {} | 겹침: {} | 그쪽만: {}".format(w["similarity"], "★" if w["very_close"] else " ", w["title"][:28], ", ".join(lab(o) for o in w["shared"]),
                                                       ", ".join(lab(o) for o in w["only_theirs"][:4])))
    J = res["judge"]
    print("\n[종합] {} {} | 익숙한 설정 {:d}/{:d} | 드문 설정 {:d} | 독자 반응 {}({}) | 겹침 위험 {}({:d}개 겹침, 그 작품 {:d}개 중)".format(J["verdict"], J["lean"], int(J["familiar"]["n"]), int(J["familiar"]["of"]), int(J["rare"]["n"]), J["demand"]["avg"], J["demand"]["level"], J["overlap"]["level"], int(J["overlap"]["shared"]), int(J["overlap"]["of_theirs"])))
    for r in J["rows"]:
        print("   {} 비율 {:.2f}% 인기 {} {}{}".format(lab(r["id"]), r["share"], r["pop"], "익숙" if r["familiar"] else "드묾", " 차별" if r["rare"] else ""))
    for x in res["suggest"]:
        print(" 추천: {} → {} (인기 {} → {}, 함께 나온 내 설정 {:d}개) {}".format(lab(x["from"]) if x["from"] else "(추가)", lab(x["to"]), x["pop_from"], x["pop_to"], int(x["fits"]), x["why"]))
    print("\n차별점(가까운 작품에 드문 내 선택지): " + ", ".join("{}({:d}/{:d})".format(lab(d["id"]), int(d["in_near"]), int(d["of"])) for d in res["distinct"]))
    print("가까운 작품들이 흔히 가진 것: " + ", ".join("{}({:d}/{:d})".format(lab(d["id"]), int(d["in_near"]), int(d["of"])) for d in res["common_missing"]))


if __name__ == "__main__":
    import time
    t = time.time()
    load()
    t1 = time.time()
    r = diagnose(resolve(sys.argv[1:]))
    print(f"(색인 읽기 {t1 - t:.1f}초, 계산 {time.time() - t1:.2f}초)")
    _print(r)
