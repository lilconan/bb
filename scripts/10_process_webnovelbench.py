#!/usr/bin/env python3
"""webnovelbench 자료에서 미리 추출되어 있는 플롯 요소만 남기고, 소설 본문은 버린다.

입력: data/downloads/webnovelbench/full_novel_data.json (Hugging Face Oedon42/webnovelbench, CC BY-NC-SA 4.0)
출력: data/records/webnovelbench.jsonl

원본에는 작품마다 연속된 10개 회차의 본문(chapters)과, 회차별로 추출해 둔 구성 요소(novel_info),
평가 결과(novel_score)가 들어 있다. 본문은 수집 대상이 아니므로 저장하지 않는다.
중국어 웹소설이며 BL 전용 자료가 아니다.

실행: python3 -I scripts/10_process_webnovelbench.py
"""
import json
import site
import sys
from pathlib import Path

sys.path.append(site.getusersitepackages())
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, LOGS, RECORDS, now_iso  # noqa: E402

SRC = DATA / "downloads" / "webnovelbench" / "full_novel_data.json"


def main():
    if not SRC.exists():
        sys.exit("원본 파일이 없습니다: %s" % SRC)
    RECORDS.mkdir(parents=True, exist_ok=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    stamp = now_iso()
    with open(SRC, encoding="utf-8") as f:
        novels = json.load(f)
    kept = 0
    with open(RECORDS / "webnovelbench.jsonl", "w", encoding="utf-8") as out:
        for i, novel in enumerate(novels):
            info = novel.get("novel_info") or []
            if not info:
                continue
            out.write(json.dumps({
                "source": "webnovelbench",
                "source_id": "wnb-%05d" % i,
                "url": "https://huggingface.co/datasets/Oedon42/webnovelbench",
                "dataset": "Oedon42/webnovelbench (CC BY-NC-SA 4.0)",
                "collected_at": stamp,
                "age_rating": "unrated",
                "adult": False,
                "lang": "zh",
                "title": novel.get("novel"),
                "chapter_components": info,
                "chapter_scores": novel.get("novel_score") or [],
            }, ensure_ascii=False) + "\n")
            kept += 1
    summary = {"source": "webnovelbench", "total": len(novels), "kept": kept, "finished_at": now_iso()}
    with open(LOGS / "webnovelbench.stats.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(summary, ensure_ascii=False) + "\n")
    print("완료:", json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
