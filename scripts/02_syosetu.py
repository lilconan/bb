#!/usr/bin/env python3
"""일본 소설 투고 사이트의 공식 API에서 BL 작품의 줄거리와 키워드를 수집한다.

대상
- general: 일반 등급. なろう小説API (https://dev.syosetu.com/man/api/), 조건 isbl=1
- r18: 성인 등급. なろうR18小説API (https://dev.syosetu.com/xman/api/), 조건 nocgenre=3 (ムーンライトノベルズ의 BL 구역)
- r18bl: 성인 등급. 같은 R18 API, 조건 isbl=1과 notnocgenre=3 (BL 구역 밖에 있으면서 BL 표시가 붙은 작품)
  r18과 r18bl의 기록은 같은 파일(data/adult/syosetu_r18.jsonl)에 쌓이고, nocgenre와 nocgenre_name으로 구역을 구분한다.

사용법
    python3 scripts/02_syosetu.py                    # general → r18 → r18bl 순서로 전부
    python3 scripts/02_syosetu.py general            # 일반 등급만
    python3 scripts/02_syosetu.py r18                # 성인 등급의 BL 구역만
    python3 scripts/02_syosetu.py r18bl              # 성인 등급의 BL 구역 밖에 있는 BL 표시 작품만
    python3 scripts/02_syosetu.py --max-requests 6   # 시험: 대상마다 요청 6건만 보내고 멈춤
    python3 scripts/02_syosetu.py --restart          # 진행 상태를 버리고 구간을 처음부터 다시 나눔

수집 방식
- 두 API 모두 lim은 500까지, st(시작 위치)는 2000까지만 받는다(st=2001은 HTTP 404).
  그래서 조건 하나로는 2,000건(st=1, 501, 1001, 1501)까지만 받고,
  lastup(최종 게재 시각 general_lastup의 범위, UNIX 타임스탬프 "시작-끝", 양 끝 포함)으로 구간을 나눈다.
- 구간마다 먼저 건수만 묻고(lim=1), 건수가 상한을 넘으면 구간을 더 잘게 나눈 뒤 다시 묻는다.
- 본 수집이 끝나면, 수집하는 동안 새 회차가 올라와 구간 밖으로 옮겨 간 작품을 받기 위해
  "지난번에 덮은 시각 - 2시간 ~ 지금" 구간을 한 번 더 받는다(따라잡기).
  2시간은 공식 문서가 밝힌 API 반영 지연의 최댓값이다.
- 본문은 받지 않는다. 이 API는 본문을 주지 않으며, 작품 페이지에는 접속하지 않는다.
- 작가 이름과 작가 ID는 요청하지 않는다(of 매개변수로 필요한 항목만 받는다).

저장
- 응답 원문: data/raw/syosetu/, data/raw/syosetu_r18/ (미성년 필터를 거치기 전의 원문이다.)
  r18bl 대상의 원문은 data/raw/syosetu_r18/ 안에 "isbl_"로 시작하는 이름으로 보관한다.
- 기록: data/records/syosetu.jsonl (일반), data/adult/syosetu_r18.jsonl (성인)
- 진행 상태: data/logs/syosetu.progress.json, data/logs/syosetu_r18.progress.json, data/logs/syosetu_r18_isbl.progress.json
  중단된 뒤 다시 실행하면 끝난 구간은 건너뛰고 남은 구간부터 이어서 받는다.
  모두 끝난 뒤에 다시 실행하면 그 뒤에 갱신된 작품만 따라잡기로 받는다.

기록의 항목
- source_id: N코드(API가 준 대문자 그대로), url: 작품 주소(N코드를 소문자로 넣음)
- age_rating: 일반 API는 "R15"(isr15=1) 또는 "general", 성인 API는 "R18"
- status: "short"(단편), "completed"(완결), "ongoing"(연재 중), "stalled"(장기 연재 정지)
- 날짜(general_firstup, general_lastup, novelupdated_at, updated_at)는 API가 준 일본 표준시 문자열 그대로다.
"""

import argparse
import json
import math
import os
import sys
import time
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import LOGS, PoliteSession, RecordWriter, StopCollection, now_iso, save_raw

JST = timezone(timedelta(hours=9))

PAGE_SIZE = 500          # lim의 최댓값
PAGE_STARTS = (1, 501, 1001, 1501)  # st의 최댓값이 2000이므로 한 구간에서 2,000건까지 받는다
LEAF_CAPACITY = PAGE_SIZE * len(PAGE_STARTS)
SPLIT_THRESHOLD = 1900   # 구간의 건수가 이 값을 넘으면 구간을 다시 나눈다(건수가 늦게 갱신되는 점을 고려한 여유)
SPLIT_TARGET = 1200      # 나눌 때 조각 하나에 기대하는 건수
SPLIT_MAX_PARTS = 16     # 한 번에 나누는 조각 수의 상한
RANGE_START = 1072882800  # 2004-01-01 00:00:00 JST (사이트 개설 이전)
DELAY_MARGIN = 2 * 3600  # 작품 수정이 API에 반영되기까지의 최대 지연(공식 문서)
BAD_RESPONSE_TRIES = 3   # 200이 아닌 응답이나 깨진 응답을 받았을 때의 시도 횟수

BIGGENRE = {0: "未選択", 1: "恋愛", 2: "ファンタジー", 3: "文芸", 4: "SF", 99: "その他", 98: "ノンジャンル"}
GENRE = {
    0: "未選択", 101: "異世界〔恋愛〕", 102: "現実世界〔恋愛〕", 201: "ハイファンタジー〔ファンタジー〕",
    202: "ローファンタジー〔ファンタジー〕", 301: "純文学〔文芸〕", 302: "ヒューマンドラマ〔文芸〕", 303: "歴史〔文芸〕",
    304: "推理〔文芸〕", 305: "ホラー〔文芸〕", 306: "アクション〔文芸〕", 307: "コメディー〔文芸〕",
    401: "VRゲーム〔SF〕", 402: "宇宙〔SF〕", 403: "空想科学〔SF〕", 404: "パニック〔SF〕",
    9901: "童話〔その他〕", 9902: "詩〔その他〕", 9903: "エッセイ〔その他〕", 9904: "リプレイ〔その他〕",
    9999: "その他〔その他〕", 9801: "ノンジャンル〔ノンジャンル〕",
}
NOCGENRE = {1: "ノクターンノベルズ(男性向け)", 2: "ムーンライトノベルズ(女性向け)", 3: "ムーンライトノベルズ(BL)", 4: "ミッドナイトノベルズ(大人向け)"}

# 공통으로 받는 항목(of 매개변수의 약어). 작가 이름(w)과 작가 ID(u)는 받지 않는다.
_COMMON_OF = "k-gf-gl-nt-e-ga-l-ti-i-ibl-igl-izk-its-iti-gp-dp-wp-mp-qp-yp-f-imp-r-a-ah-sa-ka-nu-ua"

TARGETS = {
    "general": {
        "label": "일반 등급(なろう小説API, isbl=1)",
        "source": "syosetu",
        "state": "syosetu",
        "raw_prefix": "",
        "api": "https://api.syosetu.com/novelapi/api/",
        "filter": {"isbl": 1},
        "of": "t-n-s-bg-g-ir-" + _COMMON_OF,
        "adult": False,
        "url": "https://ncode.syosetu.com/%s/",
    },
    "r18": {
        "label": "성인 등급(なろうR18小説API, nocgenre=3)",
        "source": "syosetu_r18",
        "state": "syosetu_r18",
        "raw_prefix": "",
        "api": "https://api.syosetu.com/novel18api/api/",
        "filter": {"nocgenre": 3},
        "of": "t-n-s-ng-" + _COMMON_OF,
        "adult": True,
        "url": "https://novel18.syosetu.com/%s/",
    },
    # BL 구역 밖(ノクターン, ムーンライト 여성향, ミッドナイト)에 있으면서 BL 표시가 붙은 작품.
    # BL 구역의 작품은 위의 r18 대상이 이미 받으므로 notnocgenre=3으로 빼고 요청한다.
    # 기록과 원문은 r18 대상과 같은 곳(syosetu_r18)에 쌓고, 진행 상태와 원문 파일 이름만 따로 둔다.
    "r18bl": {
        "label": "성인 등급(なろうR18小説API, isbl=1, BL 구역 밖)",
        "source": "syosetu_r18",
        "state": "syosetu_r18_isbl",
        "raw_prefix": "isbl_",
        "api": "https://api.syosetu.com/novel18api/api/",
        "filter": {"isbl": 1, "notnocgenre": 3},
        "of": "t-n-s-ng-" + _COMMON_OF,
        "adult": True,
        "url": "https://novel18.syosetu.com/%s/",
    },
}

_COUNT_KEYS = ("rows", "inner_dup", "unique", "saved", "dropped_minor", "duplicate")


class LimitReached(Exception):
    """--max-requests로 정한 시험용 요청 한도에 도달했다."""


def say(text):
    print(text, flush=True)


def fmt_ts(ts):
    return datetime.fromtimestamp(ts, JST).strftime("%Y-%m-%d %H:%M:%S")


def fmt_range(a, b):
    return f"{fmt_ts(a)} ~ {fmt_ts(b)}"


def split_range(a, b, count):
    """건수가 count인 구간 [a, b]를 같은 길이의 조각으로 나눈다. 조각은 서로 겹치지 않는다."""
    span = b - a + 1
    parts = math.ceil(count / float(SPLIT_TARGET))
    parts = max(2, min(SPLIT_MAX_PARTS, parts))
    parts = min(parts, span)
    edges = [a + (span * i) // parts for i in range(parts)] + [b + 1]
    return [[edges[i], edges[i + 1] - 1] for i in range(parts)]


def as_int(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def build_record(row, cfg):
    """API의 작품 한 건을 기록 한 건으로 바꾼다."""
    ncode = str(row["ncode"])
    novel_type = as_int(row.get("novel_type", row.get("noveltype")))  # of=nt로 받으면 이름이 noveltype이다
    end = as_int(row.get("end"))
    isstop = as_int(row.get("isstop"))
    if novel_type == 2:
        status = "short"
    elif end == 0:
        status = "completed"
    elif isstop == 1:
        status = "stalled"
    else:
        status = "ongoing"

    if cfg["adult"]:
        age_rating = "R18"
    else:
        age_rating = "R15" if as_int(row.get("isr15")) == 1 else "general"

    record = {
        "source_id": ncode,
        "url": cfg["url"] % ncode.lower(),
        "age_rating": age_rating,
        "lang": "ja",
        "title": row.get("title") or "",
        "story": row.get("story") or "",
        "keywords": (row.get("keyword") or "").split(),
    }
    # 장르 값
    if cfg["adult"]:
        record["nocgenre"] = row.get("nocgenre")
        record["nocgenre_name"] = NOCGENRE.get(as_int(row.get("nocgenre")))
    else:
        record["biggenre"] = row.get("biggenre")
        record["biggenre_name"] = BIGGENRE.get(as_int(row.get("biggenre")))
        record["genre"] = row.get("genre")
        record["genre_name"] = GENRE.get(as_int(row.get("genre")))
    # 연재 상태
    record["status"] = status
    record["novel_type"] = novel_type          # 1: 연재, 2: 단편
    record["end"] = end                        # 0: 단편 또는 완결, 1: 연재 중
    record["isstop"] = isstop                  # 1: 장기 연재 정지
    record["general_all_no"] = row.get("general_all_no")  # 게재된 회차 수
    # 분량과 대화 비율
    record["length"] = row.get("length")       # 글자 수(공백과 줄바꿈 제외)
    record["time"] = row.get("time")           # 읽는 시간(분) = 글자 수 ÷ 500
    record["kaiwaritu"] = row.get("kaiwaritu")  # 대화 비율(%)
    # 작품 요소 표시
    record["istensei"] = row.get("istensei")   # 이세계 전생
    record["istenni"] = row.get("istenni")     # 이세계 전이
    record["isbl"] = row.get("isbl")
    record["isgl"] = row.get("isgl")
    record["iszankoku"] = row.get("iszankoku")  # 잔혹한 묘사
    if not cfg["adult"]:
        record["isr15"] = row.get("isr15")
    # 포인트와 반응 수
    for key in ("global_point", "daily_point", "weekly_point", "monthly_point", "quarter_point", "yearly_point",
                "all_point", "all_hyoka_cnt", "fav_novel_cnt", "impression_cnt", "review_cnt", "sasie_cnt"):
        record[key] = row.get(key)
    # 날짜(일본 표준시)
    for key in ("general_firstup", "general_lastup", "novelupdated_at", "updated_at"):
        record[key] = row.get(key)
    return record


class Collector:
    """자료원 하나(일반 또는 성인)를 처음부터 끝까지 수집한다."""

    def __init__(self, key, session, max_requests=None, restart=False):
        self.key = key
        self.cfg = TARGETS[key]
        self.source = self.cfg["source"]
        self.session = session
        self.max_requests = max_requests
        self.requests_at_start = session.request_count
        self.started = time.time()
        self._used_at_last_save = 0
        self.writer = RecordWriter(self.source)
        self.state_path = LOGS / ("{}.progress.json".format(self.cfg["state"]))
        self.state = self._load_state(restart)
        # 지난 실행에서 미성년 필터로 제외한 항목을 다시 세지 않도록 표시해 둔다
        self.writer.seen.update(self.state["dropped_ids"])
        # 같은 자료원에 기록을 쌓는 다른 대상이 제외한 항목도 마찬가지로 표시해 둔다
        for other in TARGETS.values():
            if other["source"] == self.source and other["state"] != self.cfg["state"]:
                other_path = LOGS / ("{}.progress.json".format(other["state"]))
                if other_path.exists():
                    with open(other_path, encoding="utf-8") as f:
                        self.writer.seen.update(json.load(f).get("dropped_ids", []))

    # --- 진행 상태 ---------------------------------------------------------------
    def _load_state(self, restart):
        if self.state_path.exists() and not restart:
            with open(self.state_path, encoding="utf-8") as f:
                state = json.load(f)
            saved_before = sum(e.get("saved", 0) for e in state["done"])
            if self.writer.already < saved_before:
                raise SystemExit(
                    f"[{self.source}] 진행 상태에는 {int(saved_before):d}건을 저장했다고 적혀 있는데 기록 파일에는 {int(self.writer.already):d}건만 있습니다. 기록 파일이 지워졌다면 --restart를 붙여 다시 실행해 주십시오.")
            return state
        now = int(time.time())
        return {
            "source": self.source,
            "created_at": now_iso(),
            "range_start": RANGE_START,
            "range_end": now,          # 본 수집이 덮는 구간의 끝(첫 실행을 시작한 시각)
            "covered_until": now,      # 여기까지는 수집 대상으로 덮었다
            "api_allcount_at_start": None,
            "queue": [[RANGE_START, now, "main"]],  # 아직 받지 않은 구간(오래된 것부터)
            "done": [],                # 끝난 구간과 그 건수
            "dropped_ids": [],         # 미성년 필터로 제외한 N코드(내용은 남기지 않는다)
            "final_checks": [],
        }

    def _save_state(self):
        # 지금까지 보낸 요청 수를 누적해 둔다(여러 번에 나누어 실행해도 합계를 알 수 있게)
        used = self._used()
        self.state["requests_total"] = self.state.get("requests_total", 0) + used - self._used_at_last_save
        self._used_at_last_save = used
        tmp = self.state_path.with_suffix(".json.tmp")
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(self.state, f, ensure_ascii=False)
        os.replace(tmp, self.state_path)

    # --- API 호출 ----------------------------------------------------------------
    def _used(self):
        return self.session.request_count - self.requests_at_start

    def _call(self, params, raw_name):
        """API를 한 번 호출하여 (allcount, 작품 목록)을 돌려준다. 받은 원문은 raw 폴더에 보관한다."""
        query = {"out": "json"}
        query.update(self.cfg["filter"])
        query.update(params)
        raw_name = self.cfg["raw_prefix"] + raw_name
        problem = ""
        for attempt in range(1, BAD_RESPONSE_TRIES + 1):
            if self.max_requests is not None and self._used() >= self.max_requests:
                raise LimitReached()
            resp = self.session.get(self.cfg["api"], params=query)
            if resp.status_code != 200:
                problem = "HTTP {}: {}".format(resp.status_code, resp.text[:120].replace("\n", " "))
            else:
                try:
                    data = json.loads(resp.content.decode("utf-8"))
                    allcount = int(data[0]["allcount"])
                    rows = data[1:]
                    if any("ncode" not in row for row in rows):
                        raise ValueError("ncode가 없는 항목")
                except (ValueError, KeyError, IndexError, TypeError) as exc:
                    problem = f"응답 형식이 예상과 다름({exc})"
                else:
                    save_raw(self.source, raw_name, resp.content, resp.url)
                    return allcount, rows
            say(f"  ! 정상 응답이 아닙니다({int(attempt):d}번째 시도): {problem}")
            if attempt < BAD_RESPONSE_TRIES:
                time.sleep(60 * attempt)
        raise StopCollection(f"정상 응답을 {int(BAD_RESPONSE_TRIES):d}회 연속으로 받지 못했습니다({problem}): {raw_name}")

    def count_total(self):
        """구간 조건 없이 API가 알려 주는 총건수."""
        name = "total_{}.json".format(datetime.now(JST).strftime("%Y%m%dT%H%M%S"))
        allcount, _ = self._call({"lim": 1, "of": "n"}, name)
        return allcount

    def count_range(self, a, b):
        allcount, _ = self._call({"lim": 1, "of": "n", "lastup": f"{int(a):d}-{int(b):d}"}, f"count_{int(a):010d}-{int(b):010d}.json")
        return allcount

    def fetch_pages(self, a, b, order="old", suffix=""):
        """구간 [a, b]의 작품을 500건씩 받는다. (마지막 응답의 allcount, 작품 목록, 네 쪽이 모두 찼는지)"""
        rows_all = []
        allcount = 0
        full = False
        for st in PAGE_STARTS:
            name = f"page_{int(a):010d}-{int(b):010d}_st{int(st):04d}{suffix}.json"
            allcount, rows = self._call(
                {"of": self.cfg["of"], "lim": PAGE_SIZE, "st": st, "order": order, "lastup": f"{int(a):d}-{int(b):d}"}, name)
            rows_all.extend(rows)
            if len(rows) < PAGE_SIZE:
                break
        else:
            full = True
        return allcount, rows_all, full

    # --- 구간 처리 ---------------------------------------------------------------
    def process_leaf(self, a, b, phase, probed):
        """구간 하나를 받아서 기록으로 저장한다. 구간을 더 나눠야 하면 False를 돌려준다."""
        unique = {}
        rows_total = 0
        allcount = probed
        truncated = False
        for attempt in (1, 2):
            allcount, rows, full = self.fetch_pages(a, b, suffix="" if attempt == 1 else "_retry")
            if full and a < b:
                # 건수 조회가 늦게 갱신되어 실제로는 상한을 넘은 경우: 받은 것을 버리고 구간을 나눈다
                return False
            if full:
                # 1초짜리 구간이 상한을 넘는 경우: 반대 순서로도 받아서 합친다
                _, rows_new, _ = self.fetch_pages(a, b, order="new", suffix="_new")
                rows = rows + rows_new
                truncated = True
            rows_total = len(rows)
            got = {}
            for row in rows:
                got.setdefault(str(row["ncode"]), row)
            for ncode, row in got.items():
                unique.setdefault(ncode, row)
            inner_dup = rows_total - len(got)
            if truncated or (inner_dup == 0 and len(unique) >= allcount):
                break
            if attempt == 1:
                say(f"  · 받은 건수({len(got):d})가 API의 건수({int(allcount):d})와 달라서 이 구간을 한 번 더 받습니다.")
        if truncated and len(unique) >= allcount:
            truncated = False

        stats = self.writer.stats
        before = dict(stats)
        for ncode, row in unique.items():
            record = build_record(row, self.cfg)
            dropped_before = stats["dropped_minor"]
            self.writer.write(record, self.cfg["adult"],
                              check_texts=[record["title"], row.get("keyword") or "", record["story"]])
            if stats["dropped_minor"] > dropped_before:
                self.state["dropped_ids"].append(ncode)
        saved = (stats["general"] - before["general"]) + (stats["adult"] - before["adult"])
        entry = {
            "range": [a, b], "phase": phase, "allcount": allcount, "probed": probed,
            "rows": rows_total, "inner_dup": inner_dup, "unique": len(unique),
            "saved": saved,
            "dropped_minor": stats["dropped_minor"] - before["dropped_minor"],
            "duplicate": stats["duplicate"] - before["duplicate"],
            "finished_at": now_iso(),
        }
        if truncated:
            entry["truncated"] = True
        if len(unique) != allcount:
            entry["count_mismatch"] = len(unique) - allcount
        self._finish(entry)
        say("  구간 {}: API {:d}건 → 받음 {:d}, 저장 {:d}, 미성년 필터 제외 {:d}, 중복 {:d}{}".format(fmt_range(a, b), int(allcount), len(unique), int(entry["saved"]), int(entry["dropped_minor"]), int(entry["duplicate"]), " [일부만 받음]" if truncated else ""))
        return True

    def _finish(self, entry):
        """끝난 구간을 대기열에서 빼고 진행 상태를 저장한다."""
        self.state["done"].append(entry)
        self.state["queue"].pop(0)
        self._save_state()

    def drain_queue(self):
        """대기열의 구간을 앞에서부터 처리한다. 건수가 상한을 넘는 구간은 나누어서 대기열에 다시 넣는다."""
        state = self.state
        while state["queue"]:
            a, b, phase = state["queue"][0]
            probed = self.count_range(a, b)
            if probed == 0:
                self._finish({"range": [a, b], "phase": phase, "allcount": 0, "probed": 0, "rows": 0, "inner_dup": 0,
                              "unique": 0, "saved": 0, "dropped_minor": 0, "duplicate": 0, "finished_at": now_iso()})
                continue
            if probed <= SPLIT_THRESHOLD or a >= b:
                if self.process_leaf(a, b, phase, probed):
                    continue
                probed = max(probed, LEAF_CAPACITY + 1)
            parts = split_range(a, b, probed)
            say(f"  구간 {fmt_range(a, b)}: {int(probed):d}건 → {len(parts):d}조각으로 나눕니다.")
            state["queue"][0:1] = [[x, y, phase] for x, y in parts]
            self._save_state()

    def counts(self):
        """(이 대상이 저장한 건수, 이 대상에서 미성년 필터로 제외한 건수, 기록 파일의 줄 수)"""
        saved = sum(entry.get("saved", 0) for entry in self.state["done"])
        dropped = len(set(self.state["dropped_ids"]))
        file_lines = self.writer.already + self.writer.stats["general"] + self.writer.stats["adult"]
        return saved, dropped, file_lines

    def totals(self):
        out = {"main": dict.fromkeys(_COUNT_KEYS, 0), "catchup": dict.fromkeys(_COUNT_KEYS, 0)}
        for entry in self.state["done"]:
            bucket = out[entry["phase"]]
            for key in _COUNT_KEYS:
                bucket[key] += entry.get(key, 0)
        return out

    def run(self):
        cfg, state = self.cfg, self.state
        say("")
        say("=== {} → {} ===".format(cfg["label"], self.source))
        if self.writer.already:
            say("  이미 저장된 기록 {:d}건, 끝난 구간 {:d}개, 남은 구간 {:d}개에서 이어서 진행합니다.".format(int(self.writer.already), len(state["done"]), len(state["queue"])))
        if state["api_allcount_at_start"] is None:
            state["api_allcount_at_start"] = self.count_total()
            self._save_state()
        say("  API 총건수(첫 실행 시작 시점): {:d}건".format(int(state["api_allcount_at_start"])))

        # 1) 본 수집: 아직 받지 않은 구간을 오래된 것부터 받는다
        self.drain_queue()
        # 2) 따라잡기: 지난번에 덮은 시각의 2시간 전부터 지금까지를 다시 받는다
        now = int(time.time())
        state["queue"].append([state["covered_until"] - DELAY_MARGIN, now, "catchup"])
        state["covered_until"] = now
        self._save_state()
        say("  따라잡기 구간을 받습니다(이미 받은 작품은 중복으로 셉니다).")
        self.drain_queue()
        # 3) 마지막 확인: API 총건수와 받은 고유 작품 수를 비교한다
        #    총건수는 1,000건 이상이면 최대 4시간 전의 값일 수 있으므로(공식 문서), 두 가지 방법으로 물어 둔다
        final_total = self.count_total()
        final_range = self.count_range(0, int(time.time()))
        saved_total, dropped_total, file_lines = self.counts()
        check = {
            "checked_at": now_iso(), "api_allcount": final_total, "api_allcount_whole_range": final_range,
            "unique_collected": saved_total + dropped_total,
            "saved_total": saved_total, "dropped_minor_total": dropped_total, "record_file_lines": file_lines,
        }
        state["final_checks"].append(check)
        self._save_state()
        return check

    def report(self, check=None, stopped=None):
        """요약을 출력하고 통계 기록에 남긴다."""
        totals = self.totals()
        main, catchup = totals["main"], totals["catchup"]
        saved_total, dropped_total, file_lines = self.counts()
        extra = {
            "target": self.key,
            "api_allcount_at_start": self.state["api_allcount_at_start"],
            "saved_total": saved_total, "dropped_minor_total": dropped_total, "record_file_lines": file_lines,
            "main": main, "catchup": catchup,
            "ranges_done": len(self.state["done"]), "ranges_left": len(self.state["queue"]),
            "requests_this_run": self._used(), "requests_total": self.state.get("requests_total", 0),
            "seconds_this_run": int(time.time() - self.started),
        }
        if check:
            extra["api_allcount_at_end"] = check["api_allcount"]
            extra["api_allcount_whole_range_at_end"] = check["api_allcount_whole_range"]
        if stopped:
            extra["stopped"] = stopped
        self.writer.close(extra=extra)
        say(f"  --- {self.source} 요약(대상: {self.key}) ---")
        say("  API 총건수: 시작 {}건{}".format(
            self.state["api_allcount_at_start"],
            ", 종료 {:d}건(전체 구간으로 물으면 {:d}건)".format(int(check["api_allcount"]), int(check["api_allcount_whole_range"])) if check else ""))
        say(f"  이 대상이 저장한 기록(누적): {int(saved_total):d}건 / 미성년 필터로 제외(누적): {int(dropped_total):d}건 / 합계(고유 작품): {int(saved_total + dropped_total):d}건")
        say(f"  기록 파일의 줄 수: {int(file_lines):d}줄")
        say("  본 수집: 받은 행 {:d}, 같은 구간 안의 중복 {:d}, 구간 사이의 중복 {:d}".format(int(main["rows"]), int(main["inner_dup"]), int(main["duplicate"])))
        say("  따라잡기: 받은 행 {:d}, 새로 저장 {:d}, 필터 제외 {:d}, 이미 받은 작품(중복) {:d}".format(int(catchup["rows"]), int(catchup["saved"]), int(catchup["dropped_minor"]), int(catchup["duplicate"])))
        if check:
            say("  API 총건수와 받은 고유 작품 수의 차이: {:+d}건".format(int(saved_total + dropped_total - check["api_allcount"])))
        say("  끝난 구간 {:d}개, 남은 구간 {:d}개, 요청 {:d}건(누적 {:d}건), {:d}초".format(len(self.state["done"]), len(self.state["queue"]), int(self._used()), int(self.state.get("requests_total", 0)), int(time.time() - self.started)))
        mismatched = [e for e in self.state["done"] if e.get("count_mismatch") or e.get("truncated")]
        if mismatched:
            say("  건수가 API와 달랐던 구간 {:d}개(차이의 합 {:+d}건)".format(len(mismatched), int(sum(e.get("count_mismatch", 0) for e in mismatched))))


def main():
    parser = argparse.ArgumentParser(description="なろう小説API와 なろうR18小説API에서 BL 작품의 줄거리와 키워드를 수집합니다.")
    parser.add_argument("target", nargs="?", default="all", choices=["all", "general", "r18", "r18bl"],
                        help="수집할 대상: all(기본, 일반 → 성인 BL 구역 → 성인 BL 구역 밖 순서), general(일반 등급), "
                             "r18(성인 등급의 BL 구역), r18bl(성인 등급의 BL 구역 밖에 있는 BL 표시 작품)")
    parser.add_argument("--max-requests", type=int, default=None, help="시험용: 대상마다 이 횟수만큼만 요청하고 멈춥니다.")
    parser.add_argument("--restart", action="store_true",
                        help="진행 상태 파일을 버리고 구간을 처음부터 다시 나눕니다. 저장된 기록은 지우지 않고 건너뜁니다.")
    args = parser.parse_args()

    keys = ["general", "r18", "r18bl"] if args.target == "all" else [args.target]
    session = PoliteSession()  # 요청 간격은 기본값(2~5초)
    exit_code = 0
    for key in keys:
        collector = Collector(key, session, max_requests=args.max_requests, restart=args.restart)
        try:
            check = collector.run()
            collector.report(check=check)
        except LimitReached:
            collector._save_state()
            say(f"  시험용 요청 한도({int(args.max_requests):d}건)에 도달하여 멈춥니다. 다시 실행하면 이어서 진행합니다.")
            collector.report(stopped="시험용 요청 한도")
        except StopCollection as exc:
            collector._save_state()
            say(f"  !! 수집을 멈춥니다: {exc}")
            collector.report(stopped=str(exc))
            exit_code = 2
            break
        except KeyboardInterrupt:
            collector._save_state()
            say("  사용자가 중단했습니다. 다시 실행하면 이어서 진행합니다.")
            collector.report(stopped="사용자 중단")
            exit_code = 130
            break
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
