#!/usr/bin/env python3
"""3단계-3: 수집한 유튜브 영상 전체를 우선순위대로 Gemini로 추출한다. 여러 날에 걸쳐 이어서 돌아간다.

무료 등급 한도는 하루(태평양 시간 자정 기준) 유튜브 영상 8시간 분량이다.
- 하루 사용량(영상 길이 합계)을 data/logs/gemini_budget.json 에 기록하고, 7.5시간에 도달하면 다음 초기화 시각까지 기다린다.
- 할당량 초과(429) 응답을 받아도 다음 초기화 시각까지 기다린다.
- 이미 추출한 영상은 건너뛴다. 중간에 멈춰도 다시 실행하면 이어서 진행한다.

우선순위
 1. 한국어·중국어 시리즈의 본편(3~15분): 1화와 조회수 높은 순
 2. 한국어·중국어의 트레일러·클립·쇼츠(3분 미만)
 3. 영어 채널의 본편·클립·쇼츠(15분 이하)
 4. 한국어·중국어의 몰아보기(15분 초과)
 5. 영어 낭독형 장편(15분 초과): 조회수 상위 LONGFORM_TOP 편만

실행: nohup python3 scripts/13_gemini_batch.py >> data/logs/13_gemini_batch.log 2>&1 &
"""
import json
import re
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import importlib.util

from common import ADULT, LOGS, RECORDS, RecordWriter, now_iso

spec = importlib.util.spec_from_file_location("gx", str(Path(__file__).resolve().parent / "12_gemini_extract.py"))
gx = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gx)

# 앞의 모델이 하루 한도를 넘으면 다음 모델로 넘어간다(2026-12-17: gemini-3.8-flash 는 영상 15편 안팎에서 429).
MODELS = ["gemini-3.8-flash", "gemini-3.5-flash-lite"]
MODEL = MODELS[0]
DAILY_BUDGET_SEC = int(7.5 * 3600)
LONGFORM_TOP = 100
BUDGET_FILE = LOGS / "gemini_budget.json"
FAIL_FILE = LOGS / "gemini_failed.jsonl"
PT = timezone(timedelta(hours=-8))  # 태평양 표준시(12월)


class QuickSession:
    """429 응답을 기다리지 않고 바로 돌려주는 세션. 요청 간격만 지킨다."""
    def __init__(self):
        import requests
        self.s = requests.Session(); self.last = 0
    def post(self, url, **kw):
        wait = 5 - (time.time() - self.last)
        if wait > 0:
            time.sleep(wait)
        try:
            r = self.s.post(url, **kw)
        finally:
            self.last = time.time()
        if r.status_code == 503:
            time.sleep(60)
        return r


def log(*a):
    print("[{}]".format(datetime.now().astimezone().strftime("%m-%d %H:%M:%S")), *a, flush=True)


def pt_day():
    return datetime.now(PT).strftime("%Y-%m-%d")


def sleep_until_reset():
    now = datetime.now(PT)
    nxt = (now + timedelta(days=1)).replace(hour=0, minute=10, second=0, microsecond=0)
    secs = (nxt - now).total_seconds()
    log("오늘 한도를 다 썼습니다. {:.1f}시간 뒤(한국 시각 {})에 이어서 진행합니다.".format(secs / 3600, nxt.astimezone(timezone(timedelta(hours=9))).strftime("%m-%d %H:%M")))
    time.sleep(secs)


def load_budget():
    b = {}
    if BUDGET_FILE.exists():
        with open(BUDGET_FILE) as fh:
            b = json.load(fh)
    return b


def add_budget(sec):
    b = load_budget()
    d = pt_day()
    b[d] = b.get(d, 0) + (sec or 0)
    with open(BUDGET_FILE, "w") as fh:
        json.dump(b, fh, indent=1)
    return b[d]


def done_ids():
    ids = set()
    for folder in (RECORDS, ADULT):
        p = folder / "youtube_story.jsonl"
        if p.exists():
            with open(p, encoding="utf-8") as fh:
                for line in fh:
                    ids.add(json.loads(line)["source_id"])
    if FAIL_FILE.exists():
        with open(FAIL_FILE, encoding="utf-8") as fh:
            for line in fh:
                r = json.loads(line)
                if r.get("permanent"):
                    ids.add(r["source_id"])
    return ids


def queue(vids):
    ep_no = re.compile(r"(?:EP|E|ep|에피소드|Episode)\s*\.?\s*0*1\b|1화")
    asia = [v for v in vids if v["channel_group"] in ("ko_series", "zh_short")]
    en = [v for v in vids if v["channel_group"] == "en_longform"]
    dur = lambda v: v["duration_sec"] or 0
    views = lambda v: -(v["views"] or 0)
    music = re.compile(r"\bOST\b|theme song|official audio|lyrics|가사|\bMV\b|music video|playlist|플레이리스트", re.IGNORECASE)
    late = [v for v in vids if music.search(v["title"]) and (v["duration_sec"] or 0) <= 900]
    vids = [v for v in vids if v not in late]
    asia = [v for v in vids if v["channel_group"] in ("ko_series", "zh_short")]
    en = [v for v in vids if v["channel_group"] == "en_longform"]
    p1 = sorted([v for v in asia if 180 <= dur(v) <= 900], key=lambda v: (0 if ep_no.search(v["title"]) else 1, views(v)))
    p2 = sorted([v for v in asia if dur(v) < 180], key=views)
    p3 = sorted([v for v in en if dur(v) <= 900], key=views)
    p4 = sorted([v for v in asia if dur(v) > 900], key=views)
    p5 = sorted([v for v in en if dur(v) > 900], key=views)[:LONGFORM_TOP]
    # OST·뮤직비디오·플레이리스트 같은 음악 영상은 처리하지 않는다(2026-12-17 사용자 지시).
    return [(1, v) for v in p1] + [(2, v) for v in p2] + [(3, v) for v in p3] + [(4, v) for v in p4] + [(5, v) for v in p5]


def main():
    import requests
    key = gx.load_key()
    vids = list(gx.load_videos().values())
    q = queue(vids)
    quick = QuickSession()
    out_today, used_model = {}, MODEL
    writer = RecordWriter("youtube_story")
    log(f"대상 {len(q):d}편(우선순위별 {({i: sum(1 for p, _ in q if p == i) for i in range(1, 6)})}), 이미 처리 {len(done_ids()):d}편")
    # 대기하게 만든 영상과 일시적으로 실패한 영상은 다음 바퀴에서 다시 시도한다.
    for round_no in range(1, 200):
        done = done_ids()
        pending = [(p, v) for p, v in q if v["source_id"] not in done]
        if not pending:
            break
        log(f"{int(round_no):d}번째 바퀴: 남은 영상 {len(pending):d}편")
        progress, hard_streak, suspects = 0, 0, []
        for prio, v in pending:
            while load_budget().get(pt_day(), 0) + (v["duration_sec"] or 0) > DAILY_BUDGET_SEC:
                sleep_until_reset()
            story, meta = None, {"http": 429}
            try:
                for model in MODELS:
                    if out_today.get(model) == pt_day():
                        continue
                    story, meta = gx.extract(quick, key, model, v)
                    if story is None and meta.get("http") == 429:
                        out_today[model] = pt_day()
                        log(f"{model} 의 오늘 한도를 다 썼습니다. 다음 모델로 넘어갑니다.")
                        continue
                    used_model = model
                    break
            except (requests.RequestException, ValueError) as e:
                # 네트워크 오류나 JSON이 아닌 응답 한 번으로 전체가 끝나지 않게 한다.
                log("연결 오류, 1분 뒤에 다음 영상으로 넘어갑니다(이 영상은 다음 바퀴에서 다시 시도):", e.__class__.__name__)
                time.sleep(60)
                continue
            if story is None:
                err = (meta.get("error") or "") + (meta.get("parse_error") or "")
                if meta.get("http") == 429 or "quota" in err.lower() or "exhausted" in err.lower():
                    log("모든 모델의 오늘 한도를 다 썼습니다:", err[:120])
                    b = load_budget()
                    b[pt_day()] = DAILY_BUDGET_SEC
                    with open(BUDGET_FILE, "w") as fh:
                        json.dump(b, fh, indent=1)
                    sleep_until_reset()
                    continue
                hard = meta.get("http") in (400, 403, 404)
                if hard:
                    # 영상 하나의 문제인지 키·모델의 문제인지는 다음 영상이 성공하는지를 보고 판단한다.
                    hard_streak += 1
                    suspects.append({"source_id": v["source_id"], "title": v["title"], "meta": meta, "at": now_iso()})
                    log("실패(판단 보류):", v["title"][:50], json.dumps(meta, ensure_ascii=False)[:160])
                    if hard_streak >= 4:
                        log(f"같은 종류의 실패가 {int(hard_streak):d}회 이어졌습니다. 키나 모델의 문제로 보고 영구 제외 없이 30분 쉽니다.")
                        suspects, hard_streak = [], 0
                        time.sleep(1800)
                else:
                    with open(FAIL_FILE, "a", encoding="utf-8") as f:
                        f.write(json.dumps({"source_id": v["source_id"], "title": v["title"], "meta": meta, "permanent": False, "at": now_iso()}, ensure_ascii=False) + "\n")
                    log("실패(다음 바퀴에서 재시도):", v["title"][:50], json.dumps(meta, ensure_ascii=False)[:160])
                    time.sleep(20)
                continue
            # 성공했다면, 바로 앞에서 실패한 영상들은 그 영상 자체의 문제였다고 보고 영구 제외로 기록한다.
            if suspects:
                with open(FAIL_FILE, "a", encoding="utf-8") as f:
                    for x in suspects:
                        x["permanent"] = True
                        f.write(json.dumps(x, ensure_ascii=False) + "\n")
                suspects = []
            hard_streak = 0
            progress += 1
            used = add_budget(v["duration_sec"])
            rec = {
                "source_id": v["source_id"], "url": v["url"], "age_rating": v["age_rating"],
                "channel_seed": v["channel_seed"], "channel_group": v["channel_group"], "title": v["title"],
                "duration_sec": v["duration_sec"], "views": v["views"], "model": used_model, "priority": prio,
                "extracted_at": now_iso(), "tokens": {"prompt": meta.get("prompt_tokens"), "output": meta.get("output_tokens")},
                "story": story,
            }
            writer.write(rec, adult=v["adult"])
            log("완료 P{:d} | {:<20} | {:>4}s | 오늘 사용 {:.2f}시간 | {} | {}".format(int(prio), v["channel_seed"][:20], v["duration_sec"], used / 3600, used_model.replace("gemini-", ""), v["title"][:40]))
        if progress == 0:
            log("이번 바퀴에서 새로 처리한 영상이 없어 멈춥니다. 남은 영상은 다시 실행하면 이어서 시도합니다.")
            break
    log("처리를 마쳤습니다. 남은 영상 {:d}편.".format(len([1 for p, v in q if v["source_id"] not in done_ids()])))
    writer.close({"models": MODELS})


if __name__ == "__main__":
    main()
