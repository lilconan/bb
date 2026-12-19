#!/usr/bin/env python3
"""2단계: Reddit 아카이브(Arctic Shift)에서 BL·남남 로맨스 토론 글을 수집한다.

독자가 어떤 전개를 왜 좋아하는지에 관한 글(추천 요청, 감상, 트로프 토론)을 얻는 것이 목적이다.

하는 일
1. 후보 서브레딧마다 최신 글 100건을 받아, 글이 있는지와 글 중심인지(본문 글이 있는 글의 비율)를 확인한다.
   글이 한 건도 없으면 '없음'으로, 본문 글이 있는 글이 절반에 못 미치면 '이미지·링크 중심'으로 보고 제외한다.
   (삭제된 글은 비율을 셀 때 뺀다.)
2. 통과한 서브레딧을 최신 글부터 과거 방향으로 받는다(sort=desc, before=시각, limit=auto).
   limit=auto는 API 설명서에 있는 값으로, 서버가 여유에 따라 한 번에 100~1,000건을 돌려준다.
   limit=100으로 나눠 받을 때보다 요청 수가 3~4분의 1로 줄어든다.
3. 본문 글이 있는 글만 저장한다. 서브레딧마다 최대 15,000건, 전체 최대 40,000건.

지키는 규칙
- 키 없이 공개 API만 호출하고, 요청은 한 번에 하나씩, 5~10초 간격으로 보낸다.
- 오류 응답("Timeout. Maybe slow down a bit")을 받으면 20초, 40초, 80초… 기다렸다가 같은 요청을 다시 보내고,
  그 뒤 한동안은 요청 간격도 10~20초로 늘린다. 이 오류는 1초 안에 돌아오는 거절 응답이며,
  2026-12-13에는 요청 세 건 가운데 한 건꼴로 받았다(요청 간격이나 limit 값과 관계없이).
  오류가 여섯 번 이어지면(StopCollection) 우회하지 않고 그 자리에서 멈춘다.
- 작성자 이름은 받지도 저장하지도 않는다. 요청할 때 fields로 필요한 항목만 지정하고,
  혹시 응답에 작성자 항목이 있으면 보관하기 전에 지운다. 글 안의 "u/이름" 표기도 가린다.
- 이미지는 받지 않는다. 글 주소는 글 ID로 만들고, 본문 글 안의 이미지 주소는 기록에서 지운다.
- 댓글은 받지 않는다.
- 성인 표시(over_18)가 붙은 글은 adult=True로 data/adult/ 에 저장한다.
- 미성년 관련 표시에 걸린 글은 기록에도, 원문 보관에도 남기지 않는다(글 ID와 걸린 낱말만 남긴다).

다시 실행하면 저장해 둔 진행 상태(data/logs/reddit_arctic.state.json)에서 이어서 진행한다.

사용법
  python3 scripts/06_reddit_arctic.py                 # 전체 수집(이어서 진행)
  python3 scripts/06_reddit_arctic.py --max-pages 2   # 서브레딧마다 요청 2건만 보내는 시험
  python3 scripts/06_reddit_arctic.py --check-only    # 후보 서브레딧 확인만 한다
  python3 scripts/06_reddit_arctic.py --only MM_RomanceBooks
"""

import argparse
import json
import os
import re
import sys
import time
from datetime import datetime, timezone

import common
from common import (
    ADULT,
    LOGS,
    RECORDS,
    PoliteSession,
    RecordWriter,
    StopCollection,
    now_iso,
    save_raw,
)

SOURCE = "reddit_arctic"
BASE = "https://arctic-shift.photon-reddit.com"
# 작성자 항목(author, author_fullname, author_flair_text)과 주소 항목(url)은 요청하지 않는다.
FIELDS = "id,created_utc,subreddit,title,selftext,score,num_comments,over_18,link_flair_text"
PAGE_LIMIT = "auto"               # 서버가 여유에 따라 100~1,000건을 돌려준다
CHECK_LIMIT = 100                 # 후보 확인에는 최신 글 100건만 본다
PER_SUB_MAX = 15000
TOTAL_MAX = 40000
MIN_TEXT_RATIO = 0.5              # 본문 글이 있는 글이 이 비율에 못 미치면 이미지·링크 중심으로 본다
START_OFFSET = 2 * 24 * 3600      # 올라온 지 이틀이 안 된 글은 점수와 댓글 수가 아직 반영되지 않아서 받지 않는다

# 후보 서브레딧(앞에서부터 차례로 받는다). 실제로 있는지와 글 중심인지는 실행할 때 확인한다.
CANDIDATES = [
    "MM_RomanceBooks",   # 남남 로맨스 소설: 추천 요청, 감상, 트로프 토론 (반드시 포함)
    "DanmeiNovels",      # 단메이·BL 웹소설
    "BLdrama",           # 2026-12-13 확인: 보관된 글이 11건뿐인 아주 작은 곳(한도에 밀리지 않게 앞에 둔다)
    "boyslove",          # BL 드라마·작품 전반
    "ThaiBL",            # 태국 BL 드라마
    "BLManhwaTalks",     # BL 만화·웹툰 추천과 토론
    "BL_Love",           # BL 전반
    "MM_Romance",        # 남남 로맨스
    "BoysLoveAnime",     # BL 애니메이션·만화(전체가 성인 표시, 팬아트가 많다고 소개되어 있음)
]

STATE_PATH = LOGS / "reddit_arctic.state.json"
SKIPPED_PATH = LOGS / "reddit_arctic.skipped.jsonl"

_REMOVED = {"[removed]", "[deleted]", "[ removed by reddit ]", "[removed by reddit]"}
_USER_URL = re.compile(r"(reddit\.com/(?:u|user)/)[A-Za-z0-9_-]+", re.IGNORECASE)
_MENTION = re.compile(r"(?<![A-Za-z0-9_])/?u/[A-Za-z0-9_-]{3,20}")
_IMAGE_MD = re.compile(r"!\[[^\]]*\]\([^)]*\)")   # 글 안에 넣은 이미지: ![img](...), ![gif](...)
_IMAGE_URL = re.compile(
    # 이미지를 올리는 곳의 주소(이미지 묶음 주소 포함)
    r"https?://(?:(?:preview|i|external-preview)\.redd\.it|i\.reddituploads\.com|(?:[a-z0-9-]+\.)?imgur\.com"
    r"|(?:www\.)?reddit\.com/(?:gallery|media)|[a-z0-9.-]*giphy\.com|[a-z0-9.-]*tenor\.com|pbs\.twimg\.com"
    r"|i\.pinimg\.com|[a-z0-9.-]*media\.tumblr\.com|(?:i\.)?ibb\.co|(?:i\.)?postimg\.cc|(?:i\.)?gyazo\.com|prnt\.sc)"
    r"(?:[/?][^\s)\]]*)?"
    # 이미지 파일로 끝나는 주소
    r"|https?://[^\s)\]]+\.(?:jpe?g|png|gif|webp|bmp)(?:\?[^\s)\]]*)?",
    re.IGNORECASE,
)
IMAGE_MARK = "[이미지]"
USER_MARK = "u/[사용자]"


def mask_users(text):
    """글 안의 사용자 이름 표기를 가린다."""
    if not isinstance(text, str):
        return text
    text = _USER_URL.sub(lambda m: m.group(1) + "[사용자]", text)
    return _MENTION.sub(USER_MARK, text)


def clean_body(text):
    """기록에 넣을 본문 글: 사용자 이름 표기를 가리고 이미지 주소를 지운다."""
    text = mask_users(text or "")
    text = _IMAGE_MD.sub(IMAGE_MARK, text)
    text = _IMAGE_URL.sub(IMAGE_MARK, text)
    return text.strip()


def is_removed(selftext):
    return (selftext or "").strip().lower() in _REMOVED


def has_text(body):
    """이미지 표시와 빈칸을 빼고도 글이 남는지."""
    return bool(body.replace(IMAGE_MARK, "").strip())


def matched_term(texts, adult):
    """미성년 필터에 걸린 낱말(오탐 확인용). 글의 내용은 남기지 않는다."""
    joined = " \n ".join(t for t in texts if isinstance(t, str))
    for name in (("_ALWAYS_DROP", "_ADULT_DROP") if adult else ("_ALWAYS_DROP",)):
        pattern = getattr(common, name, None)
        m = pattern.search(joined) if pattern is not None else None
        if m:
            return m.group(0).lower()
    return None


def post_texts(post):
    return [post.get("title") or "", post.get("selftext") or "", post.get("link_flair_text") or ""]


def iso(ts):
    return datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Arctic:
    """요청을 한 번에 하나씩 보내고, 오류 응답을 받으면 기다렸다가 다시 보낸다."""

    LEVELS = ((5.0, 10.0), (10.0, 20.0), (20.0, 40.0))   # 요청 간격(초). 오류를 받으면 한 단계 늘리고, 5건을 잘 받으면 한 단계 줄인다
    RETRY_WAITS = (20, 40, 80, 160, 300)                 # 같은 요청을 다시 보내기 전에 기다리는 시간(초)
    CALM_AFTER = 5

    def __init__(self):
        self.session = PoliteSession(min_interval=self.LEVELS[0][0], max_interval=self.LEVELS[0][1])
        self.level = 0
        self.ok_streak = 0
        self.error_responses = 0
        self.rate_limited = 0

    def _set_level(self, level, why):
        level = max(0, min(level, len(self.LEVELS) - 1))
        if level != self.level:
            self.level = level
            self.session.min_interval, self.session.max_interval = self.LEVELS[level]
            print(f"  ! {why}: 요청 간격을 {self.session.min_interval:.0f}~{self.session.max_interval:.0f}초로 바꿉니다.", flush=True)

    def get(self, path, params):
        """(응답 JSON, 응답 객체)를 돌려준다."""
        failures = 0
        while True:
            before = self.session.request_count
            resp = self.session.get(BASE + path, params=params)
            if self.session.request_count - before > 1:
                self.rate_limited += 1
                self._set_level(self.level + 1, "429/503 응답을 받음")
            try:
                data = resp.json()
            except ValueError:
                data = None
            if resp.status_code == 200 and isinstance(data, dict) and isinstance(data.get("data"), list):
                self.ok_streak += 1
                if self.ok_streak >= self.CALM_AFTER and self.level > 0:
                    self.ok_streak = 0
                    self._set_level(self.level - 1, f"오류 없이 {int(self.CALM_AFTER):d}건을 받음")
                return data, resp
            failures += 1
            self.error_responses += 1
            self.ok_streak = 0
            message = data.get("error") if isinstance(data, dict) else resp.text[:120]
            print(f"  ! 오류 응답(HTTP {resp.status_code}): {message}", flush=True)
            if resp.status_code in (401, 403):
                raise StopCollection(f"접근이 거부되어 멈춥니다(HTTP {resp.status_code}): {resp.url}")
            if failures > len(self.RETRY_WAITS):
                raise StopCollection(f"오류 응답이 {int(failures):d}회 이어져 멈춥니다: {resp.url}")
            self._set_level(self.level + 1, "오류 응답을 받음")
            wait = self.RETRY_WAITS[failures - 1]
            print(f"    {int(wait):d}초 기다렸다가 다시 보냅니다({int(failures):d}번째 재시도).", flush=True)
            time.sleep(wait)

    def search_posts(self, subreddit, before, limit=PAGE_LIMIT):
        params = {"subreddit": subreddit, "limit": str(limit), "sort": "desc", "before": str(before), "fields": FIELDS}
        data, resp = self.get("/api/posts/search", params)
        posts = data["data"]
        posts.sort(key=lambda p: -int(p.get("created_utc") or 0))
        return posts, resp


def log_skipped(row):
    row["at"] = now_iso()
    with open(SKIPPED_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def archive_page(name, posts, resp):
    """응답 원문을 보관한다. 작성자 항목, 글 안의 사용자 이름, 미성년 필터에 걸린 글은 보관하기 전에 뺀다.

    뺄 것이 없으면 받은 응답을 그대로 보관한다. 걸린 글의 ID 집합을 돌려준다.
    """
    flagged = set()
    kept = []
    changed = False
    for post in posts:
        if common.minor_risk(post_texts(post), bool(post.get("over_18"))):
            flagged.add(post.get("id"))
            changed = True
            continue
        clean = {}
        for key, value in post.items():
            if key.startswith("author"):
                changed = True
                continue
            if key in ("title", "selftext"):
                masked = mask_users(value)
                changed = changed or masked != value
                value = masked
            clean[key] = value
        kept.append(clean)
    content = json.dumps({"data": kept}, ensure_ascii=False) if changed else resp.content
    save_raw(SOURCE, name, content, resp.url)
    return flagged


def load_state():
    if STATE_PATH.exists():
        return json.loads(STATE_PATH.read_text(encoding="utf-8"))
    return {"subreddits": {}}


def save_state(state):
    state["updated_at"] = now_iso()
    tmp = STATE_PATH.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, STATE_PATH)


def scan_records():
    """이미 저장한 기록을 서브레딧별로 세고, 가장 오래된 글의 시각을 구한다."""
    found = {}
    for path in (RECORDS / (f"{SOURCE}.jsonl"), ADULT / (f"{SOURCE}.jsonl")):
        if not path.exists():
            continue
        with open(path, encoding="utf-8") as f:
            for line in f:
                try:
                    row = json.loads(line)
                    name, ts = row["subreddit"], int(row["created_utc"])
                except (ValueError, KeyError, TypeError):
                    continue
                entry = found.setdefault(name, {"saved": 0, "min_ts": ts})
                entry["saved"] += 1
                entry["min_ts"] = min(entry["min_ts"], ts)
    return found


def new_sub_state():
    return {"status": None, "cursor": None, "boundary_ids": [], "pages": 0, "fetched": 0, "saved": 0,
            "general": 0, "adult": 0, "removed": 0, "no_body": 0, "dropped_minor": 0, "duplicate": 0}


def check_candidate(api, name, st, start_before):
    """최신 글 100건으로 글이 있는지, 글 중심인지 확인한다."""
    posts, resp = api.search_posts(name, start_before, CHECK_LIMIT)
    archive_page(f"check_{name}.json", posts, resp)
    if not posts:
        st["status"] = "missing"
        print(f"  {name:<18} 보관된 글이 없습니다(없는 서브레딧이거나 이름이 다름).", flush=True)
        return
    removed = sum(1 for p in posts if is_removed(p.get("selftext")))
    with_text = sum(1 for p in posts if not is_removed(p.get("selftext")) and has_text(clean_body(p.get("selftext"))))
    no_body = len(posts) - removed - with_text
    ratio = with_text / max(with_text + no_body, 1)
    st["sample"] = {"posts": len(posts), "with_text": with_text, "no_body": no_body, "removed": removed,
                    "adult": sum(1 for p in posts if p.get("over_18")), "text_ratio": round(ratio, 3)}
    # 구독자 수를 알려 주는 /api/subreddits/search 는 시간 초과 응답이 잦아서 부르지 않는다.
    st["status"] = "collecting" if ratio >= MIN_TEXT_RATIO else "excluded_image"
    print("  {:<18} 최신 {:d}건 가운데 본문 글 있음 {:d}, 본문 없음 {:d}, 삭제됨 {:d} → 글 비율 {:.0f}% → {}".format(name, len(posts), int(with_text), int(no_body), int(removed), ratio * 100, "수집" if st["status"] == "collecting" else "제외(이미지·링크 중심)"), flush=True)


def collect(api, writer, state, name, st, limits, start_before):
    """서브레딧 하나를 최신 글부터 과거 방향으로 받는다. 멈춘 이유를 돌려준다."""
    def total_saved():
        return writer.already + writer.stats["general"] + writer.stats["adult"]

    pages_this_run = 0
    while True:
        if st["saved"] >= limits["per_sub"]:
            st["status"] = "cap"
            return "서브레딧 한도({:d}건)에 도달".format(int(limits["per_sub"]))
        if total_saved() >= limits["total"]:
            return "전체 한도({:d}건)에 도달".format(int(limits["total"]))
        if limits["max_pages"] and pages_this_run >= limits["max_pages"]:
            return f"시험 실행: 요청 {int(pages_this_run):d}건에서 멈춤"

        before = st["cursor"] or start_before
        boundary = set(st["boundary_ids"])
        posts, resp = api.search_posts(name, before)
        flagged = archive_page(f"{name}_before_{int(before):d}.json", posts, resp)
        pages_this_run += 1
        st["pages"] += 1

        page = {"new": 0, "saved": 0, "removed": 0, "no_body": 0, "dropped_minor": 0, "duplicate": 0}
        examined = set()     # 이번 쪽에서 살펴본 글의 ID
        cap_hit_at = None    # 한도 때문에 살펴보지 못한 첫 글의 시각
        for post in posts:
            pid = post.get("id")
            ts = int(post.get("created_utc") or 0)
            if not pid or pid in boundary:
                continue
            if st["saved"] >= limits["per_sub"] or total_saved() >= limits["total"]:
                cap_hit_at = ts
                break
            examined.add(pid)
            page["new"] += 1
            st["fetched"] += 1
            title = post.get("title") or ""
            raw_body = post.get("selftext") or ""
            flair = post.get("link_flair_text") or ""
            adult = bool(post.get("over_18"))
            url = "https://www.reddit.com/r/{}/comments/{}/".format(post.get("subreddit") or name, pid)
            if is_removed(raw_body):
                page["removed"] += 1
                continue
            body = clean_body(raw_body)
            if not has_text(body):
                page["no_body"] += 1
                continue
            check_texts = [title, raw_body, flair]
            if pid in flagged:
                # 미성년 필터에 걸린 글: 기록하지 않고, 글 ID와 걸린 낱말만 남긴다.
                writer.write({"source_id": pid, "url": url, "age_rating": "adult" if adult else "general"},
                             adult=adult, check_texts=check_texts)
                log_skipped({"source_id": pid, "subreddit": name, "reason": "미성년 필터",
                             "matched": matched_term(check_texts, adult), "adult": adult})
                page["dropped_minor"] += 1
                continue
            record = {
                "source_id": pid,
                "url": url,
                "subreddit": post.get("subreddit") or name,
                "title": mask_users(title),
                "selftext": body,
                "flair": flair or None,
                "created_utc": ts,
                "created_at": iso(ts),
                "score": post.get("score"),
                "num_comments": post.get("num_comments"),
                "age_rating": "adult" if adult else "general",
                "lang": "en",
            }
            if writer.write(record, adult=adult, check_texts=check_texts):
                page["saved"] += 1
                st["saved"] += 1
                st["adult" if adult else "general"] += 1
            else:
                page["duplicate"] += 1
        for key in ("removed", "no_body", "dropped_minor", "duplicate"):
            st[key] += page[key]

        # 다음 요청의 기준 시각을 정한다. before가 그 시각을 포함하는지와 관계없이 빠지는 글이 없도록,
        # 기준 시각을 1초 겹치게 잡고 겹치는 글의 ID를 기억해 둔다.
        all_ts = [int(p.get("created_utc") or 0) for p in posts if p.get("id")]
        if cap_hit_at is not None:
            # 한도에 걸려 쪽 중간에서 멈춘 경우: 살펴보지 못한 첫 글부터 다시 받을 수 있게 해 둔다.
            done_ids = examined | boundary
            st["cursor"] = cap_hit_at + 1
            st["boundary_ids"] = [p.get("id") for p in posts
                                  if p.get("id") in done_ids and int(p.get("created_utc") or 0) <= cap_hit_at + 1]
        elif page["new"] == 0:
            if len(posts) >= 100:
                # 같은 시각에 글이 100건 넘게 몰려 있어서 진행되지 않는 경우: 기준 시각을 1초 앞으로 옮긴다.
                st["cursor"] = min(all_ts)
                st["boundary_ids"] = []
            else:
                st["status"] = "done"
                save_state(state)
                return "가장 오래된 글까지 받음"
        else:
            min_ts = min(all_ts)
            st["cursor"] = min_ts + 1
            st["boundary_ids"] = [p.get("id") for p in posts if int(p.get("created_utc") or 0) <= min_ts + 1]
        if all_ts:
            st["oldest_seen"] = iso(min(all_ts))
        save_state(state)
        print("[{}] {:d}번째 요청: 새 글 {:d} (저장 {:d}, 삭제됨 {:d}, 본문 없음 {:d}, 필터 {:d}, 중복 {:d}) | 누적 저장 {:d} | {}까지".format(name, int(st["pages"]), int(page["new"]), int(page["saved"]), int(page["removed"]), int(page["no_body"]), int(page["dropped_minor"]), int(page["duplicate"]), int(st["saved"]), st.get("oldest_seen", "-")[:10]), flush=True)


def main():
    parser = argparse.ArgumentParser(description="Arctic Shift에서 BL·남남 로맨스 토론 글을 수집한다.")
    parser.add_argument("--only", action="append", default=[], metavar="서브레딧", help="이 서브레딧만 받는다(여러 번 쓸 수 있다)")
    parser.add_argument("--check-only", action="store_true", help="후보 서브레딧 확인만 하고 끝낸다")
    parser.add_argument("--max-pages", type=int, default=0, help="서브레딧마다 이번 실행에서 보낼 요청 수(시험용, 0이면 제한 없음)")
    parser.add_argument("--per-sub-max", type=int, default=PER_SUB_MAX, help="서브레딧마다 저장할 최대 건수")
    parser.add_argument("--total-max", type=int, default=TOTAL_MAX, help="전체 저장 최대 건수")
    args = parser.parse_args()
    if args.per_sub_max > PER_SUB_MAX or args.total_max > TOTAL_MAX:
        parser.error(f"한도는 서브레딧마다 {int(PER_SUB_MAX):d}건, 전체 {int(TOTAL_MAX):d}건보다 크게 줄 수 없습니다.")

    names = args.only or CANDIDATES
    limits = {"per_sub": args.per_sub_max, "total": args.total_max, "max_pages": args.max_pages}
    LOGS.mkdir(parents=True, exist_ok=True)
    api = Arctic()
    writer = RecordWriter(SOURCE)
    state = load_state()
    start_before = int(time.time()) - START_OFFSET

    # 이미 저장한 기록과 진행 상태를 맞춘다(기록 파일이 기준이다).
    existing = scan_records()
    for name in names:
        st = state["subreddits"].setdefault(name, new_sub_state())
        if name in existing:
            st["saved"] = existing[name]["saved"]
            if st["cursor"] is None:
                st["cursor"] = existing[name]["min_ts"] + 1
                st["status"] = st["status"] or "collecting"

    stopped = None
    reasons = {}
    try:
        print("후보 서브레딧을 확인합니다.")
        for name in names:
            st = state["subreddits"][name]
            if st["status"] is None:
                check_candidate(api, name, st, start_before)
                save_state(state)
            else:
                print("  {:<18} 이미 확인함: {} (저장 {:d}건)".format(name, st["status"], int(st["saved"])), flush=True)
        if not args.check_only:
            for name in names:
                st = state["subreddits"][name]
                if st["status"] == "cap" and st["saved"] < limits["per_sub"]:
                    st["status"] = "collecting"
                if st["status"] != "collecting":
                    continue
                print("== r/{} 수집을 시작합니다(이미 저장 {:d}건).".format(name, int(st["saved"])), flush=True)
                reasons[name] = collect(api, writer, state, name, st, limits, start_before)
                save_state(state)
                print("== r/{}: {}. 저장 {:d}건.".format(name, reasons[name], int(st["saved"])), flush=True)
    except StopCollection as exc:
        stopped = str(exc)
        print(f"멈춤: {stopped}")
    except KeyboardInterrupt:
        stopped = "사용자가 중단함"
        print("중단했습니다. 다시 실행하면 이어서 진행합니다.")
    finally:
        save_state(state)
        per_sub = {n: {k: state["subreddits"][n].get(k) for k in
                       ("status", "saved", "general", "adult", "fetched", "removed", "no_body", "dropped_minor", "duplicate", "pages", "oldest_seen")}
                   for n in names}
        summary = writer.close({
            "requests": api.session.request_count, "error_responses": api.error_responses,
            "rate_limited_events": api.rate_limited, "subreddits": per_sub, "stop_reasons": reasons, "stopped": stopped,
        })
        print(f"요약: {json.dumps(summary, ensure_ascii=False)}")
    return 2 if stopped else 0


if __name__ == "__main__":
    sys.exit(main())
