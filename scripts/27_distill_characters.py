"""인물 참고 자료 1단계: 캐릭터 카드 자료에서 인물 유형의 틀만 뽑는다.

입력: data/records/jaicards_bl.jsonl(전부), data/records/jaicards_male.jsonl(대화 수가 많은 순으로 일부). 일반 등급만 쓴다.
출력: data/options/char_patterns.jsonl  (한 줄에 유형 하나: type, background, lack, secret, voice)
- Claude Code(claude -p, Haiku)에게 카드 40장씩 보여 주고, 이름과 원작 고유 설정을 뺀 추상적인 틀만 한국어로 받는다.
- 미성년으로 보이는 인물, 성적인 내용이 중심인 카드는 건너뛰게 한다.
- 이미 처리한 묶음은 건너뛴다(다시 실행하면 이어서 한다).
실행: python3 scripts/27_distill_characters.py
"""
import json
import os
import re
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REC = ROOT / "data" / "records"
OUT = ROOT / "data" / "options" / "char_patterns.jsonl"
DONE = ROOT / "data" / "options" / "char_patterns.done"
BATCH, MALE_TOP, MODEL = 40, 436, "haiku"

SYSTEM = "너는 이야기 자료를 정리하는 편집자다. 요청받은 JSON만 출력한다."
PROMPT = """아래는 롤플레이용 캐릭터 카드의 요약이다. 각 카드에서 '성인 남성 인물의 유형 틀'만 뽑아 한국어 JSON 배열로 출력해라.

규칙
- 이름, 작품 이름, 지명, 원작의 고유 설정은 절대 옮기지 않는다. 어느 이야기에나 쓸 수 있는 일반적인 표현으로 바꾼다.
- 학생이거나 스무 살 미만으로 보이는 인물, 성적인 내용이 중심인 카드, 인물 설명이 거의 없는 카드는 건너뛴다.
- 성적인 표현은 쓰지 않는다.
- 카드 하나에 항목 하나. 쓸 만한 카드만 고른다(절반 이하여도 된다).

항목의 형식
{"type": "유형 한마디(예: 무뚝뚝한 경호원)", "background": "지금의 성격이 된 배경 한 문장", "lack": "결핍이나 약점 한 구절", "secret": "숨기는 것 한 구절", "voice": "말투의 특징 한 구절"}

출력은 JSON 배열 하나뿐이다. 설명을 붙이지 않는다.

카드
"""


def load():
    cards = []
    with open(REC / "jaicards_bl.jsonl", encoding="utf-8") as fh:
        for line in fh:
            cards.append(json.loads(line))
    with open(REC / "jaicards_male.jsonl", encoding="utf-8") as fh:
        male = [json.loads(l) for l in fh]
    def cnt(r):
        try:
            return int(r.get("message_count") or 0)
        except (TypeError, ValueError):
            return 0
    male.sort(key=lambda r: -cnt(r))
    cards += male[:MALE_TOP]
    out = []
    for r in cards:
        if r.get("adult"):
            continue
        desc = re.sub(r"\s+", " ", (r.get("description") or "") + " " + (r.get("personality") or "")).strip()
        if len(desc) < 120:
            continue
        out.append("- 태그: {} / 설명: {}".format(", ".join((r.get("tags") or [])[:6]), desc[:700]))
    return out


def ask(text):
    env = dict(os.environ)
    env.pop("ANTHROPIC_API_KEY", None)
    wd = Path(tempfile.gettempdir()) / "bl-viewer-claude"
    wd.mkdir(exist_ok=True)
    cmd = ["claude", "-p", "--model", MODEL, "--output-format", "json", "--tools", "", "--no-session-persistence",
           "--strict-mcp-config", "--setting-sources", "", "--disable-slash-commands", "--system-prompt", SYSTEM]
    r = subprocess.run(cmd, input=text.encode("utf-8"), capture_output=True, cwd=str(wd), env=env, timeout=400, check=False)
    d = json.loads(r.stdout.decode("utf-8", "replace"))
    res = d.get("result") or ""
    return json.loads(res[res.index("["):res.rindex("]") + 1])


def work(job):
    i, chunk = job
    try:
        items = ask(PROMPT + "\n".join(chunk))
    except Exception as e:  # noqa: BLE001 — 묶음 하나의 실패로 전체가 멈추지 않게 한다. 다시 실행하면 이 묶음만 다시 한다.
        print(f"묶음 {int(i):d} 실패: {e.__class__.__name__}", flush=True)
        return i, None
    keep = [x for x in items if isinstance(x, dict) and x.get("type") and x.get("lack")]
    print(f"묶음 {int(i):d}: {len(keep):d}개", flush=True)
    return i, keep


def main():
    cards = load()
    done = set()
    if DONE.exists():
        with open(DONE, encoding="utf-8") as fh:
            done = {int(x) for x in fh.read().split()}
    jobs = [(i, cards[s:s + BATCH]) for i, s in enumerate(range(0, len(cards), BATCH)) if i not in done]
    print(f"카드 {len(cards):d}장, 남은 묶음 {len(jobs):d}개", flush=True)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(4) as ex:
        for i, keep in ex.map(work, jobs):
            if keep is None:
                continue
            with open(OUT, "a", encoding="utf-8") as f:
                f.writelines(json.dumps({k: str(x.get(k) or "")[:120] for k in ("type", "background", "lack", "secret", "voice")}, ensure_ascii=False) + "\n" for x in keep)
            with open(DONE, "a", encoding="utf-8") as f:
                f.write(f"{int(i):d}\n")
    print("끝")


if __name__ == "__main__":
    main()
