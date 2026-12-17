"""공통 수집 모듈.

모든 수집 스크립트가 지키는 규칙을 한곳에 모아 둔다.
- 로그인 없이 공식 API와 공개 파일만 호출한다.
- 요청 사이에 2~5초 간격을 두고, 429/503 응답을 받으면 대기 시간을 늘린다.
- 글자와 메타데이터만 저장한다. 이미지와 영상은 저장하지 않는다.
- 모든 기록에 출처 주소, 수집 일시, 등급을 남긴다.
- 성인 등급 기록은 data/adult/ 에, 일반 등급 기록은 data/records/ 에 따로 저장한다.
- 미성년 관련 표시가 있는 항목은 저장하지 않는다.
"""

import hashlib
import json
import random
import re
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RAW = DATA / "raw"
RECORDS = DATA / "records"
ADULT = DATA / "adult"
LOGS = DATA / "logs"

# 개인 정보나 프로젝트 이름을 넣지 않은 일반적인 클라이언트 이름
USER_AGENT = "metadata-collector/0.1 (personal reference use; 2-5s between requests)"


class StopCollection(Exception):
    """차단 응답이 반복되어 그날의 수집을 멈춰야 할 때 발생한다."""


def now_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class PoliteSession:
    """요청 간격과 재시도 규칙을 지키는 세션."""

    def __init__(self, min_interval=2.0, max_interval=5.0, max_retries=5, max_consecutive_failures=5, timeout=40):
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": USER_AGENT})
        self.min_interval = min_interval
        self.max_interval = max_interval
        self.max_retries = max_retries
        self.max_consecutive_failures = max_consecutive_failures
        self.timeout = timeout
        self._last = 0.0
        self._consecutive_failures = 0
        self.request_count = 0

    def _wait(self):
        gap = random.uniform(self.min_interval, self.max_interval)
        elapsed = time.time() - self._last
        if elapsed < gap:
            time.sleep(gap - elapsed)

    def request(self, method, url, **kwargs):
        """성공하면 응답을 돌려주고, 차단이 반복되면 StopCollection을 일으킨다."""
        kwargs.setdefault("timeout", self.timeout)
        for attempt in range(1, self.max_retries + 1):
            self._wait()
            try:
                resp = self.session.request(method, url, **kwargs)
            except requests.RequestException as exc:
                self._last = time.time()
                self._consecutive_failures += 1
                self._check_stop("%s (%s)" % (url, exc.__class__.__name__))
                time.sleep(min(30 * attempt, 300))
                continue
            self._last = time.time()
            self.request_count += 1
            if resp.status_code in (429, 503):
                self._consecutive_failures += 1
                self._check_stop("%s (HTTP %s)" % (url, resp.status_code))
                retry_after = resp.headers.get("Retry-After", "")
                wait = int(retry_after) if retry_after.isdigit() and int(retry_after) > 0 else 30 * (2 ** (attempt - 1))
                time.sleep(min(wait, 600))
                continue
            self._consecutive_failures = 0
            return resp
        raise StopCollection("재시도 횟수를 넘겼습니다: %s" % url)

    def get(self, url, **kwargs):
        return self.request("GET", url, **kwargs)

    def post(self, url, **kwargs):
        return self.request("POST", url, **kwargs)

    def _check_stop(self, what):
        if self._consecutive_failures >= self.max_consecutive_failures:
            raise StopCollection("차단 또는 오류 응답이 %d회 연속되어 수집을 멈춥니다: %s" % (self._consecutive_failures, what))


def save_raw(source, name, content, url):
    """받은 응답 원문을 data/raw/<source>/ 에 그대로 보관하고, 출처와 수집 일시를 목록에 남긴다."""
    folder = RAW / source
    folder.mkdir(parents=True, exist_ok=True)
    if isinstance(content, str):
        content = content.encode("utf-8")
    path = folder / name
    path.write_bytes(content)
    line = {"file": name, "url": url, "fetched_at": now_iso(), "sha256": hashlib.sha256(content).hexdigest(), "bytes": len(content)}
    with open(folder / "_manifest.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(line, ensure_ascii=False) + "\n")
    return path


# --- 미성년 관련 항목을 걸러 내는 규칙 -------------------------------------------
# 등급과 관계없이 저장하지 않는 표시
_ALWAYS_DROP = re.compile(
    r"shota|lolicon|\bloli\b|under-?age|pedophil|paedophil"
    r"|ショタ|ロリ|쇼타|로리|正太|萝莉|蘿莉",
    re.IGNORECASE,
)
# 성인 등급 항목에 붙어 있으면 저장하지 않는 표시(학령기, 미성년 나이 표시)
_ADULT_DROP = re.compile(
    r"high ?school|middle ?school|junior high|elementary school|schoolboy|school life|\bteen(s|age|ager|agers)?\b|\bminors?\b"
    r"|高校|中学|小学生|未成年|学園|生徒|少年"
    r"|고등학생|고교생|중학생|초등학생|미성년|학원물|소년"
    r"|高中|初中|校园|校園",
    re.IGNORECASE,
)


def minor_risk(texts, adult):
    """저장하면 안 되는 항목이면 True. texts는 태그, 키워드, 줄거리 등의 문자열 목록."""
    joined = " \n ".join(t for t in texts if isinstance(t, str))
    if _ALWAYS_DROP.search(joined):
        return True
    if adult and _ADULT_DROP.search(joined):
        return True
    return False


class RecordWriter:
    """기록을 JSONL로 쌓는다. 성인 등급은 data/adult/, 일반 등급은 data/records/ 로 나뉜다."""

    def __init__(self, source):
        self.source = source
        for folder in (RECORDS, ADULT, LOGS):
            folder.mkdir(parents=True, exist_ok=True)
        self.general_path = RECORDS / ("%s.jsonl" % source)
        self.adult_path = ADULT / ("%s.jsonl" % source)
        self.seen = set()
        self.stats = {"general": 0, "adult": 0, "dropped_minor": 0, "duplicate": 0}
        for path in (self.general_path, self.adult_path):
            if path.exists():
                with open(path, encoding="utf-8") as f:
                    for line in f:
                        try:
                            self.seen.add(str(json.loads(line)["source_id"]))
                        except (ValueError, KeyError):
                            continue
        self.already = len(self.seen)

    def write(self, record, adult, check_texts=None):
        """record에는 source_id, url, age_rating이 들어 있어야 한다. 저장했으면 True."""
        sid = str(record["source_id"])
        if sid in self.seen:
            self.stats["duplicate"] += 1
            return False
        if check_texts is not None and minor_risk(check_texts, adult):
            self.stats["dropped_minor"] += 1
            self.seen.add(sid)
            return False
        record.setdefault("source", self.source)
        record.setdefault("collected_at", now_iso())
        record["adult"] = bool(adult)
        path = self.adult_path if adult else self.general_path
        with open(path, "a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
        self.seen.add(sid)
        self.stats["adult" if adult else "general"] += 1
        return True

    def close(self, extra=None):
        summary = {"source": self.source, "finished_at": now_iso(), "existing_before_run": self.already}
        summary.update(self.stats)
        if extra:
            summary.update(extra)
        with open(LOGS / ("%s.stats.jsonl" % self.source), "a", encoding="utf-8") as f:
            f.write(json.dumps(summary, ensure_ascii=False) + "\n")
        return summary
