#!/usr/bin/env python3
"""3단계-2: Gemini API에 유튜브 영상 주소를 넣어 줄거리·캐릭터·세계관·구조를 추출한다.

- 공개 영상의 주소만 넘기며, 영상을 내려받지 않는다(Gemini가 화면과 음성을 직접 읽는다).
- 키: .env 의 GEMINI_API_KEY
- 결과: data/records/youtube_story.jsonl (연령 제한 영상은 data/adult/youtube_story.jsonl)
- 원 응답: data/raw/gemini/

실행:
  python3 scripts/12_gemini_extract.py --ids VIDEO_ID [VIDEO_ID ...]   # 지정한 영상만
  python3 scripts/12_gemini_extract.py --model gemini-3.8-flash --ids ...
"""
import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (
    ADULT,
    RECORDS,
    PoliteSession,
    RecordWriter,
    StopCollection,
    now_iso,
    save_raw,
)

ROOT = Path(__file__).resolve().parent.parent
API = "https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent"

PROMPT = """너는 BL(보이즈 러브) 숏드라마의 서사 구조를 분석하는 사람이다. 이 영상의 화면, 화면 자막, 음성을 모두 보고 아래 JSON 하나만 출력한다.

규칙
- 모든 값은 한국어로 쓴다. 고유명사(작품명, 인물 이름)는 영상에 나온 표기를 따른다.
- 대사를 길게 옮기지 말고 자기 말로 요약한다. 인용이 꼭 필요하면 한 문장 이내로 한다.
- 영상에서 확인되지 않는 내용은 지어내지 말고 null 또는 빈 목록으로 둔다.
- 시간(t, at)은 "분:초" 형식으로 쓴다. position_pct는 반전이 영상 전체 길이의 몇 % 지점인지 정수로 쓴다.
- role은 "공", "수", "라이벌", "조력자", "기타" 가운데 하나다. 공·수가 드러나지 않으면 "미상"으로 쓴다.
- type에는 캐릭터 유형을 한국 BL 용어로 짧게 쓴다(예: 집착공, 다정공, 냉혈공, 상처수, 강수, 능력수).
- video_type: 한 회차의 본편이면 "본편", 예고편·티저면 "트레일러", 장면 하나를 자른 짧은 영상이면 "클립", 여러 회차를 이어 붙였으면 "몰아보기", 그 밖에는 "기타".
- 형식(format): "실사형 AI 드라마", "애니메이션풍", "정지 이미지+낭독", "뮤직비디오형", "기타" 가운데 하나.

{
  "series": "", "episode": null, "video_type": "", "format": "",
  "narration": "있음|없음", "dialogue_audio": "있음|없음", "onscreen_text": "있음|없음",
  "logline": "한 문장 요약",
  "summary": "3~6문장 줄거리",
  "world": {"type": "현대/사극/판타지/오메가버스/가이드버스/아포칼립스 등", "rule_one_line": "", "taboo_or_obstacle": ""},
  "characters": [{"name": "", "role": "", "type": "", "surface": "겉으로 보이는 모습", "want": "원하는 것", "lack": "결핍", "secret": "숨긴 것"}],
  "relationship": {"start": "관계의 시작 상태", "obstacle": "", "turning_point": "", "end_state": "영상 끝의 관계"},
  "hook": {"type": "질문형|반전 선언|인용구|액션|분위기|기타", "first_3_seconds": "첫 3초에 보이는 것", "line": "첫 대사나 자막(있으면)"},
  "beats": [{"t": "0:00", "type": "훅|기|승|전|결|버튼", "what": ""}],
  "twist": {"at": null, "position_pct": null, "what": null, "foreshadow": null},
  "tropes": ["영어 트로프 이름(예: enemies_to_lovers, slow_burn, hurt_comfort)"],
  "ending": "해피|새드|열린 결말|클리프행어",
  "last_shot": "마지막 장면",
  "why_it_works": "이 영상이 시청자를 붙잡는 이유 1~2문장"
}"""


def load_key():
    with open(ROOT / ".env", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line.startswith("GEMINI_API_KEY="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    sys.exit(".env 에 GEMINI_API_KEY 가 없습니다.")


def load_videos():
    vids = {}
    for folder in (RECORDS, ADULT):
        p = folder / "youtube_videos.jsonl"
        if p.exists():
            with open(p, encoding="utf-8") as fh:
                for line in fh:
                    r = json.loads(line)
                    vids[r["source_id"]] = r
    return vids


def extract(session, key, model, video, media_resolution=None):
    body = {
        "contents": [{"parts": [
            {"file_data": {"file_uri": video["url"], "mime_type": "video/*"}},
            {"text": PROMPT},
        ]}],
        "generationConfig": {"responseMimeType": "application/json", "temperature": 0.2},
    }
    if media_resolution:
        body["generationConfig"]["mediaResolution"] = media_resolution
    t0 = time.time()
    r = session.post(API % model, json=body, headers={"x-goog-api-key": key}, timeout=600)
    j = r.json()
    save_raw("gemini", "{}_{}.json".format(video["source_id"], model), json.dumps(j, ensure_ascii=False), API % model)
    if not r.ok:
        return None, {"http": r.status_code, "error": (j.get("error") or {}).get("message", "")[:300], "seconds": round(time.time() - t0)}
    text = "".join(p.get("text", "") for p in (j.get("candidates") or [{}])[0].get("content", {}).get("parts", []))
    usage = j.get("usageMetadata", {})
    meta = {"http": 200, "seconds": round(time.time() - t0), "prompt_tokens": usage.get("promptTokenCount"), "output_tokens": usage.get("candidatesTokenCount")}
    try:
        return json.loads(text), meta
    except ValueError:
        meta["parse_error"] = text[:300]
        return None, meta


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", nargs="+", required=True)
    ap.add_argument("--model", default="gemini-3.8-flash")
    ap.add_argument("--media-resolution", default=None, help="예: MEDIA_RESOLUTION_LOW")
    a = ap.parse_args()
    key, vids = load_key(), load_videos()
    session = PoliteSession(min_interval=4, max_interval=6, timeout=600)
    writer = RecordWriter("youtube_story")
    for vid in a.ids:
        v = vids.get(vid)
        if not v:
            print("목록에 없는 영상:", vid)
            continue
        try:
            story, meta = extract(session, key, a.model, v, a.media_resolution)
        except StopCollection as e:
            print("중단:", e)
            break
        print("\n=== {} | {} | {}s ===".format(v["channel_seed"], v["title"][:60], v["duration_sec"]))
        print("호출 정보:", json.dumps(meta, ensure_ascii=False))
        if story is None:
            continue
        rec = {
            "source_id": vid, "url": v["url"], "age_rating": v["age_rating"],
            "channel_seed": v["channel_seed"], "channel_group": v["channel_group"], "title": v["title"],
            "duration_sec": v["duration_sec"], "views": v["views"], "model": a.model,
            "extracted_at": now_iso(), "tokens": {"prompt": meta.get("prompt_tokens"), "output": meta.get("output_tokens")},
            "story": story,
        }
        writer.write(rec, adult=v["adult"])
        print(json.dumps(story, ensure_ascii=False, indent=1))
    print("\n요약:", json.dumps(writer.close({"model": a.model}), ensure_ascii=False))


if __name__ == "__main__":
    main()
