#!/usr/bin/env python3
"""MangaDex 공식 API에서 "Boys' Love" 태그가 붙은 작품의 줄거리와 태그를 수집한다.

- 호출: GET https://api.mangadex.org/manga (인증 없음, 공식 문서 https://api.mangadex.org/docs/)
- 한 번에 100건까지 받을 수 있고, 시작 위치와 건수의 합이 10,000을 넘으면 요청이 거절된다.
  그래서 한 구간이 10,000건 이하가 될 때까지 원작 언어 → 연재 상태 → 수위 → 독자층 순서로 나눈다.
  (연도는 범위 조건이 없고 한 해씩만 지정할 수 있어서, 값이 비지 않는 항목으로 나눈다.)
- 표지 이미지는 요청하지 않는다(includes[] 를 쓰지 않는다). 이미지 주소도 기록에 넣지 않는다.
  줄거리 글 안에 끼워 넣은 그림(마크다운 그림, 이미지 파일 주소)도 기록에서는 지운다.
- 받은 응답 원문은 data/raw/mangadex/ 에 보관한다. 다시 실행하면 보관된 쪽은 요청하지 않고 읽어서 이어 간다.
- 수위가 erotica 또는 pornographic 인 작품은 data/adult/ 에, 나머지는 data/records/ 에 저장한다.

실행:
    python3 scripts/03_mangadex.py                   # 전체 수집 (중단된 뒤 다시 실행하면 이어서 진행)
    python3 scripts/03_mangadex.py --max-requests 3  # 시험: 요청 3건만 보내고 멈춤
    python3 scripts/03_mangadex.py --refresh         # 보관된 응답을 쓰지 않고 처음부터 다시 요청
"""

import argparse
import json
import re
import ssl
import subprocess
import sys
import time
import warnings

warnings.filterwarnings("ignore", message=".*OpenSSL.*")

import requests
from common import RAW, PoliteSession, RecordWriter, StopCollection, save_raw
from requests.adapters import BaseAdapter
from requests.structures import CaseInsensitiveDict

SOURCE = "mangadex"
API = "https://api.mangadex.org/manga"
BL_TAG = "5920b825-4181-4a17-beeb-9918b0ff7a30"  # "Boys' Love" 태그
RATINGS = ["safe", "suggestive", "erotica", "pornographic"]
ADULT_RATINGS = {"erotica", "pornographic"}
PAGE_SIZE = 100
WINDOW = 10000  # 시작 위치 + 건수의 한도

# 구간을 나누는 순서. 원작 언어는 아래 목록과 "그 밖의 언어"(other)로 나눈다.
LANGS = ["ja", "ko", "zh", "zh-hk", "en"]
SPLITS = [
    ("status", ["ongoing", "completed", "hiatus", "cancelled"]),
    ("rating", RATINGS),
    ("demographic", ["shounen", "shoujo", "josei", "seinen", "none"]),
]
ROOT_SLICE = {"lang": None, "status": None, "rating": None, "demographic": None}


class TestLimit(Exception):
    """시험 실행에서 정한 요청 수에 도달했을 때 발생한다."""


def log(msg):
    print(msg, flush=True)


class CurlAdapter(BaseAdapter):
    """시스템 curl로 요청을 보내는 전송 어댑터.

    MangaDex API는 TLS 1.2 접속을 거절한다(2026-12-13 확인). macOS 기본 Python 3.9는
    LibreSSL 2.8.3에 묶여 있어 TLS 1.3을 쓰지 못하므로, 그런 환경에서만 이 어댑터를 붙인다.
    요청 간격, 재시도, 중단 규칙은 PoliteSession이 그대로 맡고, User-Agent도 그대로 전달한다.
    """

    def send(self, request, stream=False, timeout=None, verify=True, cert=None, proxies=None):
        if request.method != "GET":
            raise requests.exceptions.InvalidSchema("CurlAdapter는 GET 요청만 보냅니다.")
        if isinstance(timeout, tuple):
            timeout = timeout[1] or timeout[0]
        cmd = ["curl", "--silent", "--show-error", "--globoff", "--compressed",
               "--dump-header", "-", "--max-time", str(int(timeout or 40))]
        for key, value in request.headers.items():
            if key.lower() in ("user-agent", "accept"):
                cmd += ["-H", f"{key}: {value}"]
        cmd.append(request.url)
        proc = subprocess.run(cmd, capture_output=True, check=False)
        if proc.returncode != 0:
            message = "curl 종료 코드 {:d}: {}".format(int(proc.returncode), proc.stderr.decode("utf-8", "replace").strip())
            if proc.returncode == 28:
                raise requests.exceptions.Timeout(message, request=request)
            raise requests.exceptions.ConnectionError(message, request=request)
        body = proc.stdout
        while True:  # 응답 머리글과 본문을 나눈다(1xx 응답이 앞에 붙으면 건너뛴다)
            head, _, body = body.partition(b"\r\n\r\n")
            lines = head.decode("iso-8859-1").split("\r\n")
            parts = lines[0].split(" ", 2)
            if len(parts) < 2 or not parts[1].isdigit():
                raise requests.exceptions.ConnectionError(f"curl 응답을 해석하지 못했습니다: {lines[0][:80]!r}", request=request)
            status = int(parts[1])
            if not 100 <= status < 200:
                break
        headers = CaseInsensitiveDict()
        for line in lines[1:]:
            key, _, value = line.partition(":")
            headers[key.strip()] = value.strip()
        headers.pop("content-encoding", None)  # curl이 이미 압축을 풀었다
        resp = requests.Response()
        resp.status_code = status
        resp.reason = parts[2] if len(parts) > 2 else ""
        resp.headers = headers
        resp._content = body
        resp._content_consumed = True
        resp.url = request.url
        resp.request = request
        return resp

    def close(self):
        pass


def page_text(markup):
    """HTML 오류 쪽에서 글만 뽑는다(로그에 남길 용도)."""
    body = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", markup)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body)).strip()


def slice_label(sl):
    parts = [sl[key] for key in ("lang", "status", "rating", "demographic") if sl[key]]
    return "_".join(parts) if parts else "all"


def slice_children(sl):
    """구간을 다음 기준으로 나눈 하위 구간 목록. 더 나눌 기준이 없으면 빈 목록."""
    if sl["lang"] is None:
        return [dict(sl, lang=value) for value in LANGS + ["other"]]
    for key, values in SPLITS:
        if sl[key] is None:
            return [dict(sl, **{key: value}) for value in values]
    return []


def slice_params(sl, offset):
    params = [("includedTags[]", BL_TAG)]
    params += [("contentRating[]", r) for r in ([sl["rating"]] if sl["rating"] else RATINGS)]
    if sl["lang"] == "other":
        params += [("excludedOriginalLanguage[]", lang) for lang in LANGS]
    elif sl["lang"]:
        params.append(("originalLanguage[]", sl["lang"]))
    if sl["status"]:
        params.append(("status[]", sl["status"]))
    if sl["demographic"]:
        params.append(("publicationDemographic[]", sl["demographic"]))
    # 등록일 오름차순: 수집 도중 새 작품이 등록되어도 앞쪽 순서가 밀리지 않는다.
    params += [("order[createdAt]", "asc"), ("limit", str(PAGE_SIZE)), ("offset", str(offset))]
    return params


_MD_IMAGE = re.compile(r"!\[[^\]]*\]\([^)]*\)")
_IMAGE_URL = re.compile(r"https?://[^\s)\]\"'<>]+\.(?:jpe?g|png|gif|webp|avif|bmp|svg)(?:\?[^\s)\]\"'<>]*)?", re.IGNORECASE)


def strip_images(text):
    """줄거리 글에 끼워 넣은 이미지(마크다운 그림, 이미지 파일 주소)를 지운다. 다른 글과 링크는 그대로 둔다."""
    if not isinstance(text, str):
        return text
    return _IMAGE_URL.sub("", _MD_IMAGE.sub("", text))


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


def as_dict(value):
    """값이 비어 있을 때 API가 {} 대신 [] 를 주는 경우가 있어 사전으로 맞춘다."""
    return value if isinstance(value, dict) else {}


def build_record(item):
    attrs = item.get("attributes") or {}
    title = as_dict(attrs.get("title"))
    alt_titles = [t for t in (attrs.get("altTitles") or []) if isinstance(t, dict)]
    raw_description = as_dict(attrs.get("description"))
    description = {lang: strip_images(text) for lang, text in raw_description.items()}
    tags = []
    for tag in attrs.get("tags") or []:
        name = as_dict((tag.get("attributes") or {}).get("name"))
        tags.append(name.get("en") or next(iter(name.values()), ""))
    record = {
        "source_id": item["id"],
        "url": "https://mangadex.org/title/{}".format(item["id"]),
        "age_rating": attrs.get("contentRating"),
        "title": title,
        "alt_titles": alt_titles,
        "description": description,
        "original_language": attrs.get("originalLanguage"),
        "status": attrs.get("status"),
        "year": attrs.get("year"),
        "publication_demographic": attrs.get("publicationDemographic"),
        "tags": tags,
    }
    # 미성년 관련 표시를 찾을 글: 제목(다른 제목 포함), 태그 이름, 줄거리(모든 언어)
    all_titles = list(title.values()) + [v for t in alt_titles for v in t.values()]
    check_texts = [
        " / ".join(v for v in all_titles if isinstance(v, str)),
        ", ".join(tags),
        "\n".join(v for v in raw_description.values() if isinstance(v, str)),
    ]
    return record, check_texts


class Collector:
    def __init__(self, max_requests=None, refresh=False):
        self.session = PoliteSession()  # 요청 간격은 기본값(2~5초)
        if not getattr(ssl, "HAS_TLSv1_3", False):
            log(f"알림: 이 Python의 TLS({ssl.OPENSSL_VERSION})는 1.3을 지원하지 않아 시스템 curl로 요청을 보냅니다.")
            self.session.session.mount("https://api.mangadex.org/", CurlAdapter())
        self.writer = RecordWriter(SOURCE)
        self.preexisting = set(self.writer.seen)  # 이전 실행에서 이미 저장된 기록
        self.seen_run = set()
        self.max_requests = max_requests
        self.refresh = refresh
        self.cached_pages = 0
        self.skipped_existing = 0
        self.dropped_by_rating = {}
        self.leaves = []  # (구간 이름, API 건수, 받은 고유 건수)
        self.split_notes = []
        self.api_total = None
        self.fetch_times = load_fetch_times()
        self.page_time = None  # 지금 처리하는 쪽을 받은 일시

    # --- 요청 ---------------------------------------------------------------
    def fetch(self, sl, offset):
        name = f"{slice_label(sl)}_o{int(offset):05d}.json"
        path = RAW / SOURCE / name
        if not self.refresh and path.exists():
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                if data.get("result") == "ok" and isinstance(data.get("data"), list):
                    self.cached_pages += 1
                    self.page_time = self.fetch_times.get(name)
                    return data
            except ValueError:
                pass  # 쓰다가 끊긴 파일이면 다시 받는다
        if self.max_requests is not None and self.session.request_count >= self.max_requests:
            raise TestLimit()
        for attempt in (1, 2, 3):
            resp = self.session.get(API, params=slice_params(sl, offset))
            if resp.status_code == 200:
                try:
                    data = resp.json()
                except ValueError:
                    data = None
                if data and data.get("result") == "ok" and isinstance(data.get("data"), list):
                    save_raw(SOURCE, name, resp.content, resp.url)
                    self.page_time = None  # 방금 받았으므로 저장 시각을 그대로 쓴다
                    return data
                log(f"  응답 본문을 해석하지 못했습니다({int(attempt):d}번째 시도): {resp.text[:200]}")
            elif resp.status_code == 403:
                # 문서상 429 뒤에도 요청을 계속하면 403으로 임시 차단된다. 우회하지 않고 멈춘다.
                raise StopCollection(f"HTTP 403 응답을 받았습니다(임시 차단으로 보임): {resp.url}")
            elif 400 <= resp.status_code < 500:
                try:
                    error = resp.json()
                except ValueError:
                    error = None
                if isinstance(error, dict) and error.get("result") == "error":
                    # API가 조건 자체를 거절한 경우: 다시 보내도 같으므로 바로 알린다.
                    raise RuntimeError(f"요청이 거절되었습니다(HTTP {int(resp.status_code):d}): {resp.url}\n{resp.text[:400]}")
                # API 형식이 아닌 HTML 오류 쪽이 가끔 온다(같은 요청을 다시 보내면 정상 응답). 기다렸다가 다시 보낸다.
                log(f"  HTTP {int(resp.status_code):d} 응답이 API 형식이 아닙니다({int(attempt):d}번째 시도, offset={int(offset):d}): {page_text(resp.text)[:300]}")
            else:
                log(f"  HTTP {int(resp.status_code):d} 응답({int(attempt):d}번째 시도), 잠시 기다립니다.")
            time.sleep(60 * attempt)
        raise StopCollection(f"오류 응답이 3회 반복되어 멈춥니다: {slice_label(sl)} offset={int(offset):d}")

    # --- 기록 ---------------------------------------------------------------
    def handle_items(self, items, leaf_ids):
        for item in items:
            sid = item["id"]
            leaf_ids.add(sid)
            if sid in self.preexisting and sid not in self.seen_run:
                self.seen_run.add(sid)
                self.skipped_existing += 1
                continue
            self.seen_run.add(sid)
            record, check_texts = build_record(item)
            if self.page_time:
                record["collected_at"] = self.page_time
            rating = record["age_rating"]
            dropped_before = self.writer.stats["dropped_minor"]
            self.writer.write(record, adult=rating in ADULT_RATINGS, check_texts=check_texts)
            if self.writer.stats["dropped_minor"] > dropped_before:
                self.dropped_by_rating[rating] = self.dropped_by_rating.get(rating, 0) + 1

    # --- 구간 처리 ------------------------------------------------------------
    def collect(self, sl):
        label = slice_label(sl)
        first = self.fetch(sl, 0)
        total = first.get("total", 0)
        if sl == ROOT_SLICE:
            self.api_total = total
            log(f"API 총건수: {int(total):d}건")
        if total > WINDOW:
            children = slice_children(sl)
            if not children:
                raise RuntimeError(f"구간 {label} 은(는) {int(total):d}건인데 더 나눌 기준이 없습니다.")
            log(f"[{label}] {int(total):d}건 → 한도({int(WINDOW):d}건)를 넘어 {len(children):d}개 구간으로 나눕니다.")
            child_sum = sum(self.collect(child) for child in children)
            if child_sum != total:
                note = f"구간 {label}: 전체 {int(total):d}건, 하위 구간 합계 {int(child_sum):d}건"
                self.split_notes.append(note)
                log("  주의: " + note)
            return total
        leaf_ids = set()
        self.handle_items(first["data"], leaf_ids)
        offset = PAGE_SIZE
        while offset < total:
            page = self.fetch(sl, offset)
            self.handle_items(page["data"], leaf_ids)
            total = page.get("total", total)
            offset += PAGE_SIZE
            if (offset // PAGE_SIZE) % 10 == 0:
                log(f"  [{label}] {int(min(offset, total)):d}/{int(total):d}건 (요청 {int(self.session.request_count):d}회, 보관분 {int(self.cached_pages):d}쪽)")
        self.leaves.append((label, total, len(leaf_ids)))
        log(f"[{label}] {int(total):d}건 중 {len(leaf_ids):d}건 받음")
        return total

    # --- 마무리 ---------------------------------------------------------------
    def finish(self, stopped=None):
        def count_lines(path):
            if not path.exists():
                return 0
            with open(path, encoding="utf-8") as f:
                return sum(1 for _ in f)

        extra = {
            "api_total": self.api_total,
            "unique_seen_this_run": len(self.seen_run),
            "skipped_existing": self.skipped_existing,
            "dropped_minor_by_rating": self.dropped_by_rating,
            "requests_sent": self.session.request_count,
            "cached_pages_used": self.cached_pages,
            "slices": [{"slice": l, "api_total": t, "unique_received": n} for l, t, n in self.leaves],
            "split_mismatch": self.split_notes,
            "general_lines_in_file": count_lines(self.writer.general_path),
            "adult_lines_in_file": count_lines(self.writer.adult_path),
            "stopped": stopped,
        }
        summary = self.writer.close(extra)
        log("")
        log("=== MangaDex 수집 요약 ===")
        log(f"API 총건수: {self.api_total}")
        log(f"이번 실행에서 확인한 고유 작품: {len(self.seen_run):d}건")
        log("  새로 저장: 일반 {:d}건, 성인 {:d}건".format(int(summary["general"]), int(summary["adult"])))
        log(f"  이전 실행에서 저장되어 건너뜀: {int(self.skipped_existing):d}건")
        log("  미성년 관련 표시로 제외: {:d}건 {}".format(int(summary["dropped_minor"]), json.dumps(self.dropped_by_rating, ensure_ascii=False)))
        log("  중복: {:d}건".format(int(summary["duplicate"])))
        log("파일에 저장된 줄 수: 일반 {:d}, 성인 {:d}".format(int(extra["general_lines_in_file"]), int(extra["adult_lines_in_file"])))
        log(f"보낸 요청: {int(self.session.request_count):d}회, 보관분에서 읽은 쪽: {int(self.cached_pages):d}")
        short = [(l, t, n) for l, t, n in self.leaves if t != n]
        if short:
            log(f"받은 건수가 API 건수와 다른 구간: {short}")
        if self.split_notes:
            log(f"나눈 구간의 합계가 맞지 않는 곳: {self.split_notes}")
        if stopped:
            log(f"중단 사유: {stopped}")


def main():
    parser = argparse.ArgumentParser(description="MangaDex Boys' Love 작품의 줄거리와 태그 수집")
    parser.add_argument("--max-requests", type=int, default=None, help="시험용: 이 횟수만큼만 요청하고 멈춘다")
    parser.add_argument("--refresh", action="store_true", help="보관된 응답을 쓰지 않고 다시 요청한다")
    args = parser.parse_args()

    collector = Collector(max_requests=args.max_requests, refresh=args.refresh)
    log(f"이미 저장된 기록: {len(collector.preexisting):d}건")
    stopped = None
    code = 0
    try:
        collector.collect(dict(ROOT_SLICE))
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
