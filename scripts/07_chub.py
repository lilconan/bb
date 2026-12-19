#!/usr/bin/env python3
"""Chub.ai 공개 API에서 남남 로맨스 계열 캐릭터 카드의 글자 자료를 수집한다.

호출하는 주소는 두 가지뿐이며, 둘 다 로그인·토큰·쿠키 없이 호출한다.
- 검색:      GET https://api.chub.ai/search
- 카드 한 건: GET https://api.chub.ai/api/characters/{제작자}/{카드}?full=true

지키는 규칙
- 요청 간격과 재시도는 common.PoliteSession의 기본값(2~5초)을 그대로 쓴다.
- 401·403 응답을 받은 카드는 건너뛰고 건수만 센다. 401·403이 연속으로 이어지면 차단으로 보고 멈춘다.
  다른 User-Agent, 다른 주소, 프록시로 차단을 피하지 않는다.
- nsfl=false 조건으로 극단적인 수위의 카드는 받지 않는다.
- 성인 표시가 붙은 카드는 data/adult/chub.jsonl 에, 나머지는 data/records/chub.jsonl 에 저장한다.
- 미성년 관련 표시가 있거나 18세 미만의 나이가 적힌 카드는 저장하지 않고, 응답 원문도 남기지 않는다.
- 이미지는 받지 않는다. 기록에는 이미지 주소도 넣지 않는다.
- 다시 실행하면 이미 저장한 카드와 이미 제외한 카드를 건너뛰고 이어서 진행한다.

약관 메모(2026-12-13 확인, https://chub.ai/tos, 2026-05-15 개정판)
- 자동 호출이나 수집을 금지하는 조항은 없다.
- "Commercial Use" 조항은 이용자 제작물(UGC)을 개인적·비상업적 용도로 쓸 수 있다고 하고,
  사전 서면 허락 없이 상업적 목적으로 복제·집적(aggregate)하는 것을 금지한다.
  전체 수집을 실행하기 전에 이 조항이 이번 용도에 해당하는지 사용자가 판단해야 한다.

실행 메모(2026-12-13)
- 검색 주소는 정상으로 응답했으나, 카드 한 건 주소는 요청 8건 모두 403("Blocked ... appears automated")을 돌려주었다.
  이 때문에 카드 본문을 읽어 기록으로 만드는 부분은 실제 응답으로 확인하지 못했고, 가짜 응답으로만 실행해 보았다.

Chub 응답의 항목 이름에 관한 메모
- definition.personality 는 표준 카드(V2)의 description(인물 설정 본문)에 해당하고,
  definition.tavern_personality 가 V2의 personality, definition.description 은 제작자가 쓴 공개 소개 글이다
  (SillyTavern의 변환 방식 기준). 기록에는 Chub의 항목 이름을 그대로 쓴다.

사용법
  python3 07_chub.py --test         검색 두 쪽, 카드 10건으로 시험
  python3 07_chub.py --list-only    대상 카드의 수만 확인(카드 본문은 받지 않음)
  python3 07_chub.py                전체 수집
"""

import argparse
import hashlib
import json
import re
import signal
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from common import (
    LOGS,
    PoliteSession,
    RecordWriter,
    StopCollection,
    minor_risk,
    now_iso,
    save_raw,
)

SOURCE = "chub"
SEARCH_URL = "https://api.chub.ai/search"
CARD_URL = "https://api.chub.ai/api/characters/%s"
PAGE_URL = "https://chub.ai/characters/%s"
LOG_PATH = LOGS / "07_chub.log"
SKIP_PATH = LOGS / "07_chub.skip.jsonl"

# 남남 로맨스에 해당하는 태그 표기. 2026-12-13에 검색 결과의 태그에서 확인한 표기만 넣었다.
# 표기가 통일되어 있지 않아 서로 겹치므로, 카드 경로를 기준으로 중복을 없앤다.
TARGET_TAGS = [
    "Gay", "mlm", "Yaoi", "BL",
    "gay🏳️‍🌈", "Homosexual", "M4M", "MxM", "M/M",
    "Boys Love", "boyslove", "Boy Love", "Gay Romance", "mlm gay", "gayrelationship", "Omegaverse mlm",
    "Bara", "#bara",
]
# 남남 전용 표기가 아닌 장르 태그. --with-omegaverse 를 줄 때만 대상에 넣는다.
# (2026-12-13 기준 435건 가운데 369건에는 위의 남남 표기 태그가 하나도 없었다.)
OPTIONAL_TAGS = ["Omegaverse"]

PAGE_SIZE = 200              # 쪽당 건수. 200건까지 받아지는 것을 확인했다.
MAX_CONSECUTIVE_BLOCKED = 5  # 401·403이 이만큼 이어지면 차단으로 보고 멈춘다.
MAX_CONSECUTIVE_ERRORS = 5   # 그 밖의 오류 응답이 이만큼 이어지면 멈춘다.

# lang_id(숫자)의 뜻은 문서로 확인하지 못했다. 표본의 93% 이상이 24이고 모두 영어 카드여서 24만 영어로 적는다.
LANG_BY_ID = {24: "en"}


# --- 진행 기록 -----------------------------------------------------------------

def log(message):
    line = f"{now_iso()} {message}"
    print(line, flush=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(line + "\n")


# --- 미성년 관련 검사(common.minor_risk에 더하는 검사) ---------------------------------

_NUMBER_WORDS = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
    "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15,
    "sixteen": 16, "seventeen": 17,
}
_AGE_PATTERNS = [
    # "17 years old", "17-year-old", "17 yr old"
    re.compile(r"(?<![\d.,])(\d{1,2})\s*-?\s*(?:years?|yrs?)[\s-]*old\b", re.IGNORECASE),
    # "17yo", "17 y/o", "17 y.o."
    re.compile(r"(?<![\d.,])(\d{1,2})\s*-?\s*(?:y\s*/\s*o\b|yo\b|y\.\s*o\.?)", re.IGNORECASE),
    # "age: 16", "Age = 16", "aged 16", "age of 16", "**Age:** 16", "Age(16)"
    re.compile(
        r"\bage[ds]?\s*(?:is|of)?\s*[:=\-–(\[]?\s*[\"'*_\s]*(\d{1,2})"
        r"(?!\d)(?!\s*(?:\+|%|years?\s+(?:ago|older|younger|later|apart)))",
        re.IGNORECASE,
    ),
    # "looks 15", "appears to be about 16"
    re.compile(
        r"\b(?:looks?|appears?)\s+(?:to\s+be\s+)?(?:about\s+|around\s+|like\s+(?:he(?:'s|\s+is)\s+|a\s+)?)?(\d{1,2})\b"
        r"(?!\s*(?:[-–:/%'\"]|\.\d|x\b|times\b|years?\s+(?:younger|older)|(?:feet|foot|ft|inch(?:es)?|cm|kg|lbs?|pounds?)\b))",
        re.IGNORECASE,
    ),
    # "17세", "16살", "15歳", "14岁"
    re.compile(r"(?<!\d)(\d{1,2})\s*(?:세(?![대기계])|살(?!\w)|歳|才|岁|歲)"),
]
_AGE_WORD_PATTERN = re.compile(
    r"\b({})[\s-]*(?:years?|yrs?)[\s-]*old\b".format("|".join(_NUMBER_WORDS)), re.IGNORECASE
)
# 태그에 있으면 등급과 관계없이 제외하는 표시
_MINOR_TAG = re.compile(
    r"\b(?:teen(?:s|age|aged|ager|agers)?|pre-?teen|under-?aged?|minors?|child(?:ren)?|kids?|toddler"
    r"|schoolboy|school ?kid|high ?school(?:er)?|middle ?school(?:er)?|elementary|loli(?:con)?|shota(?:con)?"
    r"|cub|young boy|little boy)\b",
    re.IGNORECASE,
)
# 이름과 한 줄 소개에 있으면 등급과 관계없이 제외하는 표시(긴 글에서는 오탐이 많은 낱말을 뺐다)
_MINOR_TEXT = re.compile(
    r"\b(?:teen(?:s|age|aged|ager|agers)?|pre-?teen|under-?aged?|schoolboy|high ?school(?:er)?|middle ?school(?:er)?)\b",
    re.IGNORECASE,
)


def explicit_minor_age(texts):
    """글에 18세 미만의 나이가 적혀 있으면 그 표기를 돌려준다. 없으면 None."""
    for text in texts:
        if not isinstance(text, str) or not text:
            continue
        for pattern in _AGE_PATTERNS:
            for m in pattern.finditer(text):
                if 1 <= int(m.group(1)) < 18:
                    return " ".join(m.group(0).split())[:40]
        m = _AGE_WORD_PATTERN.search(text)
        if m:
            return " ".join(m.group(0).split())[:40]
    return None


def minor_reason(name, tagline, tags, long_texts, adult):
    """저장하면 안 되는 카드이면 이유를 문자열로 돌려준다. 문제가 없으면 None."""
    for tag in tags:
        m = _MINOR_TAG.search(tag)
        if m:
            return f"태그 '{m.group(0).lower()}'"
    for text in (name, tagline):
        m = _MINOR_TEXT.search(text or "")
        if m:
            return f"이름·소개 '{m.group(0).lower()}'"
    age = explicit_minor_age([name, tagline] + list(long_texts))
    if age:
        return f"나이 표기 '{age}'"
    if minor_risk([name, tagline, " ".join(tags)] + list(long_texts), adult):
        return "공통 규칙(common.minor_risk)"
    return None


# --- 글자 정리 ------------------------------------------------------------------

_IMAGE_PATTERNS = [
    re.compile(r"!\[[^\]]*\]\([^)]*\)"),                    # 마크다운 이미지
    re.compile(r"<img\b[^>]*>", re.IGNORECASE),             # HTML 이미지
    re.compile(r"https?://[^\s\"'<>)\]]+\.(?:png|jpe?g|gif|webp|avif|bmp|svg)(?:\?[^\s\"'<>)\]]*)?", re.IGNORECASE),
    re.compile(
        r"https?://(?:avatars\.charhub\.io|[a-z0-9.-]*imgur\.com|files\.catbox\.moe|[a-z0-9.-]*ibb\.co"
        r"|[a-z0-9.-]*imgbb\.com|[a-z0-9.-]*postimg\.cc)/[^\s\"'<>)\]]*",
        re.IGNORECASE,
    ),
]


def clean_text(value):
    """문자열에서 이미지 표시와 이미지 주소를 지운다. 문자열이 아니면 빈 문자열."""
    if not isinstance(value, str):
        return ""
    for pattern in _IMAGE_PATTERNS:
        value = pattern.sub("", value)
    return value.strip()


def clean_tags(topics):
    return [t.strip() for t in (topics or []) if isinstance(t, str) and t.strip()]


def has_nsfw_mark(node):
    """목록 항목에 보이는 성인 표시: NSFW 태그 또는 nsfw_image."""
    if node.get("nsfw_image"):
        return True
    return any(t.lower() == "nsfw" for t in clean_tags(node.get("topics")))


def lorebook_entries(book):
    """내장 로어북에서 항목의 이름, 키워드, 내용만 꺼낸다."""
    if not isinstance(book, dict):
        return []
    entries = book.get("entries") or []
    if isinstance(entries, dict):
        entries = list(entries.values())
    result = []
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        content = clean_text(entry.get("content"))
        if not content:
            continue
        keys = entry.get("keys") or entry.get("key") or []
        if isinstance(keys, str):
            keys = [keys]
        result.append({
            "name": clean_text(entry.get("name") or entry.get("comment") or ""),
            "keys": [k for k in keys if isinstance(k, str)],
            "content": content,
        })
    return result


# --- 이어 하기용 기록 -------------------------------------------------------------

def path_hash(path):
    return hashlib.sha256(path.encode("utf-8")).hexdigest()[:24]


def load_skips():
    """이전 실행에서 받은 뒤 제외한 카드의 목록. 제외한 카드의 이름이 남지 않도록 경로의 해시만 적는다."""
    skips = {}
    if SKIP_PATH.exists():
        with open(SKIP_PATH, encoding="utf-8") as f:
            for line in f:
                try:
                    item = json.loads(line)
                    skips[item["id"]] = item.get("reason", "")
                except (ValueError, KeyError):
                    continue
    return skips


def remember_skip(skips, path, reason):
    key = path_hash(path)
    skips[key] = reason
    with open(SKIP_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps({"id": key, "reason": reason, "at": now_iso()}, ensure_ascii=False) + "\n")


# --- 검색 ---------------------------------------------------------------------

def search_page(session, topics, page, nsfw, page_size, inclusive_or=False):
    """검색 한 쪽을 받아 (전체 건수, 항목 목록)을 돌려준다."""
    params = {
        "namespace": "characters",
        "topics": topics,
        "page": page,
        "first": page_size,
        "sort": "created_at",
        "nsfw": "true" if nsfw else "false",
        "nsfl": "false",
        "count": "true",
    }
    if inclusive_or:
        params["inclusive_or"] = "true"
    resp = session.get(SEARCH_URL, params=params)
    if resp.status_code in (401, 403):
        raise StopCollection(f"검색 요청이 HTTP {resp.status_code} 응답을 받았습니다. 차단으로 보고 멈춥니다.")
    if resp.status_code != 200:
        raise StopCollection(f"검색 요청이 HTTP {resp.status_code} 응답을 받았습니다.")
    try:
        body = resp.json()
    except ValueError as e:
        raise StopCollection("검색 응답이 JSON이 아닙니다.") from e
    data = body.get("data", body) if isinstance(body, dict) else {}
    return data.get("count"), data.get("nodes") or []


def collect_general_paths(session, tags, page_size):
    """nsfw=false 조건으로도 나오는 카드(사이트가 성인 표시를 붙이지 않은 카드)의 경로를 모은다."""
    paths = set()
    page = 1
    while True:
        count, nodes = search_page(session, ",".join(tags), page, False, page_size, inclusive_or=True)
        for node in nodes:
            if node.get("fullPath"):
                paths.add(node["fullPath"])
        if len(nodes) < page_size or (isinstance(count, int) and page * page_size >= count):
            return paths, count
        page += 1


def collect_index(session, tags, page_size, max_pages):
    """태그마다 검색 결과를 끝까지 넘기면서 카드 경로별 목록 정보를 모은다(중복 제거)."""
    index = {}
    tag_counts = {}
    pages_used = 0
    for tag in tags:
        page = 1
        while True:
            if max_pages and pages_used >= max_pages:
                log(f"검색 쪽수 상한({int(max_pages):d}쪽)에 닿아 목록 수집을 여기서 끝냅니다.")
                return index, tag_counts
            count, nodes = search_page(session, tag, page, True, page_size)
            pages_used += 1
            tag_counts[tag] = count
            for node in nodes:
                path = node.get("fullPath")
                if not path:
                    continue
                if path not in index:
                    index[path] = {"node": node, "matched": []}
                if tag not in index[path]["matched"]:
                    index[path]["matched"].append(tag)
            log(f"검색 태그={tag} {int(page):d}쪽: {len(nodes):d}건 받음(이 태그의 결과 수 {count}, 누적 카드 {len(index):d}건)")
            if len(nodes) < page_size or (isinstance(count, int) and page * page_size >= count):
                break
            page += 1
    return index, tag_counts


# --- 카드 한 건 ------------------------------------------------------------------

def build_record(path, node, definition, adult, matched):
    tags = clean_tags(node.get("topics"))
    record = {
        "source_id": path,
        "url": PAGE_URL % path,
        "age_rating": "nsfw" if adult else "general",
        "lang": LANG_BY_ID.get(node.get("lang_id")),
        "lang_id": node.get("lang_id"),
        "name": clean_text(node.get("name") or definition.get("name")),
        "tagline": clean_text(node.get("tagline") or definition.get("tagline")),
        "tags": tags,
        "matched_tags": matched,
        "description": clean_text(definition.get("description") or node.get("description")),
        "personality": clean_text(definition.get("personality")),
        "tavern_personality": clean_text(definition.get("tavern_personality")),
        "scenario": clean_text(definition.get("scenario")),
        "first_message": clean_text(definition.get("first_message")),
        "example_dialogs": clean_text(definition.get("example_dialogs")),
        "alternate_greetings": [clean_text(g) for g in (definition.get("alternate_greetings") or []) if isinstance(g, str) and g.strip()],
        "lorebook_entries": lorebook_entries(definition.get("embedded_lorebook")),
        "n_tokens": node.get("nTokens"),
        "star_count": node.get("starCount"),
        "n_chats": node.get("nChats"),
        "n_messages": node.get("nMessages"),
        "created_at": node.get("createdAt"),
        "last_activity_at": node.get("lastActivityAt"),
    }
    return record


def raw_name(path):
    return re.sub(r"[^A-Za-z0-9._-]", "_", path.replace("/", "__"))[:180] + ".json"


class Stop(Exception):
    """종료 신호를 받았을 때 정리하고 끝내기 위한 예외."""


def _on_signal(signum, _frame):
    raise Stop(f"종료 신호({int(signum):d})를 받았습니다.")


def main():
    parser = argparse.ArgumentParser(description="Chub.ai 남남 로맨스 계열 캐릭터 카드 수집")
    parser.add_argument("--test", action="store_true", help="시험: Yaoi·BL 태그의 검색 두 쪽과 카드 10건만 처리")
    parser.add_argument("--list-only", action="store_true", help="대상 카드의 수만 확인하고 카드 본문은 받지 않음")
    parser.add_argument("--tags", help="쉼표로 구분한 태그 목록(기본값 대신 사용)")
    parser.add_argument("--with-omegaverse", action="store_true", help="Omegaverse 태그도 대상에 넣음")
    parser.add_argument("--max-pages", type=int, default=0, help="검색 쪽수 상한(0이면 끝까지)")
    parser.add_argument("--max-cards", type=int, default=0, help="카드 요청 수 상한(0이면 끝까지)")
    parser.add_argument("--page-size", type=int, default=PAGE_SIZE, help="검색 쪽당 건수")
    args = parser.parse_args()

    tags = [t.strip() for t in args.tags.split(",") if t.strip()] if args.tags else list(TARGET_TAGS)
    if args.with_omegaverse and not args.tags:
        tags += OPTIONAL_TAGS
    if args.test:
        if not args.tags:
            tags = ["Yaoi", "BL"]
        args.max_pages = args.max_pages or 2
        args.max_cards = args.max_cards or 10
        if args.page_size == PAGE_SIZE:
            args.page_size = 50

    signal.signal(signal.SIGTERM, _on_signal)
    session = PoliteSession()
    writer = RecordWriter(SOURCE)
    skips = load_skips()
    stats = {
        "mode": "test" if args.test else ("list_only" if args.list_only else "full"),
        "target_cards": 0,
        "card_requests": 0,
        "dropped_minor_listing": 0,
        "dropped_minor_card": 0,
        "skipped_401_403": 0,
        "skipped_404": 0,
        "skipped_no_definition": 0,
        "skipped_error": 0,
        "skipped_done_before": 0,
        "stopped": "",
    }
    log("시작: 방식={}, 태그 {:d}개, 이미 저장된 기록 {:d}건, 이전에 제외한 카드 {:d}건".format(stats["mode"], len(tags), int(writer.already), len(skips)))
    exit_code = 0
    try:
        # 1) 사이트가 성인 표시를 붙이지 않은 카드의 목록(nsfw=false로도 나오는 카드)
        general_paths, general_count = collect_general_paths(session, tags, args.page_size)
        log(f"nsfw=false 조건으로 나오는 카드: {len(general_paths):d}건(응답의 결과 수 {general_count})")

        # 2) 태그별 검색 결과를 모아 중복을 없앤다
        index, tag_counts = collect_index(session, tags, args.page_size, args.max_pages)
        stats["target_cards"] = len(index)
        stats["tag_counts"] = tag_counts
        for path, item in index.items():
            item["adult"] = (path not in general_paths) or has_nsfw_mark(item["node"])
        n_adult = sum(1 for item in index.values() if item["adult"])
        log(f"태그별 결과 수: {json.dumps(tag_counts, ensure_ascii=False)}")
        log(f"중복을 제외한 대상 카드: {len(index):d}건(성인 표시 {int(n_adult):d}건, 일반 {int(len(index) - n_adult):d}건)")

        # 3) 목록 정보만으로 걸러지는 카드는 본문을 요청하지 않는다
        queue = []
        for path, item in index.items():
            node = item["node"]
            reason = minor_reason(
                node.get("name") or "", node.get("tagline") or "", clean_tags(node.get("topics")),
                [node.get("description") or ""], item["adult"],
            )
            if reason:
                stats["dropped_minor_listing"] += 1
                continue
            queue.append(path)
        log("목록 단계에서 미성년 필터로 제외: {:d}건, 본문을 요청할 카드: {:d}건".format(int(stats["dropped_minor_listing"]), len(queue)))

        if args.list_only:
            log("목록 확인만 하고 끝냅니다(--list-only).")
            return 0

        # 4) 별 수가 많은 카드부터 본문을 받는다
        queue.sort(key=lambda p: -(index[p]["node"].get("starCount") or 0))
        blocked_streak = 0
        error_streak = 0
        started = time.time()
        for position, path in enumerate(queue, 1):
            if path in writer.seen or path_hash(path) in skips:
                stats["skipped_done_before"] += 1
                continue
            if args.max_cards and stats["card_requests"] >= args.max_cards:
                log(f"카드 요청 수 상한({int(args.max_cards):d}건)에 닿아 여기서 끝냅니다.")
                break
            item = index[path]
            url = CARD_URL % path
            resp = session.get(url, params={"full": "true"})
            stats["card_requests"] += 1

            if resp.status_code in (401, 403):
                stats["skipped_401_403"] += 1
                blocked_streak += 1
                log(f"건너뜀(HTTP {resp.status_code}): {path}")
                if blocked_streak >= MAX_CONSECUTIVE_BLOCKED:
                    raise StopCollection(f"카드 요청이 401·403 응답을 {int(blocked_streak):d}회 연속으로 받았습니다. 차단으로 보고 멈춥니다.")
                continue
            blocked_streak = 0
            if resp.status_code == 404:
                stats["skipped_404"] += 1
                remember_skip(skips, path, "http_404")
                continue
            definition = None
            node = None
            if resp.status_code == 200:
                try:
                    body = resp.json()
                    node = body.get("node", body) if isinstance(body, dict) else None
                    definition = node.get("definition") if isinstance(node, dict) else None
                except ValueError:
                    node = None
            if resp.status_code != 200 or not isinstance(node, dict):
                stats["skipped_error"] += 1
                error_streak += 1
                log(f"건너뜀(HTTP {resp.status_code}, 응답을 읽지 못함): {path}")
                if error_streak >= MAX_CONSECUTIVE_ERRORS:
                    raise StopCollection(f"오류 응답이 {int(error_streak):d}회 연속되어 멈춥니다.")
                continue
            error_streak = 0
            if not isinstance(definition, dict):
                stats["skipped_no_definition"] += 1
                remember_skip(skips, path, "no_definition")
                continue

            # 목록에서 얻은 값보다 카드 응답의 값이 최신이므로 카드 응답을 우선한다
            merged = dict(item["node"])
            merged.update({k: v for k, v in node.items() if k != "definition" and v is not None})
            adult = item["adult"] or has_nsfw_mark(merged)
            record = build_record(path, merged, definition, adult, item["matched"])
            long_texts = [record["description"], record["personality"], record["tavern_personality"], record["scenario"]]
            reason = minor_reason(record["name"], record["tagline"], record["tags"], long_texts, adult)
            if reason and not reason.startswith("공통 규칙"):
                stats["dropped_minor_card"] += 1
                remember_skip(skips, path, "dropped_minor")
                log(f"제외(미성년 필터): {reason}")
                continue
            before = writer.stats["dropped_minor"]
            saved = writer.write(
                record, adult,
                check_texts=[record["name"], record["tagline"], " ".join(record["tags"])] + long_texts,
            )
            if not saved:
                if writer.stats["dropped_minor"] > before:
                    stats["dropped_minor_card"] += 1
                    remember_skip(skips, path, "dropped_minor")
                    log("제외(미성년 필터): 공통 규칙(common.minor_risk)")
                continue
            # 필터를 통과해 기록을 저장한 카드만 응답 원문을 보관한다
            save_raw(SOURCE, raw_name(path), resp.content, resp.url)

            done = writer.stats["adult"] + writer.stats["general"]
            if done % 20 == 0:
                elapsed = time.time() - started
                per_card = elapsed / max(stats["card_requests"], 1)
                remaining = len(queue) - position
                log("진행: {:d}/{:d}번째, 이번 실행 저장 {:d}건(성인 {:d}, 일반 {:d}), 필터 제외 {:d}건, 401·403 {:d}건, 남은 예상 시간 약 {:.1f}시간".format(int(position), len(queue), int(done), int(writer.stats["adult"]), int(writer.stats["general"]), int(stats["dropped_minor_card"]), int(stats["skipped_401_403"]), remaining * per_card / 3600.0))
        log("카드 처리를 마쳤습니다.")
    except StopCollection as exc:
        stats["stopped"] = str(exc)
        log(f"중단: {exc}")
        exit_code = 2
    except (Stop, KeyboardInterrupt) as exc:
        stats["stopped"] = str(exc) or "사용자가 중단했습니다."
        log("중단: {}".format(stats["stopped"]))
        exit_code = 130
    finally:
        stats["http_requests"] = session.request_count
        summary = writer.close(extra=stats)
        log(f"요약: {json.dumps(summary, ensure_ascii=False)}")
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
