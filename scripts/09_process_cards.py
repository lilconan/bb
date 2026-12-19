#!/usr/bin/env python3
"""내려받은 캐릭터 카드 묶음에서 남남 로맨스 카드와 남성 캐릭터 카드를 추려 등급별로 저장한다.

입력
- data/downloads/jaicards/extracted/ (Hugging Face AUTOMATIC/jaicards 의 cards-js.7z 를 푼 폴더)
- data/downloads/chub-cards/chub_cards.parquet, data/downloads/chub-cards-zh/chub_cards_cn.parquet

출력 (성인 표시가 있는 카드는 data/adult/, 나머지는 data/records/)
- jaicards_bl.jsonl, hf_chub_bl.jsonl : 남남 로맨스 표시가 있는 카드
- jaicards_male.jsonl, hf_chub_male.jsonl : 남남 로맨스 표시는 없지만 남성 캐릭터로 표시된 카드

저장하지 않는 카드
- 미성년 관련 표시가 있거나, 설정 글에 18세 미만의 나이가 적힌 카드
- 실존 인물을 다룬 카드
- 이미지(이 묶음에는 이미지가 없다)와 제작자 계정 이름

실행: python3 -I scripts/09_process_cards.py
"""
import json
import os
import re
import site
import sys
from pathlib import Path

sys.path.append(site.getusersitepackages())
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ADULT, DATA, LOGS, RECORDS, minor_risk, now_iso

JAI_DIR = DATA / "downloads" / "jaicards" / "extracted"
CHUB_FILES = [
    ("hf_chub", DATA / "downloads" / "chub-cards" / "chub_cards.parquet", "raincandy-u/chub-ai-cards"),
    ("hf_chub", DATA / "downloads" / "chub-cards-zh" / "chub_cards_cn.parquet", "raincandy-u/chub-ai-cards-zh"),
]

# 남남 로맨스임을 나타내는 표기 (태그와 설정 글에서 찾는다)
BL_TAG = re.compile(r"\bmlm\b|\bm/m\b|\bmxm\b|yaoi|\bgay\b|\bbl\b|boys?'? ?love|achillean|danmei|耽美|男同|ボーイズラブ|腐向", re.IGNORECASE)
BL_TEXT = re.compile(
    r"\bmlm\b|\bm/m\b|\bmxm\b|yaoi|\bgay\b|boys?'? ?love|male ?(user|pov|reader)|\{\{user\}\} is (a |an )?(male|man|guy|boy)|耽美|男同",
    re.IGNORECASE,
)
MALE_TAG = re.compile(r"^(male|malepov|man|men|boy|husband|boyfriend)$|男性|男主", re.IGNORECASE)
REAL_TAG = re.compile(r"^(real|celebrity|real person|irl|rpf)$", re.IGNORECASE)
NSFW_TAG = re.compile(r"nsfw|smut|explicit|18\+|r-?18|porn|erotic", re.IGNORECASE)
# 설정 글에 적힌 나이 (예: "17 years old", "age: 16")
AGE = re.compile(
    r"\bage[ds]?\b[^a-zA-Z0-9]{0,8}(\d{1,2})\b(?![\d+%])"
    r"|\b(\d{1,2})\s*-?\s*(?:years?[\s-]old(?!er)|yrs?\.?[\s-]old|y\.?/?o\.?\b)"
    r"|(\d{1,2})\s*(?:歳|岁|세|살)"
    r"|\b(five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen)[\s-]years?[\s-]old",
    re.IGNORECASE,
)


def under_18(text):
    for m in AGE.finditer(text or ""):
        num = next((g for g in m.groups() if g), None)
        if num is None:
            continue
        if not num.isdigit() or int(num) < 18:  # 글자로 적힌 나이는 모두 18세 미만이다
            return True
    return False


class Out:
    def __init__(self, name):
        self.name = name
        self.files = {}
        self.counts = {"general": 0, "adult": 0}

    def write(self, record, adult):
        folder = ADULT if adult else RECORDS
        key = "adult" if adult else "general"
        if key not in self.files:
            folder.mkdir(parents=True, exist_ok=True)
            # 기록을 다 쓸 때까지 열어 두고 close()에서 닫는다
            self.files[key] = open(folder / f"{self.name}.jsonl", "w", encoding="utf-8")  # noqa: SIM115
        self.files[key].write(json.dumps(record, ensure_ascii=False) + "\n")
        self.counts[key] += 1

    def close(self):
        for f in self.files.values():
            f.close()


def classify(tags, texts):
    """('bl' | 'male' | None, 사유)를 돌려준다."""
    if any(BL_TAG.search(t) for t in tags):
        return "bl", "tag"
    if any(MALE_TAG.search(t.strip()) for t in tags):
        if BL_TEXT.search(" \n ".join(texts)):
            return "bl", "text"
        return "male", "tag"
    return None, ""


def process_jaicards(stamp):
    counts = {"total": 0, "skipped_not_male": 0, "dropped_minor": 0, "dropped_real_person": 0, "private": 0}
    outs = {"bl": Out("jaicards_bl"), "male": Out("jaicards_male")}
    if not JAI_DIR.exists():
        print("jaicards 폴더가 없어서 건너뜁니다:", JAI_DIR)
        return counts
    for dirpath, _dirs, files in os.walk(JAI_DIR):
        for name in files:
            if not name.endswith(".json"):
                continue
            counts["total"] += 1
            with open(os.path.join(dirpath, name), encoding="utf-8") as f:
                card = json.load(f)
            d = card.get("data") or {}
            ex = (d.get("extensions") or {}).get("janitorai-export") or {}
            tags = [str(t) for t in (d.get("tags") or [])]
            if ex.get("is_public") is False:
                counts["private"] += 1
                continue
            if any(REAL_TAG.search(t.strip()) for t in tags):
                counts["dropped_real_person"] += 1
                continue
            texts = [d.get("name") or "", d.get("description") or "", d.get("personality") or "", d.get("scenario") or "",
                     d.get("first_mes") or "", d.get("creator_notes") or "", d.get("mes_example") or "",
                     d.get("system_prompt") or ""] + [str(g) for g in (d.get("alternate_greetings") or [])]
            kind, reason = classify(tags, texts)
            if kind is None:
                counts["skipped_not_male"] += 1
                continue
            adult = ex.get("is_nsfw") is not False  # 표시가 없으면 성인으로 본다
            if minor_risk(tags + texts, adult) or under_18(" \n ".join(texts)):
                counts["dropped_minor"] += 1
                continue
            stats = ex.get("stats") or {}
            outs[kind].write({
                "source": f"jaicards_{kind}",
                "source_id": ex.get("id") or name[:-5],
                "url": "https://huggingface.co/datasets/AUTOMATIC/jaicards",
                "dataset": "AUTOMATIC/jaicards (cards-js.7z, 2024-02)",
                "collected_at": stamp,
                "age_rating": "nsfw" if adult else "general",
                "adult": adult,
                "bl_marker": reason if kind == "bl" else "",
                "name": d.get("name"),
                "tags": tags,
                "description": d.get("description"),
                "personality": d.get("personality"),
                "scenario": d.get("scenario"),
                "first_mes": d.get("first_mes"),
                "mes_example": d.get("mes_example"),
                "alternate_greetings": d.get("alternate_greetings") or [],
                "creator_notes": d.get("creator_notes"),
                "created_at": ex.get("created_at"),
                "chat_count": stats.get("chat"),
                "message_count": stats.get("message"),
            }, adult)
            if counts["total"] % 40000 == 0:
                print("jaicards 진행: {:d}건".format(int(counts["total"])), flush=True)
    for kind, out in outs.items():
        out.close()
        counts[f"{kind}_general"] = out.counts["general"]
        counts[f"{kind}_adult"] = out.counts["adult"]
    return counts


def parse_list(value):
    if value is None:
        return []
    if isinstance(value, (list, tuple)):
        return [str(v) for v in value]
    s = str(value).strip()
    if s.startswith("["):
        try:
            return [str(v) for v in json.loads(s)]
        except ValueError:
            try:
                import ast
                return [str(v) for v in ast.literal_eval(s)]
            except (ValueError, SyntaxError):
                pass
    return [t.strip() for t in s.split(",") if t.strip()]


def process_chub(stamp):
    import pyarrow.parquet as pq

    counts = {"total": 0, "skipped_not_male": 0, "dropped_minor": 0, "dropped_real_person": 0, "nsfw_marked": 0}
    outs = {"bl": Out("hf_chub_bl"), "male": Out("hf_chub_male")}
    rows = []
    for _src, path, dataset in CHUB_FILES:
        if not path.exists():
            print("파일이 없어서 건너뜁니다:", path)
            continue
        for row in pq.read_table(path).to_pylist():
            row["_dataset"] = dataset
            rows.append(row)
    # 이 묶음은 성인 표시가 붙은 카드가 전체의 0.3%뿐이어서 표시를 믿을 수 없다(2026-12-13 집계: 10,567건 중 28건).
    # 계획에 정한 대로, 등급 표시가 없는 묶음은 전체를 성인 폴더에 둔다.
    for row in rows:
        counts["total"] += 1
        tags = parse_list(row.get("topics")) + parse_list(row.get("tags"))
        if any(REAL_TAG.search(t.strip()) for t in tags):
            counts["dropped_real_person"] += 1
            continue
        texts = [row.get("card_name") or "", row.get("tagline") or "", row.get("description") or "", row.get("personality") or "",
                 row.get("scenario") or "", row.get("first_mes") or "", row.get("creator_notes") or "", row.get("mes_example") or "",
                 row.get("system_prompt") or ""] + parse_list(row.get("alternate_greetings"))
        kind, reason = classify(tags, texts)
        if kind is None:
            counts["skipped_not_male"] += 1
            continue
        marked = bool(NSFW_TAG.search(" ".join(tags)))
        adult = True
        if marked:
            counts["nsfw_marked"] += 1
        if minor_risk(tags + texts, adult) or under_18(" \n ".join(texts)):
            counts["dropped_minor"] += 1
            continue
        outs[kind].write({
            "source": f"hf_chub_{kind}",
            "source_id": "{}:{}".format(row["_dataset"], row.get("id")),
            "url": "https://huggingface.co/datasets/{}".format(row["_dataset"]),
            "dataset": row["_dataset"],
            "collected_at": stamp,
            "age_rating": "nsfw" if marked else "unrated",
            "adult": adult,
            "bl_marker": reason if kind == "bl" else "",
            "name": row.get("card_name"),
            "tagline": row.get("tagline"),
            "tags": tags,
            "description": row.get("description"),
            "personality": row.get("personality"),
            "scenario": row.get("scenario"),
            "first_mes": row.get("first_mes"),
            "mes_example": row.get("mes_example"),
            "alternate_greetings": parse_list(row.get("alternate_greetings")),
            "creator_notes": row.get("creator_notes"),
            "created_at": row.get("createdAt"),
            "star_count": row.get("starCount"),
            "chat_count": row.get("nChats"),
            "token_count": row.get("nTokens"),
        }, adult)
    for kind, out in outs.items():
        out.close()
        counts[f"{kind}_general"] = out.counts["general"]
        counts[f"{kind}_adult"] = out.counts["adult"]
    return counts


def main():
    LOGS.mkdir(parents=True, exist_ok=True)
    stamp = now_iso()
    only = sys.argv[1] if len(sys.argv) > 1 else "all"  # all | jaicards | chub
    result = {"finished_at": None}
    if only in ("all", "jaicards"):
        result["jaicards"] = process_jaicards(stamp)
    if only in ("all", "chub"):
        result["hf_chub"] = process_chub(stamp)
    result["finished_at"] = now_iso()
    with open(LOGS / "cards.stats.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(result, ensure_ascii=False) + "\n")
    print("완료:", json.dumps(result, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
