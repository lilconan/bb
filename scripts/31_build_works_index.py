# -*- coding: utf-8 -*-
"""진단 1단계: 수집한 작품을 한 형식으로 모으고, 작품마다 원래 태그를 뷰어 선택지 id로 바꿔 색인을 만든다.

입력: data/records, data/adult 의 syosetu·AniList·MangaDex 자료, data/options/mapped.jsonl(태그 → 칸·이름),
      data/options/curated.json(비슷한 이름 묶음), viewer/data.js·options.js(선택지), 아래 EXTRA_MAP(손으로 보강한 대응)
출력: data/index/works.jsonl  작품 한 건당 한 줄
      data/index/meta.json    건수와 연결 비율, 선택지 id 합치기 표, 새 선택지 후보
      data/index/review.md    사람이 눈으로 확인할 표본(대응표 상위 200개, 같은 작품 묶음 표본)
- AO3는 줄거리가 없어서 작품 색인에 넣지 않는다(2단계 통계에서 따로 쓴다).
- 성적 표현, 미성년 관련, 작품 형식(단편, 공모전 이름 등) 태그는 선택지에 잇지 않는다.
- 같은 칸 안에서 이름이 같은 선택지는 첫 번째 id(손으로 채운 기본 선택지 우선)로 합친다.
- AniList 만화와 MangaDex에서 제목이 같은 작품은 연도·원어 국가가 맞을 때만 한 작품(group)으로 묶는다.
실행: python3 scripts/31_build_works_index.py   (외부 호출 없음, 다시 실행하면 전체를 새로 만든다)
"""
import ast
import collections
import io
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "index"

# 0단계 실측에서 연결되지 않던 흔한 태그를 기존 선택지에 잇는다. (칸, 선택지 이름)
EXTRA_MAP = {
    u"異世界転生": [("special", u"환생"), ("era", u"이세계 판타지")],
    u"異世界転移": [("special", u"차원이동"), ("era", u"이세계 판타지")],
    u"パラレルワールド": [("special", u"차원이동")],
    u"ダンジョン": [("era", u"이세계 판타지")],
    u"年の差": [("start", u"나이 차이가 나는 사이")],
    u"年下攻め": [("start", u"나이 차이가 나는 사이"), ("bot_nature", u"연상의")],
    u"年下攻": [("start", u"나이 차이가 나는 사이"), ("bot_nature", u"연상의")],
    u"年下×年上": [("start", u"나이 차이가 나는 사이"), ("bot_nature", u"연상의")],
    u"年上受け": [("start", u"나이 차이가 나는 사이"), ("bot_nature", u"연상의")],
    u"おっさん受け": [("start", u"나이 차이가 나는 사이"), ("bot_nature", u"연상의")],
    u"年上攻め": [("start", u"나이 차이가 나는 사이"), ("bot_nature", u"연하인")],
    u"三角関係": [("obstacle", u"둘 사이에 끼어든 제삼자")],
    u"love triangle": [("obstacle", u"둘 사이에 끼어든 제삼자")],
    u"浮気": [("obstacle", u"둘 사이에 끼어든 제삼자")],
    u"ntr": [("obstacle", u"둘 사이에 끼어든 제삼자")],
    u"バッドエンド": [("tone", u"애절하고 아프게")],
    u"psychological": [("tone", u"어둡고 위태롭게")],
    u"gore": [("tone", u"어둡고 피폐하게")],
    u"スプラッタ": [("tone", u"어둡고 피폐하게")],
    u"ハードボイルド": [("tone", u"시리어스하고 진지하게")],
    u"family life": [("tone", u"잔잔한 일상처럼")],
    u"cute boys doing cute things": [("tone", u"말랑말랑하고 달콤하게")],
    u"sports": [("stage", u"스포츠 구단")],
    u"crime": [("era", u"현대 느와르(조직·암흑가)")],
    u"mafia": [("era", u"현대 느와르(조직·암흑가)"), ("top_role", u"마피아 간부")],
    u"music": [("era", u"밴드물")],
    u"video games": [("era", u"가상 게임 세계")],
    u"現代ファンタジー": [("era", u"현대 도시"), ("special", u"초능력")],
    u"片思い": [("motif", u"풋풋한 짝사랑")],
    u"片想い": [("motif", u"풋풋한 짝사랑")],
    u"unrequited love": [("motif", u"풋풋한 짝사랑")],
    u"delinquents": [("start", u"모범적인 사람과 제멋대로인 사람")],
    u"奴隷": [("start", u"주인과 아랫사람")],
    u"セフレ": [("start", u"하룻밤을 보내고 모른 척하는 사이")],
    u"聖女": [("bot_role", u"신관")],
    u"coming of age": [("motif", u"구원과 성장")],
    u"共依存": [("top_attitude", u"집착한다"), ("bot_attitude", u"집착한다")],
    u"敬語攻め": [("top_attitude", u"꼬박꼬박 존댓말을 쓴다")],
    u"バトル": [("motif", u"이능력 배틀")],
    u"主人公受け": [("arc_owner", u"수")],
    u"受け視点": [("arc_owner", u"수")],
    u"攻め視点": [("arc_owner", u"공")],
    u"魔法": [("special", u"초능력")],
    # 1단계 표본 검토에서 고친 것(자동 대응이 틀렸던 태그)
    u"騎士": [("top_role", u"기사단장")],
    u"友情": [("start", u"가까운 친구")],
    u"イケメン": [("top_nature", u"외모가 뛰어난")],
    u"主従": [("start", u"주인과 아랫사람")],
    u"婚約破棄": [("obstacle", u"파혼")],
    u"tsundere": [("bot_nature", u"새침한")],
    u"悪魔": [("special", u"인외존재")],
    u"demons": [("special", u"인외존재")],
    u"marriage": [("start", u"이미 부부인 사이")],   # 넓은 '결혼' 태그가 계약 결혼에 잘못 이어져 있었다
    u"政略結婚": [("adhesion", u"정략혼")],
    u"arranged marriage": [("adhesion", u"정략혼")],
    u"forced marriage": [("adhesion", u"정략혼")],
    u"fake marriage": [("adhesion", u"계약 결혼")],
    u"marriage of convenience": [("adhesion", u"계약 결혼")],
    u"enemies to lovers": [("start", u"서로 싫어하는 사이")],
    u"enemies": [("start", u"서로 싫어하는 사이")],
    u"ケンカップル": [("start", u"서로 싫어하는 사이"), ("top_attitude", u"티격태격 다툰다")],
    u"犬猿の仲": [("start", u"서로 싫어하는 사이")],
    u"rivals to lovers": [("start", u"오랜 라이벌 사이")],
    u"スクールラブ": [("tone", u"풋풋하고 설레게")],   # 학교 배경은 고등학생일 수 있어 시대(대학 캠퍼스)에 잇지 않는다
}
# EXTRA_MAP에 있는 태그는 자동 대응(mapped.jsonl)을 쓰지 않고 이 표만 쓴다.
# 잇지 않는 태그(성적 표현, 미성년 관련, 작품 형식, 너무 넓은 장르). 대응표에 있어도 건너뛴다.
NO_MAP = set(t.lower() for t in u"""ボーイズラブ|ＢＬ|BL|R15|R18|R-18|Boys' Love|Romance|Drama|恋愛|冒険|ガールズラブ|残酷な描写あり|男主人公|女主人公|Male Protagonist
Primarily Male Cast|Primarily Adult Cast|Primarily Teen Cast|Full Color|Long Strip|Web Comic|Oneshot|Doujinshi|Anthology|Adaptation|Shoujo|Foreign
短編|二次創作|創作BL|私小説|番外編|オリジナル|AI直接使用|ご都合主義|腐女子|ゲイ|同性愛|ホモ|メンズラブ|ブロマンス|Bisexual|LGBTQ+ Themes
学園|学校|学生|学校/学園|School|School Life|高校生|少年|変態|異種姦|Hentai|Nudity|Fellatio|Rape|レイプ|強姦|強姦/レイプ|無理矢理|無理やり|凌辱|輪姦|近親相姦|Incest|Inseki|兄弟|双子
調教|監禁|拘束|媚薬|触手|中出し|Nakadashi|らぶえっち|エロ|アホエロ|淫語|濁点喘ぎ|♡喘ぎ|結腸責め|乳首責め|んほぉ系|潮吹き|快楽堕ち|メス堕ち|連続絶頂
アナル|フェラ|自慰|玩具|小スカ|3P|複数|Threesome|Handjob|Masturbation|Bondage|Sex Toys|Fingering|Virginity|Prostitution|SM|鬼畜|Sexual Violence""".replace("\n", "|").split("|"))
# 맞는 선택지가 없어 새 선택지로 둘지 사용자가 정할 태그
NEW_CANDIDATES = [u"ハッピーエンド", u"ハピエン", u"体格差", u"Crossdressing", u"女装", u"男の娘", u"TS", u"性転換", u"女体化", u"TSF",
                  u"Gender Bending", u"男性妊娠", u"妊娠", u"主人公最強", u"悪役令嬢", u"逆ハーレム", u"総受け", u"リバ", u"天災", u"怪獣", u"Otaku Culture"]


def lit(v):
    try:
        return ast.literal_eval(v) if isinstance(v, str) and v[:1] in "[{" else v
    except Exception:
        return v


def norm_label(t):
    return re.sub(u"[\\s·,()（）]", "", t)


def norm_title(t):
    return re.sub(r"[\W_]+", "", unicodedata.normalize("NFKC", str(t)).lower())


def load_options():
    js = u"""global.window={};require(process.argv[1]+"/viewer/data.js");require(process.argv[1]+"/viewer/options.js");
const D=window.DATA,E=window.EXTRA,o={};for(const s of D.slots){o[s.id]=(s.options||[]).map(x=>({id:x.id,label:x.label,hand:1})).concat((E[s.id]||[]).map(x=>({id:x.id,label:x.label})));}
for(const k in E)if(!o[k])o[k]=E[k].map(x=>({id:x.id,label:x.label}));process.stdout.write(JSON.stringify(o));"""
    out = subprocess.run(["node", "-e", js, str(ROOT)], capture_output=True, check=True)
    return json.loads(out.stdout.decode("utf-8"))


def build_tag_map(opts):
    # 24번 스크립트의 이름 고치기와 칸 이름 표를 그대로 쓴다(정의 부분만 읽는다)
    src = io.open(ROOT / "scripts" / "24_build_viewer_options.py", encoding="utf-8").read()
    head = src.split("\nout = {}")[0].replace(u'cur = json.load(io.open(ROOT / "data" / "options" / "curated.json", encoding="utf-8"))', "")
    ns = {"__file__": str(ROOT / "scripts" / "24_build_viewer_options.py")}
    exec(head, ns)
    rename, slot_map = ns["RENAME"], ns["SLOT_MAP"]

    canon, lab2id = {}, {}   # 같은 칸에서 이름이 같은 선택지는 첫 id로 합친다
    for slot, arr in opts.items():
        for o in arr:
            k = (slot, norm_label(o["label"]))
            if k not in lab2id:
                lab2id[k] = o["id"]
            canon[o["id"]] = lab2id[k]

    def find(slot, label, fuzzy=True):
        nl = norm_label(label)
        if (slot, nl) in lab2id:
            return lab2id[(slot, nl)]
        if fuzzy and len(nl) >= 2:
            hits = set(lab2id[(s, l)] for (s, l) in lab2id if s == slot and (nl in l or l in nl))
            if len(hits) == 1:
                return hits.pop()
        return None

    cur = json.load(io.open(ROOT / "data" / "options" / "curated.json", encoding="utf-8"))
    member = {}
    for key, items in cur.items():
        for x in items:
            for m in x.get("members", []) + [x["label"]]:
                member[(key, m)] = x["label"]

    tag2ids = collections.defaultdict(set)
    for line in io.open(ROOT / "data" / "options" / "mapped.jsonl", encoding="utf-8"):
        m = json.loads(line)
        raw = m["raw"].strip().lower()
        if m["slot"] == "skip" or not m["label"] or raw in NO_MAP:
            continue
        if m["slot"] in ("nature", "attitude", "role"):
            keys = [m["slot"] + "_" + w for w in (["top", "bottom"] if not m["who"] else ["top" if m["who"] == "top" else "bottom"])]
        else:
            keys = [m["slot"]]
        for key in keys:
            vslot = slot_map.get(key, key)
            lab = member.get((key, m["label"]), m["label"])
            for cand in (rename.get(lab, lab), lab, m["label"], rename.get(m["label"], m["label"])):
                oid = find(vslot, cand)
                if oid:
                    tag2ids[raw].add(oid)
                    break
    missing = []
    for raw in EXTRA_MAP:
        tag2ids.pop(raw.lower(), None)
    for raw, pairs in EXTRA_MAP.items():
        for slot, label in pairs:
            oid = find(slot, label, fuzzy=False)
            if oid:
                tag2ids[raw.lower()].add(oid)
            else:
                missing.append((raw, slot, label))
    if missing:
        sys.exit("EXTRA_MAP의 선택지를 찾지 못했습니다: %r" % missing)
    return tag2ids, canon


def iter_source(name, path):
    for line in io.open(path, encoding="utf-8"):
        r = json.loads(line)
        if name.startswith("syosetu"):
            tags = [t for t in (lit(r.get("keywords")) or []) if isinstance(t, str)]
            title = r.get("title") or ""
            year = (r.get("general_firstup") or "")[:4]
            pop = {"fav": int(r.get("fav_novel_cnt") or 0), "votes": int(r.get("all_hyoka_cnt") or 0), "point": int(r.get("global_point") or 0)}
            lang, country, kind = "ja", "JP", "novel"
        elif name == "anilist":
            tags = list(lit(r.get("genres")) or []) + [t["name"] for t in (lit(r.get("tags")) or []) if isinstance(t, dict) and not t.get("spoiler")]
            tt = lit(r.get("title")) or {}
            title = (tt.get("native") or tt.get("romaji") or tt.get("english") or "") if isinstance(tt, dict) else str(tt)
            year = str(r.get("start_year") or "")
            pop = {"popularity": int(r.get("popularity") or 0), "favourites": int(r.get("favourites") or 0),
                   "score": int(r.get("average_score")) if str(r.get("average_score") or "").isdigit() else None}
            country = r.get("country_of_origin") or ""
            lang, kind = {"JP": "ja", "KR": "ko", "CN": "zh", "TW": "zh"}.get(country, ""), (r.get("type") or "").lower()
        else:  # mangadex
            tags = list(lit(r.get("tags")) or [])
            tt = lit(r.get("title")) or {}
            title = (list(tt.values()) or [""])[0] if isinstance(tt, dict) else str(tt)
            year = str(r.get("year") or "")
            pop = {}
            lang = r.get("original_language") or ""
            country, kind = {"ja": "JP", "ko": "KR", "zh": "CN", "zh-hk": "CN"}.get(lang, ""), "manga"
        year = year if re.match(r"^\d{4}$", year) else ""
        gl = name.startswith("syosetu") and any(t in (u"ガールズラブ", u"GL", u"百合") for t in tags)
        blr = r.get("bl_tag_rank") if name == "anilist" else None
        yield r, dict(gl=gl, bl_rank=int(blr) if str(blr or "").isdigit() else None, source=name, sid=r["source_id"], adult=str(r.get("adult")) == "True", lang=lang, country=country, kind=kind,
                      title=title, year=int(year) if year else None, url=r.get("url"), tags=tags, pop=pop)


def titles_of(name, r):
    if name == "anilist":
        tt = lit(r.get("title")) or {}
        return [x for x in (tt.values() if isinstance(tt, dict) else [tt]) if x]
    out = list((lit(r.get("title")) or {}).values())
    for d in lit(r.get("alt_titles")) or []:
        if isinstance(d, dict):
            out += list(d.values())
    return [x for x in out if x]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    opts = load_options()
    tag2ids, canon = build_tag_map(opts)
    label_of = {o["id"]: (s, o["label"]) for s, arr in opts.items() for o in arr}
    files = [("syosetu", "records/syosetu.jsonl"), ("syosetu_r18", "adult/syosetu_r18.jsonl"), ("anilist", "records/anilist.jsonl"),
             ("anilist", "adult/anilist.jsonl"), ("mangadex", "records/mangadex.jsonl"), ("mangadex", "adult/mangadex.jsonl")]
    works, raws = [], {}
    tag_hits = collections.Counter()
    for name, rel in files:
        for r, w in iter_source(name, ROOT / "data" / rel):
            ids = set()
            for t in w["tags"]:
                hit = tag2ids.get(str(t).strip().lower())
                if hit:
                    ids |= set(canon.get(i, i) for i in hit)
                    tag_hits[(name.split("_")[0], str(t))] += 1
            w["opts"] = sorted(ids)
            w["id"] = "%s:%s" % (name, w["sid"])
            if name in ("anilist", "mangadex"):
                raws[w["id"]] = titles_of(name, r)
            works.append(w)

    # 같은 작품 묶기: AniList 만화 ↔ MangaDex, 제목이 같고 연도 차이 2년 이하, 원어 국가 같음, 짧은 흔한 제목은 연도가 있어야 함
    by_id = {w["id"]: w for w in works}
    idx = collections.defaultdict(set)
    for w in works:
        if w["source"] == "anilist" and w["kind"] == "manga":
            for t in raws[w["id"]]:
                n = norm_title(t)
                if len(n) >= 2:
                    idx[n].add(w["id"])
    groups, rejected = [], collections.Counter()
    for w in works:
        if w["source"] != "mangadex":
            continue
        cands = {}
        for t in raws[w["id"]]:
            n = norm_title(t)
            for a in idx.get(n, ()):
                cands[a] = min(cands.get(a, 99), len(n))
        best = None
        for a, ln in sorted(cands.items(), key=lambda kv: abs((by_id[kv[0]]["year"] or 0) - (w["year"] or 0))):
            aw = by_id[a]
            if aw["country"] and w["country"] and aw["country"] != w["country"]:
                rejected["원어 국가 다름"] += 1
                continue
            if aw["year"] and w["year"] and abs(aw["year"] - w["year"]) > 2:
                rejected["연도 3년 이상 차이"] += 1
                continue
            if ln <= 4 and not (aw["year"] and w["year"]):
                rejected["짧은 제목에 연도 없음"] += 1
                continue
            best = a
            break
        if best:
            w["group"] = by_id[best]["group"] = by_id[best].get("group") or best
            groups.append((w["id"], best))
    for w in works:
        w.setdefault("group", w["id"])

    with io.open(OUT / "works.jsonl", "w", encoding="utf-8") as f:
        for w in works:
            w.pop("tags", None)
            f.write(json.dumps(w, ensure_ascii=False) + "\n")

    # 통계와 표본
    stat = collections.OrderedDict()
    for w in works:
        k = w["source"] + ("(성인)" if w["adult"] and w["source"] != "syosetu_r18" else "")
        s = stat.setdefault(k, {"works": 0, "ge1": 0, "ge3": 0, "n": []})
        s["works"] += 1
        s["ge1"] += len(w["opts"]) >= 1
        s["ge3"] += len(w["opts"]) >= 3
        s["n"].append(len(w["opts"]))
    summary = {}
    for k, s in stat.items():
        n = sorted(s["n"])
        summary[k] = {"works": s["works"], "opts_median": n[len(n) // 2], "ge1_pct": round(s["ge1"] / s["works"] * 100, 1), "ge3_pct": round(s["ge3"] / s["works"] * 100, 1)}
    n_groups = len(set(w["group"] for w in works))
    meta = {"works": len(works), "distinct_works": n_groups, "grouped_pairs": len(groups), "group_rejected": dict(rejected), "by_source": summary,
            "options_total": len(label_of), "options_after_merge": len(set(canon.values())), "tags_mapped": len(tag2ids),
            "new_candidates": NEW_CANDIDATES, "canon": {k: v for k, v in canon.items() if k != v}}
    json.dump(meta, io.open(OUT / "meta.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    lines = [u"# 1단계 확인 표본", u"", u"`scripts/31_build_works_index.py`가 만든 색인을 사람이 확인하기 위한 표본입니다. 이상한 줄에 표시해 주세요.", u"",
             u"## 1. 태그 → 선택지 대응 상위 200개(작품 수 순)", u"", u"| 순위 | 자료 | 원래 태그 | 작품 수 | 연결된 선택지 |", u"|---|---|---|---|---|"]
    for i, ((src, t), c) in enumerate(tag_hits.most_common(200), 1):
        labs = sorted(set(u"%s: %s" % label_of[canon.get(x, x)] for x in tag2ids[t.strip().lower()]))
        lines.append(u"| %d | %s | %s | %d | %s |" % (i, src, t.replace("|", "/"), c, u", ".join(labs)))
    import random
    random.seed(11)
    lines += [u"", u"## 2. 같은 작품으로 묶은 MangaDex ↔ AniList 표본 50쌍", u"", u"| 번호 | MangaDex | AniList | 연도 | 원어 |", u"|---|---|---|---|---|"]
    for i, (m, a) in enumerate(random.sample(groups, min(50, len(groups))), 1):
        mw, aw = by_id[m], by_id[a]
        lines.append(u"| %d | %s | %s | %s / %s | %s / %s |" % (i, mw["title"][:40].replace("|", "/"), aw["title"][:40].replace("|", "/"), mw["year"], aw["year"], mw["country"], aw["country"]))
    lines += [u"", u"## 3. 맞는 선택지가 없어 새로 둘지 정할 태그", u""] + [u"- %s" % t for t in NEW_CANDIDATES]
    io.open(OUT / "review.md", "w", encoding="utf-8").write(u"\n".join(lines) + u"\n")
    print(json.dumps({k: v for k, v in meta.items() if k not in ("canon", "new_candidates")}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
