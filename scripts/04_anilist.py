#!/usr/bin/env python3
"""AniList 공식 GraphQL API에서 "Boys' Love" 태그가 붙은 작품의 줄거리와 태그를 수집한다.

- 호출: POST https://graphql.anilist.co (인증 없음, 공식 문서 https://docs.anilist.co/)
- 한 쪽에 50건씩 받는다. 5,000번째 이후의 결과는 거절되므로(100쪽까지만 가능),
  유형(애니메이션, 만화) → 원산 국가 → 시작 연도 순서로 5,000건 이하가 될 때까지 구간을 나눈다.
  소설 형식(format=NOVEL)은 만화 유형 안에 들어 있고 형식이 비어 있는 작품도 있어서,
  형식 조건으로는 나누지 않고 기록의 format 값으로 구분한다.
- 시작일이 비어 있는 작품은 연도 조건에 걸리지 않으므로, 연도로 나눌 때 "시작일 없음" 구간을 따로 받는다.
- 구간을 나눈 곳은 수집이 끝난 뒤, 나누기 전 조건의 번호순 목록과 자리를 맞춰 보아 빠진 작품이 없는지 검증한다.
- pageInfo.total 과 lastPage 는 정확하지 않다고 공식 문서가 밝히고 있어 hasNextPage 만 쓴다.
- 현재 한도는 분당 30회다. 요청 간격은 PoliteSession 기본값(2~5초)을 쓴다.
- 표지와 배너 이미지는 질의에 넣지 않는다. 이미지 주소도 저장하지 않는다.
- 받은 응답 원문은 data/raw/anilist/ 에 보관한다. 다시 실행하면 보관된 쪽은 요청하지 않고 읽어서 이어 간다.
- isAdult 가 참인 작품은 data/adult/ 에, 나머지는 data/records/ 에 저장한다.

실행:
    python3 scripts/04_anilist.py                   # 전체 수집 (중단된 뒤 다시 실행하면 이어서 진행)
    python3 scripts/04_anilist.py --max-requests 3  # 시험: 요청 3건만 보내고 멈춤
    python3 scripts/04_anilist.py --refresh         # 보관된 응답을 쓰지 않고 처음부터 다시 요청
"""

import argparse
import html
import json
import re
import sys
import time
import warnings

warnings.filterwarnings("ignore", message=".*OpenSSL.*")

from common import RAW, PoliteSession, RecordWriter, StopCollection, save_raw

SOURCE = "anilist"
API = "https://graphql.anilist.co"
TAG = "Boys' Love"
PER_PAGE = 50
MAX_PAGE = 100  # 50건 × 100쪽 = 5,000건이 깊이 한도

COUNTRIES = ["JP", "KR", "CN", "TW"]
# 시작 연도로 나눌 때의 경계. [앞, 뒤) 구간이며 None은 열린 끝이다.
YEAR_EDGES = [1000, 2000, 2010, 2015, 2018, 2020, 2022, 2024]
# 시작일이 비어 있는 작품은 시작일 조건(startDate_greater, startDate_lesser)에 걸리지 않아 연도 구간에서 빠진다.
# 그래서 연도로 나눌 때 "시작일 없음" 구간을 따로 둔다. 시작일순으로 정렬하면 빈 시작일이 맨 앞에 모이므로
# (2026-12-13 확인, 오름차순과 내림차순 모두), 앞에서부터 받다가 시작일이 있는 작품이 나오면 멈춘다.
NO_DATE = "none"

# AniList의 태그 표기가 공통 규칙(common.minor_risk)의 낱말과 달라서 걸리지 않는 학령기·아동 표시.
# 같은 뜻의 낱말을 검사용 글에 함께 넘겨, 성인 등급에 이 태그가 붙은 작품이
# MangaDex의 "School Life" 태그와 같은 기준으로 저장에서 빠지게 한다. 저장하는 기록의 태그는 바꾸지 않는다.
TAG_ALIASES = {
    "School": "school life",
    "School Club": "school life",
    "Boarding School": "school life",
    "Primarily Child Cast": "minors",
}

QUERY = """
query ($page: Int, $perPage: Int, $type: MediaType, $tag: String, $country: CountryCode,
       $countryNotIn: [CountryCode], $startGreater: FuzzyDateInt, $startLesser: FuzzyDateInt,
       $isAdult: Boolean, $sort: [MediaSort]) {
  Page(page: $page, perPage: $perPage) {
    pageInfo { currentPage hasNextPage perPage }
    media(tag: $tag, type: $type, countryOfOrigin: $country, countryOfOrigin_not_in: $countryNotIn,
          startDate_greater: $startGreater, startDate_lesser: $startLesser, isAdult: $isAdult, sort: $sort) {
      id
      siteUrl
      isAdult
      type
      format
      status
      countryOfOrigin
      startDate { year month day }
      title { romaji english native }
      description(asHtml: false)
      genres
      tags { name rank isMediaSpoiler isGeneralSpoiler category }
      popularity
      averageScore
      favourites
    }
  }
}
"""

ROOTS = [
    {"type": "ANIME", "country": None, "years": None},
    {"type": "MANGA", "country": None, "years": None},
]


class TestLimit(Exception):
    """시험 실행에서 정한 요청 수에 도달했을 때 발생한다."""


def log(msg):
    print(msg, flush=True)


def to_plain(text):
    """AniList 줄거리에 섞인 HTML 태그와 문자 참조를 일반 글로 바꾼다."""
    if not text:
        return None
    text = re.sub(r"(?i)<br\s*/?>", "\n", text)
    text = re.sub(r"(?i)</p\s*>", "\n\n", text)
    text = re.sub(r"</?[a-zA-Z][^>]*>", "", text)
    text = html.unescape(text).replace("\r\n", "\n").replace("\xa0", " ")
    # 글 안에 끼워 넣은 그림(마크다운 그림, AniList의 img(...) 표기, 이미지 파일 주소)은 지운다.
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)|\bimg\d*%?\([^)]*\)", "", text)
    text = re.sub(r"(?i)https?://[^\s)\]\"'<>]+\.(?:jpe?g|png|gif|webp|avif|bmp|svg)(?:\?[^\s)\]\"'<>]*)?", "", text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() or None


def load_fetch_times():
    """보관된 응답 파일별 수집 일시(원문 목록의 마지막 기록)."""
    times = {}
    manifest = RAW / SOURCE / "_manifest.jsonl"
    if manifest.exists():
        with open(manifest, encoding="utf-8") as f:
            for line in f:
                try:
                    row = json.loads(line)
                    times[row["file"]] = row["fetched_at"]
                except (ValueError, KeyError):
                    continue
    return times


def slice_label(sl):
    parts = [sl["type"].lower()]
    if sl["country"]:
        parts.append(sl["country"])
    if sl["years"] == NO_DATE:
        parts.append("ynone")
    elif sl["years"]:
        lo, hi = sl["years"]
        parts.append("y{}-{}".format(lo if lo is not None else "", hi - 1 if hi is not None else ""))
    return "_".join(parts)


def start_value(media):
    """시작일을 API가 비교에 쓰는 YYYYMMDD 정수로 바꾼다. 비어 있으면 0."""
    date = media.get("startDate") or {}
    return (date.get("year") or 0) * 10000 + (date.get("month") or 0) * 100 + (date.get("day") or 0)


def slice_children(sl):
    """구간을 다음 기준으로 나눈 하위 구간 목록. 더 나눌 수 없으면 빈 목록."""
    if sl["country"] is None:
        return [dict(sl, country=c) for c in COUNTRIES + ["OTHER"]]
    if sl["years"] is None:
        edges = YEAR_EDGES + [None]
        return [dict(sl, years=NO_DATE)] + [dict(sl, years=(edges[i], edges[i + 1])) for i in range(len(edges) - 1)]
    if sl["years"] == NO_DATE:
        return []
    lo, hi = sl["years"]
    if lo is None:
        mid = hi - 10
    elif hi is None:
        mid = lo + 1
    elif hi - lo > 1:
        mid = (lo + hi) // 2
    else:
        return []
    return [dict(sl, years=(lo, mid)), dict(sl, years=(mid, hi))]


def is_under(leaf, parent):
    """leaf 구간이 parent 구간을 나눈 결과에 속하면 True."""
    if leaf["type"] != parent["type"]:
        return False
    if parent["country"] is not None and leaf["country"] != parent["country"]:
        return False
    if parent["years"] is not None:
        if leaf["years"] is None or leaf["years"] == NO_DATE or parent["years"] == NO_DATE:
            return False
        (plo, phi), (llo, lhi) = parent["years"], leaf["years"]
        if plo is not None and (llo is None or llo < plo):
            return False
        if phi is not None and (lhi is None or lhi > phi):
            return False
    return True


def slice_variables(sl, page, sort="ID"):
    variables = {"tag": TAG, "type": sl["type"], "sort": [sort], "page": page, "perPage": PER_PAGE}
    if sl["country"] == "OTHER":
        variables["countryNotIn"] = COUNTRIES
    elif sl["country"]:
        variables["country"] = sl["country"]
    if sl["years"] == NO_DATE:
        variables["sort"] = ["START_DATE", "ID"]  # 빈 시작일이 맨 앞에 온다
    elif sl["years"]:
        lo, hi = sl["years"]
        # 시작일은 YYYYMMDD 정수로 비교된다(모르는 월·일은 00).
        if lo is not None:
            variables["startGreater"] = lo * 10000 - 1
        if hi is not None:
            variables["startLesser"] = hi * 10000
    return variables


def category_of(media):
    if media.get("type") == "ANIME":
        return "애니메이션"
    if media.get("format") == "NOVEL":
        return "소설 형식"
    return "만화"


def build_record(media):
    title = media.get("title") or {}
    tags = []
    bl_rank = None
    for tag in media.get("tags") or []:
        tags.append({
            "name": tag.get("name"),
            "rank": tag.get("rank"),
            "spoiler": bool(tag.get("isMediaSpoiler") or tag.get("isGeneralSpoiler")),
            "category": tag.get("category"),
        })
        if tag.get("name") == TAG:
            bl_rank = tag.get("rank")
    description = to_plain(media.get("description"))
    adult = bool(media.get("isAdult"))
    record = {
        "source_id": media["id"],
        "url": media.get("siteUrl"),
        "age_rating": "adult" if adult else "general",
        "title": {"romaji": title.get("romaji"), "english": title.get("english"), "native": title.get("native")},
        "type": media.get("type"),
        "format": media.get("format"),
        "country_of_origin": media.get("countryOfOrigin"),
        "start_year": (media.get("startDate") or {}).get("year"),
        "status": media.get("status"),
        "description": description,
        "genres": media.get("genres") or [],
        "tags": tags,
        "bl_tag_rank": bl_rank,
        "popularity": media.get("popularity"),
        "average_score": media.get("averageScore"),
        "favourites": media.get("favourites"),
    }
    # 미성년 관련 표시를 찾을 글: 제목, 태그 이름(표기 보정 포함), 줄거리
    tag_names = [t["name"] for t in tags if t["name"]]
    aliases = sorted({TAG_ALIASES[name] for name in tag_names if name in TAG_ALIASES})
    check_texts = [
        " / ".join(v for v in record["title"].values() if v),
        ", ".join(tag_names + aliases),
        description or "",
    ]
    return record, adult, check_texts


class Collector:
    def __init__(self, max_requests=None, refresh=False):
        self.session = PoliteSession()  # 요청 간격은 기본값(2~5초) → 분당 30회 한도 안쪽
        self.writer = RecordWriter(SOURCE)
        self.preexisting = {str(s) for s in self.writer.seen}  # 이전 실행에서 이미 저장된 기록
        self.seen_run = set()
        self.max_requests = max_requests
        self.refresh = refresh
        self.cached_pages = 0
        self.skipped_existing = 0
        self.leaf_of = {}            # 작품 번호 → (받은 구간, 성인 표시)
        self.split_parents = []      # 나눈 구간(끝난 뒤 빠진 작품이 없는지 검증한다)
        self.by_category = {}        # 분류별 집계
        self.leaves = []             # (구간 이름, 받은 건수)
        self.verify_notes = []
        self.fetch_times = load_fetch_times()
        self.page_time = None  # 지금 처리하는 쪽을 받은 일시(보관분에서 읽었을 때)

    # --- 요청 ---------------------------------------------------------------
    def post(self, variables, name, use_cache=True):
        path = RAW / SOURCE / name
        if use_cache and not self.refresh and path.exists():
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                if isinstance(((data.get("data") or {}).get("Page") or {}).get("media"), list):
                    self.cached_pages += 1
                    self.page_time = self.fetch_times.get(name)
                    return data
            except ValueError:
                pass  # 쓰다가 끊긴 파일이면 다시 받는다
        if self.max_requests is not None and self.session.request_count >= self.max_requests:
            raise TestLimit()
        for attempt in (1, 2, 3):
            resp = self.session.post(API, json={"query": QUERY, "variables": variables},
                                     headers={"Accept": "application/json"})
            if resp.status_code == 200:
                try:
                    data = resp.json()
                except ValueError:
                    data = None
                if data and isinstance(((data.get("data") or {}).get("Page") or {}).get("media"), list):
                    shown = f"{API} (POST variables={json.dumps(variables, ensure_ascii=False, sort_keys=True)})"
                    save_raw(SOURCE, name, resp.content, shown)
                    self.page_time = None  # 방금 받았으므로 저장 시각을 그대로 쓴다
                    remaining = resp.headers.get("X-RateLimit-Remaining", "")
                    if remaining.isdigit() and int(remaining) <= 2:
                        log(f"  남은 요청 한도가 {remaining}회여서 20초 쉽니다.")
                        time.sleep(20)
                    return data
                log(f"  응답 본문을 해석하지 못했습니다({int(attempt):d}번째 시도): {resp.text[:200]}")
            elif resp.status_code == 403:
                raise StopCollection(f"HTTP 403 응답을 받았습니다(차단으로 보임): {resp.text[:200]}")
            elif 400 <= resp.status_code < 500:
                raise RuntimeError(f"질의가 거절되었습니다(HTTP {int(resp.status_code):d}): {resp.text[:400]}\n변수: {variables}")
            else:
                log(f"  HTTP {int(resp.status_code):d} 응답({int(attempt):d}번째 시도), 잠시 기다립니다.")
            time.sleep(60 * attempt)
        raise StopCollection(f"오류 응답이 3회 반복되어 멈춥니다: {name}")

    def fetch(self, sl, page):
        return self.post(slice_variables(sl, page), f"{slice_label(sl)}_p{int(page):03d}.json")["data"]["Page"]

    # --- 기록 ---------------------------------------------------------------
    def handle_items(self, media_list, sl):
        for media in media_list:
            sid = str(media["id"])
            self.leaf_of.setdefault(media["id"], (sl, bool(media.get("isAdult"))))
            first_time = sid not in self.seen_run
            self.seen_run.add(sid)
            cat = self.by_category.setdefault(category_of(media), {"확인": 0, "일반 저장": 0, "성인 저장": 0, "미성년 제외": 0, "이전 저장분": 0})
            if first_time:
                cat["확인"] += 1
            if sid in self.preexisting and first_time:
                self.skipped_existing += 1
                cat["이전 저장분"] += 1
                continue
            record, adult, check_texts = build_record(media)
            if self.page_time:
                record["collected_at"] = self.page_time
            dropped_before = self.writer.stats["dropped_minor"]
            saved = self.writer.write(record, adult=adult, check_texts=check_texts)
            if saved:
                cat["성인 저장" if adult else "일반 저장"] += 1
            elif self.writer.stats["dropped_minor"] > dropped_before:
                cat["미성년 제외"] += 1

    # --- 구간 처리 ------------------------------------------------------------
    def collect(self, sl):
        label = slice_label(sl)
        # 100쪽을 먼저 받아 본다. 100쪽이 차 있고 다음 쪽이 있으면 5,000건을 넘는 구간이다.
        no_date = sl["years"] == NO_DATE
        probe = self.fetch(sl, MAX_PAGE)
        if no_date:
            # 정렬만 바꾼 구간이라 100쪽은 늘 차 있다. 100쪽까지도 시작일이 없으면 이 방법으로는 다 받지 못한다.
            if probe["media"] and start_value(probe["media"][-1]) < 10000000:
                raise RuntimeError(f"구간 {label}: 시작일이 없는 작품이 5,000건에 이릅니다. 다른 기준으로 더 나눠야 합니다.")
        elif probe["media"] and probe["pageInfo"].get("hasNextPage"):
            children = slice_children(sl)
            if not children:
                raise RuntimeError(f"구간 {label} 은(는) 5,000건을 넘는데 더 나눌 기준이 없습니다.")
            log(f"[{label}] 5,000건을 넘어 {len(children):d}개 구간으로 나눕니다.")
            self.split_parents.append(sl)
            for child in children:
                self.collect(child)
            return
        before = len(self.leaf_of)
        received = 0
        page = 1
        while True:
            data = self.fetch(sl, page)
            items = data["media"]
            if no_date:
                items = [m for m in items if start_value(m) < 10000000]
            received += len(items)
            self.handle_items(items, sl)
            if not data["pageInfo"].get("hasNextPage") or not data["media"] or len(items) < len(data["media"]):
                break
            if page >= MAX_PAGE:
                raise RuntimeError(f"구간 {label} 이(가) 수집 도중 5,000건을 넘었습니다. 다시 실행해 주십시오.")
            page += 1
            if page % 10 == 0:
                log(f"  [{label}] {int(page):d}쪽째 (요청 {int(self.session.request_count):d}회, 보관분 {int(self.cached_pages):d}쪽)")
        self.leaves.append((label, received))
        log(f"[{label}] {int(received):d}건 받음 (새로 확인한 작품 {int(len(self.leaf_of) - before):d}건)")

    # --- 검증 ---------------------------------------------------------------
    def verify(self, parent):
        """나눈 구간에서 빠진 작품이 없는지 확인한다.

        나누기 전의 조건으로 번호순 목록의 깊은 쪽을 받아, 하위 구간에서 모은 번호를 정렬했을 때의 같은 자리와
        일치하는지 본다. 앞에서 한 건이라도 빠졌다면 그 뒤의 자리가 모두 밀리므로, 오름차순과 내림차순의
        마지막 쪽(최대 100쪽)만 보면 된다. 이 방법으로 볼 수 있는 범위가 10,000건이어서,
        값이 비지 않는 성인 표시(isAdult)로 둘로 나누어 확인한다.
        """
        for adult in (False, True):
            ids = sorted(i for i, (leaf, flag) in self.leaf_of.items() if flag == adult and is_under(leaf, parent))
            count = len(ids)
            group = "{} {} {:d}건".format(slice_label(parent), "성인" if adult else "일반", int(count))
            if count >= 2 * PER_PAGE * MAX_PAGE:
                note = f"{group}: 확인할 수 있는 범위(10,000건)를 넘어 번호순 앞 5,000건과 뒤 5,000건만 확인합니다."
                self.verify_notes.append(note)
                log("검증: " + note)
            checks = [("ID", ids)]
            if count > PER_PAGE * MAX_PAGE:
                checks.append(("ID_DESC", ids[::-1]))
            for sort, ordered in checks:
                page = max(1, min(MAX_PAGE, (count + PER_PAGE - 1) // PER_PAGE))
                expected = ordered[(page - 1) * PER_PAGE: page * PER_PAGE]
                variables = slice_variables(parent, page, sort)
                variables["isAdult"] = adult
                name = "verify_{}_{}_{}_p{:03d}.json".format(slice_label(parent), "adult" if adult else "general", sort.lower(), int(page))
                data = self.post(variables, name, use_cache=False)["data"]["Page"]
                got = [m["id"] for m in data["media"]]
                has_next = bool(data["pageInfo"].get("hasNextPage"))
                if got == expected and (page == MAX_PAGE or not has_next):
                    note = f"{group}, {sort} {int(page):d}쪽: 수집분과 일치"
                else:
                    missing = [i for i in got if i not in self.leaf_of]
                    note = f"{group}, {sort} {int(page):d}쪽: 불일치 (수집분에 없는 번호 {missing}, 다음 쪽 있음={has_next})"
                self.verify_notes.append(note)
                log("검증: " + note)

    # --- 마무리 ---------------------------------------------------------------
    def finish(self, stopped=None):
        def count_lines(path):
            if not path.exists():
                return 0
            with open(path, encoding="utf-8") as f:
                return sum(1 for _ in f)

        unique_by_type = {}
        for leaf, _ in self.leaf_of.values():
            unique_by_type[leaf["type"]] = unique_by_type.get(leaf["type"], 0) + 1
        extra = {
            "unique_seen_this_run": len(self.seen_run),
            "unique_by_type": unique_by_type,
            "by_category": self.by_category,
            "skipped_existing": self.skipped_existing,
            "requests_sent": self.session.request_count,
            "cached_pages_used": self.cached_pages,
            "slices": [{"slice": l, "received": n} for l, n in self.leaves],
            "verify": self.verify_notes,
            "general_lines_in_file": count_lines(self.writer.general_path),
            "adult_lines_in_file": count_lines(self.writer.adult_path),
            "stopped": stopped,
        }
        summary = self.writer.close(extra)
        log("")
        log("=== AniList 수집 요약 ===")
        log("이번 실행에서 확인한 고유 작품: {:d}건 {}".format(len(self.seen_run), json.dumps(extra["unique_by_type"], ensure_ascii=False)))
        for name, cat in self.by_category.items():
            log(f"  {name}: {json.dumps(cat, ensure_ascii=False)}")
        log("  새로 저장: 일반 {:d}건, 성인 {:d}건".format(int(summary["general"]), int(summary["adult"])))
        log(f"  이전 실행에서 저장되어 건너뜀: {int(self.skipped_existing):d}건")
        log("  미성년 관련 표시로 제외: {:d}건".format(int(summary["dropped_minor"])))
        log("  중복: {:d}건".format(int(summary["duplicate"])))
        log("파일에 저장된 줄 수: 일반 {:d}, 성인 {:d}".format(int(extra["general_lines_in_file"]), int(extra["adult_lines_in_file"])))
        log(f"보낸 요청: {int(self.session.request_count):d}회, 보관분에서 읽은 쪽: {int(self.cached_pages):d}")
        for note in self.verify_notes:
            log("검증: " + note)
        if stopped:
            log(f"중단 사유: {stopped}")


def main():
    parser = argparse.ArgumentParser(description="AniList Boys' Love 작품의 줄거리와 태그 수집")
    parser.add_argument("--max-requests", type=int, default=None, help="시험용: 이 횟수만큼만 요청하고 멈춘다")
    parser.add_argument("--refresh", action="store_true", help="보관된 응답을 쓰지 않고 다시 요청한다")
    args = parser.parse_args()

    collector = Collector(max_requests=args.max_requests, refresh=args.refresh)
    log(f"이미 저장된 기록: {len(collector.preexisting):d}건")
    stopped = None
    code = 0
    try:
        for root in ROOTS:
            collector.collect(dict(root))
        for parent in collector.split_parents:
            collector.verify(parent)
    except TestLimit:
        stopped = f"시험 실행: 요청 {int(args.max_requests):d}회에서 멈춤"
    except StopCollection as exc:
        stopped = f"StopCollection: {exc}"
        code = 2
    except KeyboardInterrupt:
        stopped = "사용자가 중단함"
        code = 130
    except Exception as exc:  # 요약을 남긴 뒤 오류를 그대로 알린다
        stopped = f"오류: {exc}"
        collector.finish(stopped)
        raise
    collector.finish(stopped)
    sys.exit(code)


if __name__ == "__main__":
    main()
