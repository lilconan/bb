"""웹 버전: Cloudflare Pages에 직접 올릴 site/ 폴더를 만든다(2026-12-19).

- 공개할 파일만 복사한다(화이트리스트). 작업/, data/ 원자료, .env, 보고서는 들어가지 않는다.
- 뷰어 화면: viewer/ 의 index.html 과 그 화면이 불러오는 .js 파일
- 작품 색인: data/index/works.jsonl 을 20MB 이하 조각으로 나누고(Cloudflare 파일당 25MiB 한도), cards.json 과 함께
  index/<버전>/ 에 둔다. 버전은 내용의 해시라서 색인이 바뀌면 주소가 바뀐다(옛 파일이 캐시에 남아도 섞이지 않는다).
  index/version.json 이 지금 버전과 조각 이름을 알려 준다.
- 연결 프로그램 묶음: download/BL-connector.zip (30_viewer_server.py, 33_diagnose.py, 맥·윈도우 켜기 파일, 안내)
- 사이트는 Cloudflare Access로 잠근다. 검색엔진에도 올리지 않는다(robots.txt, X-Robots-Tag).

실행: python3 scripts/34_build_site.py
올리기: npx wrangler pages deploy site --project-name bl-story-lab --branch main  (올리기 전에 사용자 승인)
"""
import hashlib
import json
import shutil
import stat
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
SITE = "https://bl-story-lab.pages.dev"   # 30_viewer_server.py 의 SITE_ORIGINS 기본값과 같게 둔다
VIEWER_FILES = ["index.html", "data.js", "options.js", "my-options.js", "versions.js", "characters.js"]
PART_MAX = 20 * 1024 * 1024
PKG = "BL 연결 프로그램"

LAUNCH_MAC = f"""#!/bin/zsh
# 더블 클릭하면 BL 뷰어 연결 프로그램을 켭니다. 이 창을 켜 둔 채로 뷰어 웹사이트를 쓰면 AI 기능이 이 컴퓨터의 Claude Code로 동작합니다.
cd "$(dirname "$0")"
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"
if ! command -v python3 >/dev/null 2>&1; then echo "python3 가 없습니다. 터미널에서 xcode-select --install 을 실행해 설치한 뒤 다시 켜 주세요."; read; exit 1; fi
if ! command -v claude >/dev/null 2>&1; then echo "Claude Code(claude)를 찾지 못했습니다. 뷰어 웹사이트의 '켜는 법'에 따라 설치하고 로그인한 뒤 다시 켜 주세요."; fi
(sleep 1; open "{SITE}") &
python3 scripts/30_viewer_server.py
"""
LAUNCH_WIN = f"""@echo off
rem 더블 클릭하면 BL 뷰어 연결 프로그램을 켭니다. 이 창을 켜 둔 채로 뷰어 웹사이트를 쓰면 AI 기능이 이 컴퓨터의 Claude Code로 동작합니다.
chcp 65001 >nul
cd /d "%~dp0"
start "" "{SITE}"
where py >nul 2>nul && (py -3 scripts\\30_viewer_server.py) || (python scripts\\30_viewer_server.py)
pause
"""
README = f"""BL 뷰어 연결 프로그램

뷰어 웹사이트({SITE})의 AI 기능(기획 쓰기, 인물 시트, 내 소설 진단)을
이 컴퓨터의 Claude Code로 실행해 주는 작은 프로그램입니다. 사용량은 이 컴퓨터에서 로그인한 Claude 계정의 구독에서 쓰입니다.

1. Claude Code를 설치하고 로그인합니다(웹사이트의 '켜는 법' 참고).
2. 맥: '연결 프로그램 켜기.command'를 더블 클릭합니다. 처음에 경고가 뜨면 오른쪽 클릭 → 열기.
   윈도우: '연결 프로그램 켜기.bat'을 더블 클릭합니다(파이썬 3이 필요합니다).
3. 검은 창을 켜 둔 채로 웹사이트를 씁니다. 창을 닫으면 꺼집니다.

이 폴더 안의 '작업' 폴더에 쓴 내용이 자동으로 저장되고, 'data/index' 에는 웹사이트에서 받은 작품 색인이 저장됩니다.
이 프로그램은 이 컴퓨터 안에서만 접속할 수 있고, 뷰어 웹사이트가 아닌 다른 웹사이트의 요청은 받지 않습니다.
"""
HEADERS = """/*
  Cache-Control: no-cache
  X-Robots-Tag: noindex, nofollow
  X-Content-Type-Options: nosniff
  Referrer-Policy: no-referrer

/index/*
  ! Cache-Control
  Cache-Control: public, max-age=31536000, immutable

/index/version.json
  ! Cache-Control
  Cache-Control: no-cache
"""
NOT_FOUND = """<!doctype html><html lang="ko"><meta charset="utf-8"><title>없는 페이지</title>
<body style="font-family:-apple-system,sans-serif;padding:48px;color:#191F28"><h1>없는 페이지입니다</h1><p><a href="/">뷰어로 가기</a></p></body></html>
"""


def split_works(src):
    parts, cur, size = [], [], 0
    with open(src, encoding="utf-8") as fh:
        for line in fh:
            b = len(line.encode("utf-8"))
            if cur and size + b > PART_MAX:
                parts.append("".join(cur))
                cur, size = [], 0
            cur.append(line)
            size += b
    if cur:
        parts.append("".join(cur))
    return parts


def add_file(z, arc, data, executable=False):
    info = zipfile.ZipInfo(arc)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = ((0o755 if executable else 0o644) | stat.S_IFREG) << 16
    z.writestr(info, data)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for f in VIEWER_FILES:
        shutil.copy2(ROOT / "viewer" / f, OUT / f)
    (OUT / "404.html").write_text(NOT_FOUND, encoding="utf-8")
    (OUT / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    (OUT / "_headers").write_text(HEADERS, encoding="utf-8")

    idx = ROOT / "data" / "index"
    h = hashlib.sha256()
    for f in ("works.jsonl", "cards.json"):
        h.update((idx / f).read_bytes())
    ver = h.hexdigest()[:12]
    vdir = OUT / "index" / ver
    vdir.mkdir(parents=True)
    names = []
    for i, text in enumerate(split_works(idx / "works.jsonl")):
        n = f"works.{i}.jsonl"
        (vdir / n).write_text(text, encoding="utf-8")
        names.append(n)
    shutil.copy2(idx / "cards.json", vdir / "cards.json")
    (OUT / "index" / "version.json").write_text(json.dumps({"version": ver, "parts": names}), encoding="utf-8")

    (OUT / "download").mkdir()
    with zipfile.ZipFile(OUT / "download" / "BL-connector.zip", "w") as z:
        for f in ("30_viewer_server.py", "33_diagnose.py"):
            add_file(z, f"{PKG}/scripts/{f}", (ROOT / "scripts" / f).read_bytes())
        add_file(z, f"{PKG}/연결 프로그램 켜기.command", LAUNCH_MAC.encode("utf-8"), executable=True)
        add_file(z, f"{PKG}/연결 프로그램 켜기.bat", LAUNCH_WIN.replace("\n", "\r\n").encode("utf-8"))
        add_file(z, f"{PKG}/읽어 주세요.txt", README.encode("utf-8"))

    total = sum(p.stat().st_size for p in OUT.rglob("*") if p.is_file())
    big = max((p for p in OUT.rglob("*") if p.is_file()), key=lambda p: p.stat().st_size)
    print(f"site/ 완료: 파일 {sum(1 for p in OUT.rglob('*') if p.is_file())}개, 합계 {total / 1e6:.1f}MB, 가장 큰 파일 {big.relative_to(OUT)} {big.stat().st_size / 1e6:.1f}MB")
    print(f"색인 버전 {ver}, 조각 {len(names)}개")


if __name__ == "__main__":
    main()
