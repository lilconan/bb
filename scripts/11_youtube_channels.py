#!/usr/bin/env python3
"""3단계-1: 경쟁 유튜브 채널을 확인하고, 채널별 전체 영상의 메타데이터를 받는다.

- YouTube Data API v3 공식 경로만 쓴다(키: .env 의 YOUTUBE_API_KEY).
- 채널 확인: 핸들을 아는 채널은 channels.list(forHandle, 1유닛), 모르는 채널은 search.list(하루 100회 별도 한도).
- 영상 목록: 업로드 재생목록(playlistItems.list, 50개씩 1유닛) → videos.list(50개씩 1유닛).
- 저장: data/records/youtube_videos.jsonl, 연령 제한 영상은 data/adult/youtube_videos.jsonl
- 채널 확인 결과: data/youtube/channels.json (사람이 검토할 수 있게 후보도 남긴다)
- 썸네일 이미지는 받지 않는다. 영상 파일도 받지 않는다.
- 통계(조회수 등)는 YouTube API 정책상 30일 안에 갱신하거나 지워야 한다. 이 스크립트를 다시 실행하면 갱신된다.

실행:
  python3 scripts/11_youtube_channels.py            # 채널 확인 + 영상 메타데이터
  python3 scripts/11_youtube_channels.py --resolve  # 채널 확인만
"""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, PoliteSession, RecordWriter, StopCollection, now_iso, save_raw

ROOT = Path(__file__).resolve().parent.parent
OUT = DATA / "youtube"
API = "https://www.googleapis.com/youtube/v3"

# (이름, 알려진 핸들 또는 None, 유형)
SEEDS = [
    # 한국어 AI 드라마 시리즈
    ("CLIFF STUDIO", "@watchcliff.official", "ko_series"),
    ("DIRTY PLAY", "@dirtyplay_bl", "ko_series"),
    ("Late Blue Night", "@latebluenight", "ko_series"),
    ("MORAK STUDIO", None, "ko_series"),
    ("XEFTLAS", None, "ko_series"),
    ("MOVEND Studios", None, "ko_series"),
    ("lulalula BL", "@lulalula_bl", "ko_series"),
    ("ODD:ONE STUDIO", "@oddonestudio", "ko_series"),
    ("ONGI", None, "ko_series"),
    ("BELLSCENE", None, "ko_series"),
    ("BirthdayOEE#Red", None, "ko_series"),
    ("블러시 BLUSH", None, "ko_series"),
    ("Peach & Dream Studio", None, "ko_series"),
    ("딸기파이", None, "ko_series"),
    ("FLENTIVE", None, "ko_series"),
    ("DEFIANCE", None, "ko_series"),
    ("FANTAMANTIC", None, "ko_series"),
    ("Nocturne", None, "ko_series"),
    ("BLUEROOM", None, "ko_series"),
    # 영어 낭독형 장편
    ("Midnight Love Stories", None, "en_longform"),
    ("Milo & Luca", None, "en_longform"),
    ("Twisted BL Tales", None, "en_longform"),
    ("Sweet Kiss Drama", None, "en_longform"),
    ("Yoryn Author", None, "en_longform"),
    ("MightBeBlueLove", None, "en_longform"),
    ("DramaNova", "@dramanova-j1e", "en_longform"),
    ("BL Romance", "@blromancestories009", "en_longform"),
    ("Halo Verse", None, "en_longform"),
    ("Hidden Love", None, "en_longform"),
    ("Moonlit Bl", None, "en_longform"),
    ("DD FILM AI", None, "en_longform"),
    ("Moonlit Devotion Stories", None, "en_longform"),
    ("Veynora", None, "en_longform"),
    ("Omegaverse Tales Studio", None, "en_longform"),
    ("BL Story Vault", None, "en_longform"),
    ("Best Ratikorn Channel", None, "en_longform"),
    # 중국어 단편
    ("Lin Jiashu", "@LinJiashuOfficial", "zh_short"),
]

# 음악만 나오는 영상(OST, 뮤직비디오, 플레이리스트)은 스토리가 없으므로 저장하지 않는다(2026-12-17 사용자 지시).
MUSIC = re.compile(r"\bOST\b|theme song|official audio|lyrics|가사|\bMV\b|music video|playlist|플레이리스트", re.IGNORECASE)

BL_HINT = re.compile(r"\bBL\b|boys?'? ?love|omegaverse|오메가버스|가이드버스|센티넬|yaoi|danmei|耽美|ボーイズラブ|alpha|omega|\bM/M\b|gay", re.IGNORECASE)


def norm(s):
    s = unicodedata.normalize("NFKC", s or "").lower()
    return re.sub(r"[^0-9a-z가-힣ぁ-んァ-ン一-龥]", "", s)


def load_key():
    with open(ROOT / ".env", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line.startswith("YOUTUBE_API_KEY="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    sys.exit(".env 에 YOUTUBE_API_KEY 가 없습니다.")


class YT:
    def __init__(self, key):
        self.s = PoliteSession(min_interval=0.4, max_interval=0.9)
        self.key = key
        self.units = 0
        self.searches = 0

    def get(self, method, **params):
        r = self.s.get(f"{API}/{method}", params=params, headers={"X-Goog-Api-Key": self.key})
        if method == "search":
            self.searches += 1
        else:
            self.units += 1
        j = r.json()
        if not r.ok:
            reason = ((j.get("error") or {}).get("errors") or [{}])[0].get("reason", "")
            if reason in ("quotaExceeded", "dailyLimitExceeded", "rateLimitExceeded"):
                raise StopCollection(f"YouTube API 할당량 초과({reason})")
            raise RuntimeError("{} HTTP {}: {}".format(method, r.status_code, json.dumps(j.get("error"), ensure_ascii=False)[:300]))
        return j


def channel_summary(item):
    sn, st = item["snippet"], item.get("statistics", {})
    return {
        "channel_id": item["id"],
        "title": sn.get("title"),
        "handle": sn.get("customUrl"),
        "country": sn.get("country"),
        "description": (sn.get("description") or "")[:500],
        "published_at": sn.get("publishedAt"),
        "subscribers": int(st["subscriberCount"]) if st.get("subscriberCount") else None,
        "video_count": int(st.get("videoCount", 0)),
        "view_count": int(st.get("viewCount", 0)),
        "uploads_playlist": item.get("contentDetails", {}).get("relatedPlaylists", {}).get("uploads"),
    }


def resolve(yt):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "channels.json"
    done = {}
    if path.exists():
        with open(path, encoding="utf-8") as fh:
            done = json.load(fh)
    for name, handle, group in SEEDS:
        if name in done and done[name].get("status") in ("resolved", "unresolved", "excluded"):
            continue
        entry = {"seed_name": name, "group": group, "checked_at": now_iso()}
        item = None
        if handle:
            j = yt.get("channels", part="snippet,statistics,contentDetails", forHandle=handle)
            if j.get("items"):
                item = j["items"][0]
                entry["method"] = "handle"
        if item is None:
            j = yt.get("search", part="snippet", q=name, type="channel", maxResults=5)
            cands = [{"channel_id": x["id"]["channelId"], "title": x["snippet"]["title"]} for x in j.get("items", [])]
            entry["search_candidates"] = cands
            exact = [c for c in cands if norm(c["title"]) == norm(name)]
            loose = [c for c in cands if norm(name) in norm(c["title"]) or norm(c["title"]) in norm(name)]
            pick = (exact or loose or [None])[0]
            if pick:
                j2 = yt.get("channels", part="snippet,statistics,contentDetails", id=pick["channel_id"])
                if j2.get("items"):
                    item = j2["items"][0]
                    entry["method"] = "search_exact" if exact else "search_partial"
        if item:
            entry.update(channel_summary(item))
            entry["status"] = "resolved"
        else:
            entry["status"] = "unresolved"
        done[name] = entry
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(done, fh, ensure_ascii=False, indent=1)
        print("[채널] {:<26} → {} {}".format(name, entry["status"], ("{} ({}, 구독 {}, 영상 {})".format(entry.get("title"), entry.get("method"), entry.get("subscribers"), entry.get("video_count"))) if item else ""), flush=True)
    return done


def iso_duration(d):
    m = re.match(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", d or "")
    if not m:
        return None
    dd, h, mi, s = (int(x) if x else 0 for x in m.groups())
    return dd * 86400 + h * 3600 + mi * 60 + s


def video_type(sec):
    if sec is None:
        return "unknown"
    if sec <= 60:
        return "short_60s"
    if sec < 180:
        return "clip_trailer"
    if sec <= 15 * 60:
        return "episode"
    return "longform"


def collect_videos(yt, channels):
    writer = RecordWriter("youtube_videos")
    per_channel = {}
    for name, ch in channels.items():
        if ch.get("status") != "resolved" or not ch.get("uploads_playlist"):
            continue
        ids, token = [], None
        while True:
            params = {"part": "contentDetails", "playlistId": ch["uploads_playlist"], "maxResults": 50}
            if token:
                params["pageToken"] = token
            j = yt.get("playlistItems", **params)
            ids += [it["contentDetails"]["videoId"] for it in j.get("items", [])]
            token = j.get("nextPageToken")
            if not token:
                break
        saved = 0
        for i in range(0, len(ids), 50):
            batch = ids[i:i + 50]
            j = yt.get("videos", part="snippet,contentDetails,statistics,status", id=",".join(batch))
            save_raw("youtube", "videos_{}_{:04d}.json".format(ch["channel_id"], int(i // 50)), json.dumps(j, ensure_ascii=False), f"{API}/videos")
            for v in j.get("items", []):
                sn, cd, st = v["snippet"], v["contentDetails"], v.get("statistics", {})
                if MUSIC.search(sn.get("title") or ""):
                    continue
                sec = iso_duration(cd.get("duration"))
                age_restricted = (cd.get("contentRating") or {}).get("ytRating") == "ytAgeRestricted"
                text = " ".join([sn.get("title") or "", sn.get("description") or "", " ".join(sn.get("tags") or [])])
                rec = {
                    "source_id": v["id"],
                    "url": "https://www.youtube.com/watch?v={}".format(v["id"]),
                    "age_rating": "age_restricted" if age_restricted else "general",
                    "channel_seed": name,
                    "channel_group": ch["group"],
                    "channel_id": sn.get("channelId"),
                    "channel_title": sn.get("channelTitle"),
                    "title": sn.get("title"),
                    "description": sn.get("description"),
                    "tags": sn.get("tags") or [],
                    "published_at": sn.get("publishedAt"),
                    "duration_sec": sec,
                    "video_type": video_type(sec),
                    "definition": cd.get("definition"),
                    "has_caption": cd.get("caption") == "true",
                    "default_language": sn.get("defaultLanguage"),
                    "default_audio_language": sn.get("defaultAudioLanguage"),
                    "made_for_kids": (v.get("status") or {}).get("madeForKids"),
                    "views": int(st["viewCount"]) if st.get("viewCount") else None,
                    "likes": int(st["likeCount"]) if st.get("likeCount") else None,
                    "comments": int(st["commentCount"]) if st.get("commentCount") else None,
                    "bl_hint": bool(BL_HINT.search(text)),
                    "stats_fetched_at": now_iso(),
                }
                if writer.write(rec, adult=age_restricted):
                    saved += 1
        per_channel[name] = {"videos_listed": len(ids), "saved_new": saved}
        print(f"[영상] {name:<26} 목록 {len(ids):4d}편, 새로 저장 {int(saved):4d}편", flush=True)
    return writer, per_channel


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--resolve", action="store_true", help="채널 확인만 한다")
    a = ap.parse_args()
    yt = YT(load_key())
    try:
        channels = resolve(yt)
        if a.resolve:
            return
        writer, per = collect_videos(yt, channels)
        writer.close({"api_units": yt.units, "searches": yt.searches, "per_channel": per})
    except StopCollection as e:
        print("중단:", e)
    finally:
        print(f"사용량: 일반 할당량 {int(yt.units):d}유닛, 검색 {int(yt.searches):d}회")


if __name__ == "__main__":
    main()
