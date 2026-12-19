"""뷰어 화면 문구를 MD로 꺼내고(export), 고친 MD를 다시 넣는다(apply). 2026-12-19 사용자 요청.

다른 AI에게 문구 다듬기를 맡기기 위한 도구다. viewer/index.html 의 화면에 보이는 한국어 문구만 번호(T0001…)를 붙여 꺼낸다.
- 꺼내는 것: HTML 글자와 title·placeholder·aria-label 속성, 스크립트의 한국어 문자열(버튼, 안내, 오류, 토스트 등)
- 빼는 것: AI에게 보내는 지시문(…Prompt 함수, 다른 AI에게 넘기기 의뢰 글, "~한다."처럼 반말로 끝나는 지시 문장, prompt = [...] 묶음)
  선택지 이름과 칸 설명(data.js, options.js)은 넣지 않는다.

  python3 scripts/35_ui_copy.py export            → 작업/문구/화면 문구.md, 화면 문구.json(위치 기록)
  python3 scripts/35_ui_copy.py apply <고친 MD>    → 번호대로 viewer/index.html 에 넣는다(바뀐 것만, 바꾸기 전 확인)
  python3 scripts/35_ui_copy.py apply <고친 MD> --dry  → 넣지 않고 무엇이 바뀌는지만 보여 준다
"""
import difflib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "viewer" / "index.html"
OUT = ROOT / "작업" / "문구"
HANGUL = re.compile(r"[가-힣]")
# AI 지시문을 만드는 함수(이 안의 문자열은 화면에 보이지 않는다)
PROMPT_FUNCS = ("promptFor", "aiPrompt", "analyzePrompt", "dgChatPrompt", "dgTagPrompt", "dgExplainPrompt", "castPrompt", "dgJudgeText",
                "dgOptLines", "handoffA", "handoffB", "handoffC", "epPrompt", "revisePrompt", "syncPrompt")
PROMPT_SECTIONS = ("다른 AI에게 넘기기",)   # 이 구역(/* ---------- … ---------- */) 전체가 의뢰 글이다
VISIBLE_PLAIN = ("logline", "skeleton")   # 반말 개조식이지만 화면에 보이는 문장(한 줄 소개, 뼈대 표)
PLAIN_END = re.compile(r"(?<!니)(?<!까)다[.)\]]*\s*$")   # "~한다." "~쓴다" 처럼 반말로 끝나는 지시 문장


def scan_js(code, base):
    """자바스크립트에서 문자열 글자(따옴표 안)를 찾아 (시작, 끝, 따옴표, 원문) 을 돌려준다. 주석과 정규식은 건너뛴다."""
    out, i, n = [], 0, len(code)
    prev = ""   # 바로 앞의 의미 있는 글자(정규식인지 나눗셈인지 가리기)
    while i < n:
        c = code[i]
        if c in "\"'":
            j = i + 1
            while j < n and code[j] != c:
                j += 2 if code[j] == "\\" else 1
            out.append((base + i + 1, base + j, c, code[i + 1:j]))
            i = j + 1
            prev = c
            continue
        if c == "`":
            j = i + 1
            while j < n and code[j] != "`":
                j += 2 if code[j] == "\\" else 1
            i = j + 1
            prev = "`"
            continue
        if c == "/" and i + 1 < n and code[i + 1] == "/":
            j = code.find("\n", i)
            i = n if j < 0 else j
            continue
        if c == "/" and i + 1 < n and code[i + 1] == "*":
            j = code.find("*/", i + 2)
            i = n if j < 0 else j + 2
            continue
        if c == "/" and (prev == "" or prev in "(,=:[!&|?{};+-*%<>~^" or re.search(r"(return|typeof|case|in)\s*$", code[max(0, i - 8):i])):
            j, cls = i + 1, False
            while j < n and code[j] != "\n":
                if code[j] == "\\":
                    j += 2
                    continue
                if code[j] == "[":
                    cls = True
                elif code[j] == "]":
                    cls = False
                elif code[j] == "/" and not cls:
                    break
                j += 1
            i = j + 1
            prev = "/"
            continue
        if not c.isspace():
            prev = c
        i += 1
    return out


def decode(raw):
    return re.sub(r"\\(u[0-9a-fA-F]{4}|.)", lambda m: chr(int(m.group(1)[1:], 16)) if m.group(1)[0] == "u" and len(m.group(1)) == 5
                  else {"n": "\n", "t": "\t", "r": "\r"}.get(m.group(1), m.group(1)), raw)


def encode(text, quote):
    return text.replace("\\", "\\\\").replace(quote, "\\" + quote).replace("\n", "\\n")


def collect():
    s = SRC.read_text(encoding="utf-8")
    items = []
    regions = [(m.start(1), m.end(1)) for m in re.finditer(r"<script>(.*?)</script>", s, re.DOTALL)]
    styles = [(m.start(), m.end()) for m in re.finditer(r"<style>.*?</style>", s, re.DOTALL)]
    line_of = lambda off: s.count("\n", 0, off) + 1
    # 구역 이름: 스크립트의 /* ---------- 이름 ---------- 표시
    heads = [(m.start(), m.group(1).split(":")[0].split("(")[0].strip()) for m in re.finditer(r"/\* -{6,} (.+?)(?: -{6,}|\n)", s)]
    funcs = [(m.start(), m.group(1)) for m in re.finditer(r"\nfunction (\w+)\(", s)]

    def where(off):
        h = [name for p, name in heads if p < off]
        f = [name for p, name in funcs if p < off]
        return (h[-1] if h else "화면 구조"), (f[-1] if f else "")

    def in_regions(off, regs):
        return any(a <= off < b for a, b in regs)
    # 1) HTML 부분(스크립트·스타일 밖)
    for m in re.finditer(r">([^<>]*[가-힣][^<>]*)<", s):
        off = m.start(1)
        if in_regions(off, regions) or in_regions(off, styles):
            continue
        items.append({"kind": "html", "start": m.start(1), "end": m.end(1), "orig": m.group(1)})
    for m in re.finditer(r'\b(title|placeholder|aria-label|data-tip|alt)="([^"]*[가-힣][^"]*)"', s):
        off = m.start(2)
        if in_regions(off, regions) or in_regions(off, styles):
            continue
        items.append({"kind": "attr:" + m.group(1), "start": m.start(2), "end": m.end(2), "orig": m.group(2)})
    # 2) 스크립트의 문자열
    skipped = 0
    prompt_spans = [(m.start(), s.find('.join("\\n")', m.start())) for m in re.finditer(r"(?:prompt|lines|out) = \[", s)]
    for a, b in regions:
        for st, en, q, raw in scan_js(s[a:b], a):
            if not HANGUL.search(raw):
                continue
            sec, fn = where(st)
            text = decode(raw)
            if fn in PROMPT_FUNCS or sec in PROMPT_SECTIONS or (fn not in VISIBLE_PLAIN and PLAIN_END.search(re.sub(r"<[^>]+>", "", text))) or in_regions(st, [(x, y) for x, y in prompt_spans if y > x]):
                skipped += 1
                continue
            items.append({"kind": "js", "start": st, "end": en, "quote": q, "orig": raw})
    items.sort(key=lambda x: x["start"])
    for k, it in enumerate(items, 1):
        it["id"] = f"T{k:04d}"
        it["line"] = line_of(it["start"])
        it["section"], it["func"] = where(it["start"])
        if it["kind"] != "js":
            it["section"] = "화면 틀(HTML)"
            it["func"] = ""
        ln = s[s.rfind("\n", 0, it["start"]) + 1:s.find("\n", it["end"])]
        it["fragment"] = it["kind"] == "js" and bool(re.search(r"\+\s*$", s[max(0, it["start"] - 6):it["start"] - 1]) or re.match(r"\s*\+", s[it["end"] + 1:it["end"] + 6]))
        it["text"] = decode(it["orig"]) if it["kind"] == "js" else it["orig"]
        del ln
    return s, items, skipped


KIND = {"html": "화면 글자", "attr:title": "마우스를 올리면 뜨는 설명", "attr:placeholder": "입력칸 안내", "attr:aria-label": "읽어 주기용 이름",
        "attr:data-tip": "도움말", "attr:alt": "그림 설명", "js": "화면 문구"}


def export():
    _s, items, skipped = collect()
    OUT.mkdir(parents=True, exist_ok=True)
    md = ["# BL 뷰어 화면 문구", "",
          "이 파일은 뷰어 화면에 보이는 문구를 번호를 붙여 모은 것입니다. 다른 AI에게 다듬기를 맡길 때 아래 규칙을 함께 전달하세요.", "",
          "## 고치는 규칙", "",
          "1. 각 항목에서 `>` 로 시작하는 줄의 글만 고칩니다. `### [T0001] …` 제목 줄과 `- ` 로 시작하는 설명 줄은 그대로 둡니다.",
          "2. 항목을 지우거나, 순서를 바꾸거나, 새로 만들지 않습니다. 고칠 필요가 없으면 그대로 둡니다.",
          "3. 글 안의 HTML 태그(`<b>…</b>`, `<br>`, `<span …>` 등)와 `&amp;` 같은 표기는 지우거나 바꾸지 않습니다. 태그 안의 글만 고칩니다.",
          "4. '앞뒤에 다른 글이 붙음'이라고 적힌 항목은 코드에서 다른 글(이름, 숫자 등)과 이어 붙는 조각입니다. 조각 하나만 보고 문장을 완성하려 하지 말고, 끝의 띄어쓰기·조사·마침표를 바꾸지 않습니다.",
          "5. 여러 줄인 글은 줄마다 `> ` 로 시작합니다. 줄 수는 바꿔도 됩니다.",
          "6. 말투: 설명 문장은 '~합니다/~입니다', 버튼과 짧은 이름은 명사형으로 씁니다.", "",
          f"항목 {len(items)}개. AI에게 보내는 지시문 {skipped}개와 선택지 이름(data.js, options.js)은 넣지 않았습니다.", ""]
    sec = None
    for it in items:
        if it["section"] != sec:
            sec = it["section"]
            md += ["", f"## {sec}", ""]
        info = KIND.get(it["kind"], it["kind"])
        md.append(f"### [{it['id']}] {info}")
        if it["func"]:
            md.append(f"- 쓰이는 곳: {it['func']}()")
        if it["fragment"]:
            md.append("- 앞뒤에 다른 글이 붙음")
        md += ["> " + ln for ln in it["text"].strip().split("\n")]
        md.append("")
    (OUT / "화면 문구.md").write_text("\n".join(md), encoding="utf-8")
    (OUT / "화면 문구.json").write_text(json.dumps({"file": str(SRC.relative_to(ROOT)), "items": items}, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"{len(items)}개 → {OUT / '화면 문구.md'} (지시문 {skipped}개 뺌)")


def parse_md(text):
    got, cur = {}, None
    for line in text.split("\n"):
        m = re.match(r"###\s*\[(T\d{4})\]", line)
        if m:
            cur = m.group(1)
            got[cur] = []
            continue
        if cur and line.startswith(">"):
            got[cur].append(line[2:] if line.startswith("> ") else line[1:])
    return {k: "\n".join(v) for k, v in got.items()}


def apply(path, dry):
    meta = json.loads((OUT / "화면 문구.json").read_text(encoding="utf-8"))
    s = SRC.read_text(encoding="utf-8")
    new = parse_md(Path(path).read_text(encoding="utf-8"))
    missing = [it["id"] for it in meta["items"] if it["id"] not in new]
    changes, problems = [], []
    # 꺼낸 뒤에 화면 파일이 바뀌었으면, 지금 파일에서 문구를 다시 꺼내 꺼냈던 순서와 맞춰 본다(같은 글이 지시문 등 다른 곳에 있어도 화면 문구 자리만 찾는다)
    _s, cur, _sk = collect()
    old_keys = [(it["kind"], it["orig"]) for it in meta["items"]]
    cur_keys = [(it["kind"], it["orig"]) for it in cur]
    aligned = {}
    for a, b, n in difflib.SequenceMatcher(None, old_keys, cur_keys, autojunk=False).get_matching_blocks():
        for k in range(n):
            aligned[meta["items"][a + k]["id"]] = cur[b + k]
    for it in meta["items"]:
        if it["id"] not in new:
            continue
        body = new[it["id"]]
        lead = it["text"][:len(it["text"]) - len(it["text"].lstrip())]
        trail = it["text"][len(it["text"].rstrip()):]
        body = lead + body.strip() + trail   # 앞뒤 띄어쓰기는 원래대로(이어 붙는 조각이 붙지 않게)
        if body == it["text"]:
            continue
        old_tags = re.findall(r"<[^>]+>", it["text"])
        if re.findall(r"<[^>]+>", body) != old_tags:
            problems.append(f"{it['id']}: HTML 태그가 바뀌어 넣지 않았습니다")
            continue
        raw = encode(body, it["quote"]) if it["kind"] == "js" else body.replace('"', "&quot;") if it["kind"].startswith("attr") else body
        start, end = it["start"], it["end"]
        if s[start:end] != it["orig"]:   # 꺼낸 뒤에 파일이 바뀌었으면 맞춰 본 자리를 쓴다
            a = aligned.get(it["id"])
            if not a or s[a["start"]:a["end"]] != it["orig"]:
                problems.append(f"{it['id']}: 꺼낸 뒤 화면 파일에서 이 문구가 바뀌거나 없어져 넣지 않았습니다")
                continue
            start, end = a["start"], a["end"]
        changes.append((start, end, raw, it))
    for st, en, raw, it in sorted(changes, key=lambda x: -x[0]):
        s = s[:st] + raw + s[en:]
    print(f"바뀐 항목 {len(changes)}개, 그대로 {len(meta['items']) - len(changes) - len(missing) - len(problems)}개, MD에 없는 항목 {len(missing)}개")
    for p in problems:
        print("  주의 " + p)
    for _st, _en, _raw, it in changes[:400]:
        print(f"  [{it['id']}] {it['text'].strip()[:40]!r} → {new[it['id']].strip()[:40]!r}")
    if not dry and changes:
        SRC.write_text(s, encoding="utf-8")
        print("viewer/index.html 에 넣었습니다. 사본(vN.html)을 먼저 만들고, node 로 문법을 검사하세요.")


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "export":
        export()
    elif len(sys.argv) >= 3 and sys.argv[1] == "apply":
        apply(sys.argv[2], "--dry" in sys.argv)
    else:
        print(__doc__)
