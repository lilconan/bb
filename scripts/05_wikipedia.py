#!/usr/bin/env python3
"""2단계: 위키백과 공식 API(MediaWiki API)에서 BL 작품 문서의 줄거리와 등장인물을 수집한다.

하는 일
1. 분류에 속한 문서 목록을 받는다(list=categorymembers).
   - 영어판 "Category:Boys' love television series"의 나라별 하위 분류(포스터 분류 제외)
   - 일본어판 "Category:ボーイズラブ漫画", "Category:ボーイズラブ小説"와 그 하위 분류 한 단계
     (작가 분류는 작품 문서가 아니므로 제외)
   - 분류 검색으로 찾아서 직접 확인한 추가 분류(EXTRA_TARGETS)
2. 문서마다 일반 글 형태의 본문 전체를 받는다(prop=extracts, explaintext). 요청 한 번에 문서 한 건이다.
3. 본문에서 줄거리 부분과 등장인물 부분을 문단 제목으로 찾아 따로 저장한다.

지키는 규칙
- 요청은 한 번에 하나씩만 보낸다(병렬 요청 없음).
- 요청 간격은 5~10초로 둔다. 2026-12-13에 2~5초 간격으로 보냈을 때 429 응답을 받았기 때문이다.
  5~10초 간격에서도 429/503 응답을 받으면 10~20초, 20~40초로 한 단계씩 더 늘린다.
- 모든 요청에 maxlag=5를 붙이고, 서버가 지연을 알리면 기다렸다가 다시 보낸다.
- 차단 응답이 반복되면(StopCollection) 우회하지 않고 그 자리에서 멈춘다.
- 이미지는 받지 않고, 이미지 주소도 저장하지 않는다.
- 위키백과 글은 CC BY-SA 4.0이므로 기록마다 license와 문서 주소, 판 번호를 남긴다.
- 미성년 관련 표시에 걸린 문서는 기록에도, 원문 보관에도 남기지 않는다(번호와 걸린 낱말만 남긴다).

다시 실행하면 이미 저장한 문서와 건너뛴 문서는 다시 받지 않고 이어서 진행한다.

사용법
  python3 scripts/05_wikipedia.py                # 전체 수집(이어서 진행)
  python3 scripts/05_wikipedia.py --limit 5      # 문서 5건만 받아 보는 시험
  python3 scripts/05_wikipedia.py --discover     # 분류 검색으로 추가 분류 후보만 찾아서 보여 준다
  python3 scripts/05_wikipedia.py --list-only    # 분류별 문서 목록만 만든다
  python3 scripts/05_wikipedia.py --refresh-list # 문서 목록을 새로 받는다
  python3 scripts/05_wikipedia.py --add "ja:Category:日本のBLドラマ"   # 분류를 더한다(여러 번 쓸 수 있다)
"""

import argparse
import hashlib
import json
import re
import sys
import time

import common
from common import LOGS, PoliteSession, RecordWriter, StopCollection, now_iso, save_raw

SOURCE = "wikipedia"
API = "https://%s.wikipedia.org/w/api.php"
LICENSE = "CC BY-SA 4.0"
LICENSE_URL = "https://creativecommons.org/licenses/by-sa/4.0/"
MAXLAG = 5
MAX_LAG_RETRIES = 6          # 서버 지연 안내를 연속으로 이만큼 받으면 멈춘다
# 요청 간격(초). 2~5초 간격에서 429 응답을 받았으므로 5~10초에서 시작하고, 429/503을 받을 때마다 한 단계씩 늘린다.
INTERVAL_LEVELS = [(5.0, 10.0), (10.0, 20.0), (20.0, 40.0)]

TARGETS_PATH = LOGS / "wikipedia.targets.json"
SKIPPED_PATH = LOGS / "wikipedia.skipped.jsonl"
DISCOVER_PATH = LOGS / "wikipedia.category_search.json"

# (언어, 분류, 작품 종류, 하위 분류를 한 단계 내려갈지)
BASE_TARGETS = [
    ("en", "Category:Boys' love television series", "drama", True),
    ("ja", "Category:ボーイズラブ漫画", "manga", True),
    ("ja", "Category:ボーイズラブ小説", "novel", True),
]
# 2026-12-13에 분류 검색(--discover)으로 찾아서, 작품 문서가 모여 있음을 확인한 분류
EXTRA_TARGETS = [
    ("en", "Category:Boys' love anime and manga", "manga_anime", False),
    ("en", "Category:Shōnen-ai anime and manga", "manga_anime", False),
    ("en", "Category:Boys' love manhua", "manga", False),
    ("en", "Category:Boys' love manhwa", "manga", False),
    ("en", "Category:Yaoi light novels", "novel", False),
    ("en", "Category:Danmei novels", "novel", False),
    ("en", "Category:Japanese boys' love films", "film", False),
    ("ko", "분류:보이즈 러브 만화", "manga", False),
    ("ko", "분류:야오이 만화", "manga", False),
    ("ko", "분류:야오이 소설", "novel", False),
    ("zh", "Category:BL漫畫", "manga", False),
    ("zh", "Category:BL小說", "novel", False),
    ("zh", "Category:角川Ruby文庫", "novel", False),
]

# 하위 분류 가운데 받지 않는 것
_SKIP_IMAGE_CAT = re.compile(r"(posters?|cover images|images|logos)\s*$", re.IGNORECASE)   # 이미지 분류
_SKIP_PEOPLE_CAT = re.compile(r"(漫画家|小説家|漫畫家|小说家|小說家|만화가|소설가|artists|writers|novelists)\s*$", re.IGNORECASE)  # 작가(사람) 분류
# 목록 문서는 작품 문서가 아니므로 받지 않는다
_SKIP_TITLE = re.compile(r"^(List of |Lists of )|の一覧$|一覧$| 목록$|列表$")

# --discover에서 쓰는 검색어
DISCOVER_QUERIES = {
    "en": ["boys' love", "yaoi", "danmei", "boys love film", "shōnen-ai", "boys' love novels"],
    "ja": ["ボーイズラブ", "やおい", "BL映画", "BL漫画", "BL小説", "耽美"],
    "ko": ["보이즈 러브", "야오이", "BL 드라마", "BL"],
    "zh": ["耽美", "BL", "BL電影", "BL電視劇", "耽改"],
}

# --- 문단 제목으로 줄거리와 등장인물을 찾는 규칙 ---------------------------------
_PLOT = {
    "en": re.compile(r"\b(plot|synopsis|synopses|premise|storyline|story|summary)\b", re.IGNORECASE),
    "ja": re.compile(r"あらすじ|ストーリー|梗概|シノプシス|筋書き|^物語$|^物語の"),
    "ko": re.compile(r"줄거리|시놉시스|스토리"),
    "zh": re.compile(r"剧情|劇情|故事|情节|情節|梗概|大綱|大纲|[內内]容[簡简]介|[內内]容介[紹绍]|^(作品)?[簡简]介$"),
}
_CHAR = {
    "en": re.compile(r"\b(characters?|cast)\b", re.IGNORECASE),
    "ja": re.compile(r"登場人物|キャラクター|キャスト|主要人物|登場キャラ|出演"),
    "ko": re.compile(r"등장\s*인물|캐릭터|출연|주요\s*인물|인물\s*소개"),
    "zh": re.compile(r"角色|人物|演員|演员|登場"),
}
# 제목에 이런 말이 있으면 줄거리나 등장인물 문단으로 보지 않는다(노래, 상품, 수상 목록 등)
_NOT_STORY = {
    "en": re.compile(r"\b(awards?|ratings?|sales|charts?|soundtracks?|songs?|music|albums?|polls?|merchandise|books?)\b", re.IGNORECASE),
    "ja": re.compile(r"ソング|CD|ブック|グッズ|商品|主題歌|出演作|ストーリーボード"),
    "ko": re.compile(r"음반|노래|상품|수상"),
    "zh": re.compile(r"作者|歌曲|音樂|音乐|專輯|专辑|獎項|奖项|商品"),
}
_HEADING = re.compile(r"^(={2,6})[ \t]*(.+?)[ \t]*\1[ \t]*$", re.MULTILINE)


def split_sections(text):
    """본문을 [(단계, 문단 제목, 글)]로 나눈다. 첫 항목은 머리말(단계 0)이다."""
    sections = []
    pos, level, heading = 0, 0, ""
    for m in _HEADING.finditer(text):
        sections.append((level, heading, text[pos:m.start()].strip()))
        level, heading, pos = len(m.group(1)), m.group(2).strip(), m.end()
    sections.append((level, heading, text[pos:].strip()))
    return sections


def classify_heading(heading, lang):
    """문단 제목이 줄거리면 'plot', 등장인물이면 'characters', 아니면 None."""
    if _NOT_STORY[lang].search(heading):
        return None
    is_plot = bool(_PLOT[lang].search(heading))
    is_char = bool(_CHAR[lang].search(heading))
    if is_plot and is_char:
        # 중국어 "故事人物"는 등장인물이고, 영어 "Plot and characters"는 줄거리 쪽에 둔다.
        return "characters" if lang == "zh" else "plot"
    if is_plot:
        return "plot"
    if is_char:
        return "characters"
    return None


def extract_parts(text, lang):
    """본문에서 머리말, 줄거리, 등장인물을 분리한다.

    줄거리나 등장인물 문단 아래에 있는 하위 문단은 그 문단에 함께 넣는다.
    하위 문단의 제목이 다른 쪽에 해당하면(예: 줄거리 아래의 '등장인물') 그쪽으로 옮긴다.
    """
    sections = split_sections(text)
    parts = {"plot": [], "characters": []}   # 각 항목: [문단 제목, [글 조각]]
    stack = []                               # (단계, 종류)
    for level, heading, body in sections[1:]:
        while stack and stack[-1][0] >= level:
            stack.pop()
        own = classify_heading(heading, lang)
        kind = own or (stack[-1][1] if stack else None)
        stack.append((level, kind))
        if not kind:
            continue
        if own or not parts[kind]:
            parts[kind].append([heading, [body] if body else []])
        else:
            parts[kind][-1][1].append((f"[{heading}]\n{body}") if body else f"[{heading}]")
    result = {"intro": sections[0][2], "headings": [h for _, h, _ in sections[1:]]}
    for kind in ("plot", "characters"):
        segments = [(h, "\n\n".join(chunks).strip()) for h, chunks in parts[kind]]
        result[kind + "_headings"] = [h for h, _ in segments]
        filled = [(h, t) for h, t in segments if t]
        if len(filled) == 1:
            result[kind] = filled[0][1]
        else:
            result[kind] = "\n\n".join(f"[{h}]\n{t}" for h, t in filled)
    return result


# --- API 호출 ---------------------------------------------------------------------
class Api:
    """요청을 한 번에 하나씩 보내고, 지연 안내와 차단 응답을 처리한다."""

    def __init__(self, min_interval=None, max_interval=None):
        base = (min_interval or INTERVAL_LEVELS[0][0], max_interval or INTERVAL_LEVELS[0][1])
        self.levels = [base] + [lv for lv in INTERVAL_LEVELS[1:] if lv[0] > base[0]]
        self.level = 0
        self.session = PoliteSession(min_interval=base[0], max_interval=base[1])
        self.lag_waits = 0
        self.rate_limited = 0

    def slow_down(self, why):
        self.rate_limited += 1
        if self.level + 1 < len(self.levels):
            self.level += 1
            self.session.min_interval, self.session.max_interval = self.levels[self.level]
            print(f"  ! {why}을(를) 받아 요청 간격을 {self.session.min_interval:.0f}~{self.session.max_interval:.0f}초로 늘립니다.", flush=True)
        else:
            print(f"  ! {why}을(를) 받았습니다. 요청 간격은 이미 가장 긴 단계({self.session.min_interval:.0f}~{self.session.max_interval:.0f}초)입니다.", flush=True)

    def get(self, lang, params):
        """(응답 JSON, 응답 객체)를 돌려준다."""
        params = dict(params)
        params.update({"format": "json", "formatversion": "2", "maxlag": str(MAXLAG)})
        url = API % lang
        lag_retries = 0
        server_errors = 0
        while True:
            before = self.session.request_count
            resp = self.session.get(url, params=params)
            if self.session.request_count - before > 1:
                self.slow_down("429/503 응답")
            if resp.status_code >= 500 and server_errors < 3:
                server_errors += 1
                print(f"  ! HTTP {resp.status_code} 응답. {int(30 * server_errors):d}초 뒤에 다시 시도합니다.", flush=True)
                time.sleep(30 * server_errors)
                continue
            if resp.status_code != 200:
                raise StopCollection(f"HTTP {resp.status_code} 응답을 받아 멈춥니다: {resp.url}")
            try:
                data = resp.json()
            except ValueError as e:
                raise StopCollection(f"JSON이 아닌 응답을 받아 멈춥니다: {resp.url}") from e
            error = data.get("error")
            if not error:
                return data, resp
            code = error.get("code", "")
            if code in ("maxlag", "ratelimited"):
                lag_retries += 1
                self.lag_waits += 1
                if code == "ratelimited":
                    self.slow_down("요청 한도 초과 안내")
                if lag_retries > MAX_LAG_RETRIES:
                    raise StopCollection(f"서버의 지연/한도 안내({code})가 {int(lag_retries):d}회 이어져 멈춥니다: {resp.url}")
                retry_after = resp.headers.get("Retry-After", "")
                wait = max(int(retry_after) if retry_after.isdigit() else 5, 5) * lag_retries
                print("  ! 서버 안내({}: {}). {:d}초 기다립니다.".format(code, error.get("info", "")[:80], int(wait)), flush=True)
                time.sleep(min(wait, 120))
                continue
            raise RuntimeError("API 오류({}): {}".format(code, error.get("info", "")))


def cat_slug(lang, category):
    """원문 보관 파일 이름에 쓸 짧은 식별자."""
    return "{}_{}".format(lang, hashlib.md5(category.encode("utf-8"), usedforsecurity=False).hexdigest()[:10])


def list_category(api, lang, category):
    """분류에 직접 속한 문서 [(번호, 제목)]와 하위 분류 [이름]을 받는다."""
    pages, subcats = [], []
    cont, n = None, 0
    while True:
        params = {"action": "query", "list": "categorymembers", "cmtitle": category,
                  "cmlimit": "500", "cmprop": "ids|title|type"}
        if cont:
            params["cmcontinue"] = cont
        data, resp = api.get(lang, params)
        save_raw(SOURCE, f"cat_{cat_slug(lang, category)}_{int(n):02d}.json", resp.content, resp.url)
        for m in data.get("query", {}).get("categorymembers", []):
            if m.get("type") == "subcat":
                subcats.append(m["title"])
            elif m.get("type") == "page" and m.get("ns") == 0:
                pages.append((m["pageid"], m["title"]))
        cont = data.get("continue", {}).get("cmcontinue")
        if not cont:
            return pages, subcats
        n += 1


def build_targets(api, roots):
    """수집할 문서 목록을 만든다. 같은 문서가 여러 분류에 있으면 한 건으로 합친다."""
    categories, excluded, pages = [], [], {}

    def add_pages(lang, category, kind, role, parent, members):
        kept = 0
        for pageid, title in members:
            if _SKIP_TITLE.search(title):
                if not any(ex.get("title") == title and ex["lang"] == lang for ex in excluded):
                    excluded.append({"lang": lang, "title": title, "category": category, "reason": "목록 문서"})
                continue
            sid = f"{lang}:{pageid}"
            entry = pages.setdefault(sid, {"lang": lang, "pageid": pageid, "title": title, "categories": [], "kinds": []})
            if category not in entry["categories"]:
                entry["categories"].append(category)
            if kind not in entry["kinds"]:
                entry["kinds"].append(kind)
            kept += 1
        categories.append({"lang": lang, "category": category, "kind": kind, "role": role, "parent": parent,
                           "listed": len(members), "targets": kept})
        print(f"  {lang:<4} {category:<58} 문서 {len(members):4d}건 (대상 {int(kept):d}건)", flush=True)

    for lang, category, kind, expand, role in roots:
        members, subcats = list_category(api, lang, category)
        add_pages(lang, category, kind, role, None, members)
        for sub in subcats:
            if not expand:
                continue
            if _SKIP_IMAGE_CAT.search(sub):
                excluded.append({"lang": lang, "category": sub, "parent": category, "reason": "이미지 분류"})
                continue
            if _SKIP_PEOPLE_CAT.search(sub):
                excluded.append({"lang": lang, "category": sub, "parent": category, "reason": "작가(사람) 분류"})
                continue
            sub_members, _ = list_category(api, lang, sub)
            add_pages(lang, sub, kind, role, category, sub_members)
    return {"listed_at": now_iso(), "roots": [list(r) for r in roots], "categories": categories,
            "excluded": excluded, "pages": pages}


def discover(api):
    """분류 이름공간을 검색해서 BL 관련 분류 후보와 문서 수를 보여 준다."""
    summary = {}
    for lang, queries in DISCOVER_QUERIES.items():
        titles = []
        for i, q in enumerate(queries):
            data, resp = api.get(lang, {"action": "query", "list": "search", "srnamespace": "14",
                                        "srsearch": q, "srlimit": "50", "srprop": ""})
            save_raw(SOURCE, f"catsearch_{lang}_{int(i):02d}.json", resp.content, resp.url)
            for hit in data.get("query", {}).get("search", []):
                if hit["title"] not in titles:
                    titles.append(hit["title"])
        info = {}
        for i in range(0, len(titles), 50):
            data, resp = api.get(lang, {"action": "query", "prop": "categoryinfo", "titles": "|".join(titles[i:i + 50])})
            save_raw(SOURCE, f"catinfo_{lang}_{int(i // 50):02d}.json", resp.content, resp.url)
            for p in data.get("query", {}).get("pages", []):
                ci = p.get("categoryinfo", {})
                info[p["title"]] = {"pages": ci.get("pages", 0), "subcats": ci.get("subcats", 0), "files": ci.get("files", 0)}
        summary[lang] = info
        print(f"== {lang} 판: 분류 {len(titles):d}개")
        for t in titles:
            c = info.get(t, {})
            print("   {:<60} 문서 {:6d}  하위 분류 {:4d}  파일 {:4d}".format(t, int(c.get("pages", 0)), int(c.get("subcats", 0)), int(c.get("files", 0))))
    DISCOVER_PATH.write_text(json.dumps({"searched_at": now_iso(), "queries": DISCOVER_QUERIES, "results": summary},
                                        ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"검색 결과를 저장했습니다: {DISCOVER_PATH}")


# --- 건너뛴 문서 기록 -------------------------------------------------------------
def load_skipped():
    skipped = {}
    if SKIPPED_PATH.exists():
        with open(SKIPPED_PATH, encoding="utf-8") as f:
            for line in f:
                try:
                    row = json.loads(line)
                    skipped[row["source_id"]] = row.get("reason", "")
                except (ValueError, KeyError):
                    continue
    return skipped


def log_skipped(source_id, reason, **extra):
    """건너뛴 문서는 번호와 이유만 남긴다(제목과 본문은 남기지 않는다)."""
    row = {"source_id": source_id, "reason": reason, "at": now_iso()}
    row.update(extra)
    with open(SKIPPED_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def matched_word(texts):
    """미성년 필터에 걸린 낱말과, 그 낱말이 들어 있던 단어를 돌려준다(오탐 확인용)."""
    pattern = getattr(common, "_ALWAYS_DROP", None)
    if pattern is None:
        return None, None
    joined = " \n ".join(t for t in texts if isinstance(t, str))
    m = pattern.search(joined)
    if not m:
        return None, None
    # 걸린 낱말을 감싸고 있는 단어(같은 종류의 글자가 이어진 부분)만 구한다. 예: "ロリ" → "カロリー"
    # 문장을 남기지 않도록, 글자 종류가 바뀌는 곳에서 끊고 길이도 제한한다.
    def kind_of(ch):
        if "\u30a0" <= ch <= "\u30ff":
            return "katakana"
        if "\uac00" <= ch <= "\ud7a3":
            return "hangul"
        if "\u4e00" <= ch <= "\u9fff":
            return "cjk"
        if ch.isascii() and (ch.isalnum() or ch in "-'"):
            return "latin"
        return None
    start, end = m.start(), m.end()
    kind = kind_of(joined[start])
    reach = 3 if kind == "cjk" else 12
    while kind and start > 0 and kind_of(joined[start - 1]) == kind and m.start() - start < reach:
        start -= 1
    while kind and end < len(joined) and kind_of(joined[end]) == kind and end - m.end() < reach:
        end += 1
    return m.group(0), joined[start:end]


def fetch_page(api, writer, sid, target, counters):
    lang, pageid = target["lang"], target["pageid"]
    data, resp = api.get(lang, {
        "action": "query", "prop": "extracts|info|pageprops", "pageids": str(pageid),
        "explaintext": "1", "exsectionformat": "wiki", "exlimit": "1",
        "inprop": "url", "ppprop": "wikibase_item|disambiguation",
    })
    pages = data.get("query", {}).get("pages", [])
    page = pages[0] if pages else {}
    text = page.get("extract") or ""
    reason = None
    if not page or page.get("missing") or page.get("invalid"):
        reason = "없는 문서"
    elif page.get("redirect"):
        reason = "넘겨주기 문서"
    elif "disambiguation" in (page.get("pageprops") or {}):
        reason = "동음이의 문서"
    elif not text.strip():
        reason = "본문 없음"
    if reason:
        save_raw(SOURCE, f"page_{lang}_{pageid}.json", resp.content, resp.url)
        log_skipped(sid, reason)
        counters[reason] = counters.get(reason, 0) + 1
        return f"건너뜀({reason})"

    title = page.get("title") or target["title"]
    check_texts = [title, text]
    if common.minor_risk(check_texts, False):
        # 필터에 걸린 문서는 원문도 보관하지 않고, 번호와 걸린 낱말만 남긴다.
        term, word = matched_word(check_texts)
        writer.write({"source_id": sid, "url": "", "age_rating": "general"}, adult=False, check_texts=check_texts)
        log_skipped(sid, "미성년 필터", matched=term, matched_word=word)
        return f"제외(미성년 필터: {word})"

    save_raw(SOURCE, f"page_{lang}_{pageid}.json", resp.content, resp.url)
    parts = extract_parts(text, lang)
    record = {
        "source_id": sid,
        "url": page.get("canonicalurl") or page.get("fullurl") or f"https://{lang}.wikipedia.org/?curid={pageid}",
        "title": title,
        "lang": lang,
        "age_rating": "general",
        "license": LICENSE,
        "license_url": LICENSE_URL,
        "attribution": f"Wikipedia contributors ({lang}.wikipedia.org)",
        "revision_id": page.get("lastrevid"),
        "page_touched": page.get("touched"),
        "wikidata_id": (page.get("pageprops") or {}).get("wikibase_item"),
        "categories": target["categories"],
        "kinds": target["kinds"],
        "has_plot": bool(parts["plot"]),
        "has_characters": bool(parts["characters"]),
        "plot_headings": parts["plot_headings"],
        "character_headings": parts["characters_headings"],
        "section_headings": parts["headings"],
        "intro": parts["intro"],
        "plot": parts["plot"],
        "characters": parts["characters"],
        "text": text,
        "text_chars": len(text),
    }
    if not writer.write(record, adult=False, check_texts=check_texts):
        return "중복"
    if record["has_plot"]:
        counters["줄거리 있음"] = counters.get("줄거리 있음", 0) + 1
    if record["has_characters"]:
        counters["등장인물 있음"] = counters.get("등장인물 있음", 0) + 1
    return "저장 — 줄거리 {:d}자, 등장인물 {:d}자".format(len(record["plot"]), len(record["characters"]))


def main():
    parser = argparse.ArgumentParser(description="위키백과에서 BL 작품 문서의 줄거리와 등장인물을 수집한다.")
    parser.add_argument("--limit", type=int, default=0, help="이번 실행에서 받을 문서 수(0이면 전부)")
    parser.add_argument("--discover", action="store_true", help="분류 검색으로 추가 분류 후보만 찾는다")
    parser.add_argument("--list-only", action="store_true", help="문서 목록만 만들고 본문은 받지 않는다")
    parser.add_argument("--refresh-list", action="store_true", help="저장해 둔 문서 목록을 버리고 새로 받는다")
    parser.add_argument("--no-extra", action="store_true", help="추가 분류(EXTRA_TARGETS)를 빼고 받는다")
    parser.add_argument("--add", action="append", default=[], metavar="언어:분류", help="분류를 더한다. 예: ja:Category:日本のBLドラマ")
    parser.add_argument("--min-interval", type=float, default=0, help="요청 간격의 최솟값(초). 기본값 5")
    parser.add_argument("--max-interval", type=float, default=0, help="요청 간격의 최댓값(초). 기본값 10")
    args = parser.parse_args()
    if args.min_interval and args.min_interval < 2:
        parser.error("요청 간격은 2초보다 짧게 둘 수 없습니다.")
    if args.max_interval and args.max_interval < (args.min_interval or INTERVAL_LEVELS[0][0]):
        parser.error("요청 간격의 최댓값이 최솟값보다 작습니다.")
    if args.min_interval and not args.max_interval and args.min_interval > INTERVAL_LEVELS[0][1]:
        parser.error("--min-interval을 10초보다 길게 줄 때는 --max-interval도 함께 적습니다.")

    api = Api(args.min_interval, args.max_interval)
    LOGS.mkdir(parents=True, exist_ok=True)

    if args.discover:
        try:
            discover(api)
        except StopCollection as exc:
            print(f"멈춤: {exc}")
            return 2
        return 0

    roots = [(l, c, k, e, "기본") for l, c, k, e in BASE_TARGETS]
    if not args.no_extra:
        roots += [(l, c, k, e, "추가") for l, c, k, e in EXTRA_TARGETS]
    for item in args.add:
        lang, _, category = item.partition(":")
        if lang not in _PLOT or not category:
            parser.error(f"--add 는 '언어:분류' 꼴로 적습니다(언어: en, ja, ko, zh). 받은 값: {item}")
        roots.append((lang, category, "added", False, "직접 지정"))

    writer = RecordWriter(SOURCE)
    counters = {}
    stopped = None
    fetched = 0
    try:
        # 1) 문서 목록
        targets = None
        if TARGETS_PATH.exists() and not args.refresh_list:
            cached = json.loads(TARGETS_PATH.read_text(encoding="utf-8"))
            if cached.get("roots") == [list(r) for r in roots]:
                targets = cached
                print("저장해 둔 문서 목록을 씁니다({}에 받은 목록, 문서 {:d}건).".format(cached.get("listed_at"), len(cached["pages"])))
        if targets is None:
            print("분류별 문서 목록을 받습니다.")
            targets = build_targets(api, roots)
            TARGETS_PATH.write_text(json.dumps(targets, ensure_ascii=False, indent=1), encoding="utf-8")
            print("문서 목록을 저장했습니다: {} (겹치는 문서를 합쳐 {:d}건)".format(TARGETS_PATH, len(targets["pages"])))
            for ex in targets["excluded"]:
                print("  제외: {} {} ({})".format(ex["lang"], ex.get("category") if "title" not in ex else ex["title"], ex["reason"]))
        if args.list_only:
            return 0

        # 2) 문서 본문
        skipped = load_skipped()
        todo = [(sid, t) for sid, t in targets["pages"].items() if sid not in writer.seen and sid not in skipped]
        total = len(targets["pages"])
        print("대상 {:d}건 가운데 이미 저장 {:d}건, 이미 건너뜀 {:d}건, 남은 문서 {:d}건.".format(int(total), int(sum(1 for sid in targets["pages"] if sid in writer.seen)), int(sum(1 for sid in targets["pages"] if sid in skipped)), len(todo)))
        if args.limit:
            todo = todo[:args.limit]
            print(f"이번 실행에서는 {len(todo):d}건만 받습니다.")
        api_errors = 0
        for i, (sid, target) in enumerate(todo, 1):
            try:
                outcome = fetch_page(api, writer, sid, target, counters)
                api_errors = 0
            except RuntimeError as exc:
                # 이 문서는 건너뛴 것으로 적지 않으므로, 다음 실행에서 다시 받는다.
                api_errors += 1
                counters["API 오류"] = counters.get("API 오류", 0) + 1
                outcome = f"오류 — {exc}"
                if api_errors >= 5:
                    raise StopCollection(f"API 오류가 {api_errors}회 이어져 멈춥니다: {exc}") from exc
            fetched += 1
            print("[{:d}/{:d}] {} {} — {}".format(int(i), len(todo), sid, target["title"], outcome), flush=True)
    except StopCollection as exc:
        stopped = str(exc)
        print(f"멈춤: {stopped}")
    except KeyboardInterrupt:
        stopped = "사용자가 중단함"
        print("중단했습니다. 다시 실행하면 이어서 진행합니다.")
    finally:
        summary = writer.close({
            "requests": api.session.request_count, "fetched_pages": fetched, "counters": counters,
            "rate_limited_events": api.rate_limited, "lag_waits": api.lag_waits,
            "interval": [api.session.min_interval, api.session.max_interval], "stopped": stopped,
        })
        print(f"요약: {json.dumps(summary, ensure_ascii=False)}")
    return 2 if stopped else 0


if __name__ == "__main__":
    sys.exit(main())
