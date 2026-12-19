#!/usr/bin/env python3
"""AO3 메타데이터 파일에서 M/M 분류 작품을 추려 등급별로 저장한다.

입력: data/downloads/ao3-meta/combined_metadata.jsonl (Hugging Face trentmkelly/archiveofourown-meta, CC BY-NC 4.0)
출력: data/records/ao3_meta.jsonl (일반 등급), data/adult/ao3_meta.jsonl (Explicit 또는 등급 미표시)

- 본문과 요약문은 원본 파일에 없으며, 제목과 태그만 다룬다.
- 미성년 관련 경고나 태그가 붙은 작품은 저장하지 않는다.
- 실존 인물을 다룬 작품(RPF)은 태그만 남기고, 인물 이름이 들어가는 항목(팬덤, 관계, 캐릭터, 제목)은 비운다.
- 작가 이름은 저장하지 않는다.

실행: python3 -I scripts/08_process_ao3_meta.py
"""
import json
import re
import site
import sys
from pathlib import Path

sys.path.append(site.getusersitepackages())
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ADULT, DATA, LOGS, RECORDS, minor_risk, now_iso

SRC = DATA / "downloads" / "ao3-meta" / "combined_metadata.jsonl"
RPF = re.compile(r"RPF|Real Person|\((Band|Musician|Musicians|Actor|Actors)\)|Bangtan|\bBTS\b|K-pop", re.IGNORECASE)


def field(md, *names):
    for n in names:
        v = md.get(n)
        if v:
            return v
    return ""


def split_tags(value):
    return [t.strip() for t in value.split(",") if t.strip()] if isinstance(value, str) else list(value or [])


def to_int(value):
    try:
        return int(str(value).replace(",", ""))
    except ValueError:
        return None


def main():
    if not SRC.exists():
        sys.exit(f"원본 파일이 없습니다: {SRC} (scripts/01_download_files.sh 를 먼저 실행하십시오.)")
    for folder in (RECORDS, ADULT, LOGS):
        folder.mkdir(parents=True, exist_ok=True)
    stamp = now_iso()
    counts = {"total": 0, "not_mm": 0, "dropped_minor": 0, "general": 0, "adult": 0, "rpf_names_removed": 0, "bad_line": 0}
    ratings = {}
    with open(SRC, encoding="utf-8") as src, \
            open(RECORDS / "ao3_meta.jsonl", "w", encoding="utf-8") as out_general, \
            open(ADULT / "ao3_meta.jsonl", "w", encoding="utf-8") as out_adult:
        for line in src:
            counts["total"] += 1
            try:
                row = json.loads(line)
            except ValueError:
                counts["bad_line"] += 1
                continue
            md = row.get("metadata") or {}
            category = field(md, "Category", "Categories")
            if "M/M" not in category:
                counts["not_mm"] += 1
                continue
            rating = field(md, "Rating", "Ratings") or "Not Rated"
            adult = rating in ("Explicit", "Not Rated")
            warnings = field(md, "Archive Warning", "Archive Warnings")
            tags = field(md, "Additional Tags", "Additional Tag")
            title = row.get("title") or ""
            if "Underage" in warnings or minor_risk([title, tags, warnings], adult):
                counts["dropped_minor"] += 1
                continue
            fandom = field(md, "Fandom", "Fandoms")
            relationship = field(md, "Relationship", "Relationships")
            characters = field(md, "Characters", "Character")
            is_rpf = bool(RPF.search(fandom))
            record = {
                "source": "ao3_meta",
                "source_id": row.get("id"),
                "url": "https://archiveofourown.org/works/{}".format(row.get("id")),
                "dataset": "trentmkelly/archiveofourown-meta (CC BY-NC 4.0)",
                "collected_at": stamp,
                "age_rating": rating,
                "adult": adult,
                "rpf": is_rpf,
                "title": "" if is_rpf else title,
                "category": split_tags(category),
                "fandoms": [] if is_rpf else split_tags(fandom),
                "relationships": [] if is_rpf else split_tags(relationship),
                "characters": [] if is_rpf else split_tags(characters),
                "additional_tags": split_tags(tags),
                "warnings": split_tags(warnings),
                "lang": field(md, "Language"),
                "published": field(md, "published"),
                "completed": field(md, "completed"),
                "chapters": field(md, "chapters"),
                "words": to_int(field(md, "words")),
            }
            if is_rpf:
                counts["rpf_names_removed"] += 1
            (out_adult if adult else out_general).write(json.dumps(record, ensure_ascii=False) + "\n")
            counts["adult" if adult else "general"] += 1
            ratings[rating] = ratings.get(rating, 0) + 1
            if counts["total"] % 2000000 == 0:
                print("진행: {:d}줄 처리, 일반 {:d}건, 성인 {:d}건".format(int(counts["total"]), int(counts["general"]), int(counts["adult"])), flush=True)
    counts["ratings"] = ratings
    counts["finished_at"] = now_iso()
    with open(LOGS / "ao3_meta.stats.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(counts, ensure_ascii=False) + "\n")
    print("완료:", json.dumps(counts, ensure_ascii=False))


if __name__ == "__main__":
    main()
