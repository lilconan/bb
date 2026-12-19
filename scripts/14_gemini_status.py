#!/usr/bin/env python3
"""유튜브 영상 분석(13_gemini_batch.py)의 진행 상황을 한국어로 보여 주고, 우선순위가 새로 끝났는지 알려 준다.

실행: python3 scripts/14_gemini_status.py          진행 상황과 새로 끝난 우선순위를 출력한다
      python3 scripts/14_gemini_status.py --mark   새로 끝난 우선순위를 '알렸다'고 기록한다(알린 뒤에 실행)

우선순위는 13_gemini_batch.py 와 같은 기준이다. 1: 한국어·중국어 시리즈 본편, 2: 한국어·중국어 클립, 3: 영어 채널,
4: 한국어·중국어 몰아보기, 5: 영어 낭독형 장편(조회수 상위). 안내를 이미 한 우선순위는 data/logs/gemini_tiers_reported.json 에 남긴다.
"""
import contextlib
import importlib.util
import io
import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOGS = ROOT / "data" / "logs"
REPORTED = LOGS / "gemini_tiers_reported.json"
NAMES = {1: "한국어·중국어 시리즈 본편", 2: "한국어·중국어 짧은 클립", 3: "영어 채널 본편·클립", 4: "한국어·중국어 몰아보기", 5: "영어 낭독형 장편(조회수 상위)"}

sys.path.insert(0, str(ROOT / "scripts"))
spec = importlib.util.spec_from_file_location("batch", str(ROOT / "scripts" / "13_gemini_batch.py"))
batch = importlib.util.module_from_spec(spec)
with contextlib.redirect_stderr(io.StringIO()):
    spec.loader.exec_module(batch)


def hours(sec):
    return "%.1f시간" % (sec / 3600.0)


def main():
    mark = "--mark" in sys.argv
    vids = list(batch.gx.load_videos().values())
    q = batch.queue(vids)
    done = batch.done_ids()
    total, left = {}, {}
    for prio, v in q:
        total[prio] = total.get(prio, 0) + 1
        if v["source_id"] not in done:
            left[prio] = left.get(prio, 0) + 1
    left_sec = {}
    for prio, v in q:
        if v["source_id"] not in done:
            left_sec[prio] = left_sec.get(prio, 0) + (v["duration_sec"] or 0)
    reported = []
    if REPORTED.exists():
        with open(REPORTED) as fh:
            reported = json.load(fh)
    finished = [p for p in sorted(total) if left.get(p, 0) == 0]
    fresh = [p for p in finished if p not in reported]

    budget = batch.load_budget()
    used = budget.get(batch.pt_day(), 0)
    running = subprocess.run(["pgrep", "-f", "13_gemini_batch.py"], capture_output=True, check=False).returncode == 0
    now_kst = datetime.now(timezone(timedelta(hours=9))).strftime("%m-%d %H:%M")

    print("[{} 한국 시각] 분석 프로세스: {} | 오늘(태평양 날짜 {}) 사용 {} / 7.5시간".format(now_kst, "켜져 있음" if running else "꺼져 있음", batch.pt_day(), hours(used)))
    print(f"분석 끝난 영상 {len(done):d}편")
    for p in sorted(total):
        d = total[p] - left.get(p, 0)
        state = "끝남" if left.get(p, 0) == 0 else "진행 중" if d else "대기"
        print("  우선순위 {:d} {:<18} {:4d}/{:d}편 {}{}".format(int(p), NAMES.get(p, ""), int(d), int(total[p]), state, "" if left.get(p, 0) == 0 else f" (남은 분량 {hours(left_sec.get(p, 0))})"))
    remain = sum(left_sec.values())
    print(f"남은 분량 {hours(remain)}, 하루 7.5시간 기준 약 {remain / 3600.0 / 7.5:.0f}일")
    if fresh:
        print("새로 끝난 우선순위: " + ", ".join("{:d}({})".format(int(p), NAMES.get(p, "")) for p in fresh))
        if mark:
            with open(REPORTED, "w") as fh:
                json.dump(sorted(set(reported) | set(fresh)), fh)
            print("→ 알렸다고 기록했습니다.")
    else:
        print("새로 끝난 우선순위: 없음")
    if not running and remain:
        print("주의: 분석이 꺼져 있습니다. '유튜브 분석 다시 돌려'라고 하면 다시 켭니다.")


if __name__ == "__main__":
    main()
