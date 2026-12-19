"""웹 버전: Cloudflare Pages에 직접 올릴 site/ 폴더를 만든다(2026-12-19).

- 공개할 파일만 복사한다(화이트리스트). 작업/, data/ 원자료, .env, 보고서는 들어가지 않는다.
- 뷰어 화면: viewer/ 의 index.html 과 그 화면이 불러오는 .js 파일
- 작품 색인: data/index/works.jsonl 을 20MB 이하 조각으로 나누고(Cloudflare 파일당 25MiB 한도), cards.json 과 함께
  index/<버전>/ 에 둔다. 버전은 내용의 해시라서 색인이 바뀌면 주소가 바뀐다(옛 파일이 캐시에 남아도 섞이지 않는다).
  index/version.json 이 지금 버전과 조각 이름을 알려 준다.
- 연결 프로그램 묶음: download/BL-connector.zip (30_viewer_server.py, 33_diagnose.py, 맥·윈도우 켜기 파일, 안내)
- 사이트는 비밀번호로 잠근다(2026-12-19 사용자 결정: Cloudflare Access는 카드 등록이 필요해서 쓰지 않음).
  _worker.js 가 비밀번호 칸 하나만 있는 화면을 보여 주고(비밀번호는 Cloudflare 비밀 값 SITE_PASSWORD), 맞으면 30일 쓰는 쿠키를 준다.
  비밀 값이 없으면 아무도 들어오지 못한다(잠긴 채로 시작). 비밀번호 등록: npx wrangler@latest pages secret put SITE_PASSWORD --project-name bl-story-lab
- 검색엔진에도 올리지 않는다(robots.txt, X-Robots-Tag).

실행: python3 scripts/34_build_site.py
올리기: npx wrangler@latest pages deploy --branch main  (저장소 연결이 든 wrangler.toml 을 읽는다. 올리기 전에 사용자 승인)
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
# 매번 켜기 귀찮으면 '자동으로 켜기 설정.command' 를 한 번 더블 클릭하세요. 그 뒤로는 맥을 켜면 저절로 켜집니다.
cd "$(dirname "$0")"
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"
if curl -s -o /dev/null http://127.0.0.1:8791/api/status; then echo "연결 프로그램이 이미 켜져 있습니다. 웹사이트를 엽니다."; open "{SITE}"; exit 0; fi
if ! command -v python3 >/dev/null 2>&1; then echo "python3 가 없습니다. 터미널에서 xcode-select --install 을 실행해 설치한 뒤 다시 켜 주세요."; read; exit 1; fi
if ! command -v claude >/dev/null 2>&1; then echo "Claude Code(claude)를 찾지 못했습니다. 뷰어 웹사이트의 '켜는 법'에 따라 설치하고 로그인한 뒤 다시 켜 주세요."; fi
(sleep 1; open "{SITE}") &
python3 scripts/30_viewer_server.py
"""
# 맥: 로그인할 때마다 연결 프로그램을 저절로 켠다(LaunchAgent). 다운로드·문서·데스크톱 폴더는 맥이 백그라운드 프로그램의 접근을 막으므로
# 프로그램을 홈 폴더의 'BL 연결 프로그램' 으로 옮겨 그곳에서 돌린다. 기존 '작업' 과 받아 둔 색인은 덮어쓰지 않고 옮긴다.
AUTO_MAC = f"""#!/bin/zsh
# 한 번만 더블 클릭: 이제부터 맥을 켜면 BL 연결 프로그램이 저절로 켜집니다. 끄려면 '자동으로 켜기 끄기.command'.
SRC="$(cd "$(dirname "$0")" && pwd)"
DEST="$HOME/BL 연결 프로그램"
LABEL="com.bl-viewer.connector"
PL="$HOME/Library/LaunchAgents/$LABEL.plist"
LOG="$HOME/Library/Logs/BL 연결 프로그램.log"
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
PY="$(command -v python3)"
if [ -z "$PY" ]; then echo "python3 가 없습니다. 터미널에서 xcode-select --install 을 실행해 설치한 뒤 다시 해 주세요."; read; exit 1; fi
command -v claude >/dev/null 2>&1 || echo "주의: Claude Code(claude)를 찾지 못했습니다. 웹사이트의 '켜는 법'대로 설치하고 로그인해 주세요."
if [ "$SRC" != "$DEST" ]; then
  mkdir -p "$DEST/scripts"
  cp -f "$SRC"/scripts/*.py "$DEST/scripts/"
  cp -f "$SRC"/*.command "$SRC"/*.txt "$DEST/" 2>/dev/null
  for d in 작업 data; do [ -d "$SRC/$d" ] && rsync -a --ignore-existing "$SRC/$d/" "$DEST/$d/"; done
fi
mkdir -p "$HOME/Library/LaunchAgents" "$HOME/Library/Logs"
cat > "$PL" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>Label</key><string>$LABEL</string>
<key>ProgramArguments</key><array><string>$PY</string><string>$DEST/scripts/30_viewer_server.py</string></array>
<key>WorkingDirectory</key><string>$DEST</string>
<key>EnvironmentVariables</key><dict><key>PATH</key><string>$PATH</string><key>LANG</key><string>ko_KR.UTF-8</string></dict>
<key>RunAtLoad</key><true/>
<key>KeepAlive</key><dict><key>SuccessfulExit</key><false/></dict>
<key>ThrottleInterval</key><integer>30</integer>
<key>StandardOutPath</key><string>$LOG</string>
<key>StandardErrorPath</key><string>$LOG</string>
</dict></plist>
PLIST
# 이미 손으로 켜 둔 연결 프로그램이 있으면 그 창을 닫아야 자동 켜기가 자리를 잡는다
if curl -s -o /dev/null http://127.0.0.1:8791/api/status; then echo "지금 켜져 있는 연결 프로그램 창이 있으면 닫아 주세요(Control+C). 그러면 자동으로 다시 켜집니다."; fi
launchctl bootout "gui/$(id -u)" "$PL" 2>/dev/null
launchctl bootstrap "gui/$(id -u)" "$PL"
for i in 1 2 3 4 5 6 7 8 9 10; do curl -s -o /dev/null http://127.0.0.1:8791/api/status && break; sleep 1; done
if curl -s -o /dev/null http://127.0.0.1:8791/api/status; then
  echo ""; echo "완료: 이제 맥을 켜면 연결 프로그램이 저절로 켜집니다. 검은 창을 켜 둘 필요가 없습니다."
  echo "프로그램 위치: $DEST (이 폴더는 지우지 마세요)"
  open "{SITE}"
else
  echo "아직 켜지지 않았습니다. 잠시 뒤 웹사이트에서 확인해 보고, 계속 안 되면 이 기록을 보여 주세요: $LOG"
fi
echo ""; read -k 1 "?아무 키나 누르면 창이 닫힙니다"
"""
AUTO_MAC_OFF = """#!/bin/zsh
# 맥을 켤 때 BL 연결 프로그램이 저절로 켜지는 것을 끕니다. 다시 켜려면 '자동으로 켜기 설정.command'.
PL="$HOME/Library/LaunchAgents/com.bl-viewer.connector.plist"
launchctl bootout "gui/$(id -u)" "$PL" 2>/dev/null
rm -f "$PL"
echo "자동으로 켜기를 껐습니다. 필요할 때 '연결 프로그램 켜기.command' 로 켜면 됩니다."
read -k 1 "?아무 키나 누르면 창이 닫힙니다"
"""
LAUNCH_WIN = f"""@echo off
rem 더블 클릭하면 BL 뷰어 연결 프로그램을 켭니다. 이 창을 켜 둔 채로 뷰어 웹사이트를 쓰면 AI 기능이 이 컴퓨터의 Claude Code로 동작합니다.
chcp 65001 >nul
cd /d "%~dp0"
start "" "{SITE}"
where py >nul 2>nul && (py -3 scripts\\30_viewer_server.py) || (python scripts\\30_viewer_server.py)
pause
"""
# 윈도우: 시작 프로그램 폴더에 창 없이 켜는 파일(.vbs)을 둔다. 한글 경로 문제를 피하려고 프로그램을 %USERPROFILE%\\BL-connector 로 옮긴다
AUTO_WIN = f"""@echo off
chcp 65001 >nul
set "DEST=%USERPROFILE%\\BL-connector"
set "VBS=%APPDATA%\\Microsoft\\Windows\\Start Menu\\Programs\\Startup\\BL-connector.vbs"
if not exist "%DEST%\\scripts" mkdir "%DEST%\\scripts"
copy /Y "%~dp0scripts\\*.py" "%DEST%\\scripts\\" >nul
if exist "%~dp0작업" robocopy "%~dp0작업" "%DEST%\\작업" /E /XC /XN /XO >nul
if exist "%~dp0data" robocopy "%~dp0data" "%DEST%\\data" /E /XC /XN /XO >nul
set "PYW=pythonw"
where pyw >nul 2>nul && set "PYW=pyw -3"
> "%VBS%" echo CreateObject("WScript.Shell").Run "cmd /c cd /d ""%DEST%"" && %PYW% scripts\\30_viewer_server.py", 0, False
start "" wscript "%VBS%"
echo 완료: 이제 컴퓨터를 켜면 연결 프로그램이 저절로 켜집니다. 프로그램 위치: %DEST%
start "" "{SITE}"
pause
"""
AUTO_WIN_OFF = """@echo off
chcp 65001 >nul
del "%APPDATA%\\Microsoft\\Windows\\Start Menu\\Programs\\Startup\\BL-connector.vbs" 2>nul
echo 자동으로 켜기를 껐습니다. 지금 켜져 있는 연결 프로그램은 컴퓨터를 다시 켜면 꺼집니다.
pause
"""
README = f"""BL 뷰어 연결 프로그램

뷰어 웹사이트({SITE})의 AI 기능(기획 쓰기, 인물 시트, 내 소설 진단)을
이 컴퓨터의 Claude Code로 실행해 주는 작은 프로그램입니다. 사용량은 이 컴퓨터에서 로그인한 Claude 계정의 구독에서 쓰입니다.

처음 한 번
1. Claude Code를 설치하고 로그인합니다(웹사이트의 '켜는 법' 참고).
2. 맥: '자동으로 켜기 설정.command' 를 더블 클릭합니다(처음에 경고가 뜨면 오른쪽 클릭 → 열기).
   윈도우: '자동으로 켜기 설정.bat' 을 더블 클릭합니다(파이썬 3이 필요합니다).
   이제부터 컴퓨터를 켜면 연결 프로그램이 저절로 켜집니다. 검은 창을 켜 둘 필요가 없습니다.
   프로그램은 홈 폴더의 'BL 연결 프로그램'(윈도우는 BL-connector)으로 옮겨져 그곳에서 돕니다. 그 폴더는 지우지 마세요.

자동으로 켜기를 쓰지 않으려면: '연결 프로그램 켜기' 를 그때그때 더블 클릭하고 창을 켜 둡니다. 끄려면 '자동으로 켜기 끄기'.
줄거리 비교에 쓰는 원자료(data) 폴더는 다운로드·문서·데스크톱이 아닌 홈 폴더 아래에 두는 것이 좋습니다(맥이 백그라운드 프로그램의 접근을 막습니다).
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
# 비밀번호 문. Pages 의 고급 모드(_worker.js)로 모든 요청을 먼저 받는다. 캐시 머리글도 여기서 붙인다(_headers 와 같은 규칙)
WORKER = r"""// BL 뷰어 웹사이트의 비밀번호 화면. scripts/34_build_site.py 가 만든다. 직접 고치지 않는다.
// 비밀번호(Cloudflare 비밀 값 SITE_PASSWORD)를 맞게 넣으면 30일 동안 쓰는 표(쿠키)를 준다. 비밀번호를 바꾸면 예전 표는 모두 무효가 된다.
const DAYS = 30, COOKIE = "bl_pass";
const enc = new TextEncoder();
function b64(buf) { return btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""); }
async function sign(pw, exp) {
  const key = await crypto.subtle.importKey("raw", enc.encode(pw), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return b64(await crypto.subtle.sign("HMAC", key, enc.encode("bl-viewer:" + exp)));
}
function same(a, b) {   // 걸리는 시간으로 값을 짐작하지 못하게 끝까지 비교한다
  if (a.length !== b.length) return false;
  let d = 0;
  for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}
async function passed(request, pw) {
  const m = (request.headers.get("Cookie") || "").match(new RegExp("(?:^|;\\s*)" + COOKIE + "=(\\d+)\\.([A-Za-z0-9_-]+)"));
  if (!m || +m[1] < Date.now() / 1000) return false;
  return same(m[2], await sign(pw, m[1]));
}
const NOSTORE = { "Cache-Control": "no-store", "X-Robots-Tag": "noindex, nofollow", "Referrer-Policy": "no-referrer" };
// 웹사이트 저장소(2026-12-20): 사람마다 정한 '작업 이름'(브라우저에서 해시로 바꿔 보냄)별로 작업 내용을 D1(binding DB)에 둔다.
// 요청과 응답은 연결 프로그램의 /api/store 와 같다: GET → {data}, POST {base, data} → 200, 다른 곳에서 먼저 저장했으면 409.
let ready = false;
async function setup(db) {
  if (ready) return;
  await db.batch([
    db.prepare("CREATE TABLE IF NOT EXISTS work (k TEXT PRIMARY KEY, updated TEXT, parts INTEGER)"),
    db.prepare("CREATE TABLE IF NOT EXISTS part (k TEXT, i INTEGER, chunk TEXT, PRIMARY KEY (k, i))"),
  ]);
  ready = true;
}
function json(o, status) { return new Response(JSON.stringify(o), { status: status || 200, headers: { "Content-Type": "application/json; charset=utf-8", ...NOSTORE } }); }
async function store(request, env, url) {
  if (!env.DB) return json({ error: "웹사이트 저장소가 연결되지 않았습니다" }, 503);
  const k = url.searchParams.get("k") || "";
  if (!/^[0-9a-f]{64}$/.test(k)) return json({ error: "작업 이름이 올바르지 않습니다" }, 400);
  await setup(env.DB);
  const cur = await env.DB.prepare("SELECT updated FROM work WHERE k = ?").bind(k).first();
  if (request.method === "GET") {
    if (!cur) return json({ data: null });
    const rows = await env.DB.prepare("SELECT chunk FROM part WHERE k = ? ORDER BY i").bind(k).all();
    return new Response('{"data":' + rows.results.map((r) => r.chunk).join("") + "}", { headers: { "Content-Type": "application/json; charset=utf-8", ...NOSTORE } });
  }
  if (request.method !== "POST") return json({ error: "없는 요청입니다" }, 405);
  if (+(request.headers.get("Content-Length") || 0) > 25e6) return json({ error: "작업 내용이 너무 큽니다(25MB 넘음)" }, 413);
  let req;
  try { req = await request.json(); } catch (e) { return json({ error: "요청 형식이 올바르지 않습니다" }, 400); }
  if (!req || typeof req !== "object" || !req.data || typeof req.data !== "object" || Array.isArray(req.data)) return json({ error: "요청 형식이 올바르지 않습니다" }, 400);
  if (cur && String(cur.updated || "") !== String(req.base || "")) return json({ error: "다른 창이나 컴퓨터에서 먼저 저장했습니다", code: "stale" }, 409);
  const text = JSON.stringify(req.data), size = 400000, st = [env.DB.prepare("DELETE FROM part WHERE k = ?").bind(k)];
  let n = 0;
  for (let i = 0; i < text.length; i += size) st.push(env.DB.prepare("INSERT INTO part (k, i, chunk) VALUES (?, ?, ?)").bind(k, n++, text.slice(i, i + size)));
  st.push(env.DB.prepare("INSERT INTO work (k, updated, parts) VALUES (?, ?, ?) ON CONFLICT(k) DO UPDATE SET updated = excluded.updated, parts = excluded.parts").bind(k, String(req.data.updated || ""), n));
  await env.DB.batch(st);   // 한 번에(트랜잭션) 바꾼다. 중간에 실패하면 예전 내용이 그대로 남는다
  return json({ ok: true });
}
function page(msg, status) {
  const html = `<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>디자인 레퍼런스 분석</title>
<style>*{box-sizing:border-box}body{margin:0;min-height:100vh;display:grid;place-items:center;background:#F5F6F8;color:#191F28;font:15px/1.5 Pretendard,-apple-system,"Apple SD Gothic Neo",sans-serif;word-break:keep-all}
form{width:min(380px,calc(100vw - 32px));background:#fff;border-radius:26px;box-shadow:0 12px 40px rgba(17,24,39,.12);padding:32px 28px}
.b{display:flex;gap:10px;align-items:center;margin-bottom:22px}.b i{width:32px;height:32px;border-radius:10px;background:#10AB7D;color:#fff;display:grid;place-items:center;font-style:normal;font-weight:700}.b strong{font-size:16px}
label{display:block;font-size:13.5px;font-weight:600;color:#4E5968;margin-bottom:8px}
input{width:100%;height:48px;border:0;border-radius:14px;box-shadow:inset 0 0 0 1px #D1D6DB;padding:0 16px;font:inherit;font-size:16px;outline:none}input:focus{box-shadow:inset 0 0 0 2px #10AB7D}
button{width:100%;height:48px;margin-top:14px;border:0;border-radius:14px;background:#10AB7D;color:#fff;font:inherit;font-size:16px;font-weight:600;cursor:pointer}button:hover{background:#0E9A70}
p{margin:12px 0 0;font-size:13.5px;color:#E5484D;min-height:20px}</style></head>
<body><form method="post" action="/__login"><div class="b"><i>#</i><strong>디자인 레퍼런스 분석</strong></div>
<label for="pw">비밀번호</label><input id="pw" name="pw" type="password" autocomplete="current-password" autofocus required>
<button type="submit">들어가기</button><p>${msg}</p></form></body></html>`;
  return new Response(html, { status, headers: { "Content-Type": "text/html; charset=utf-8", ...NOSTORE } });
}
export default {
  async fetch(request, env) {
    const pw = env.SITE_PASSWORD || "";
    if (pw.length < 8) return new Response("사이트 비밀번호가 아직 정해지지 않았습니다.", { status: 503, headers: { "Content-Type": "text/plain; charset=utf-8", ...NOSTORE } });
    const url = new URL(request.url);
    if (url.pathname === "/__login" && request.method === "POST") {
      const form = await request.formData().catch(() => null);
      const given = form ? String(form.get("pw") || "") : "";
      if (!same(given, pw)) return page("비밀번호가 맞지 않습니다.", 401);
      const exp = String(Math.floor(Date.now() / 1000) + DAYS * 86400);
      return new Response(null, { status: 303, headers: { Location: "/", "Set-Cookie": `${COOKIE}=${exp}.${await sign(pw, exp)}; Path=/; Max-Age=${DAYS * 86400}; HttpOnly; Secure; SameSite=Lax`, ...NOSTORE } });
    }
    if (!(await passed(request, pw))) {
      // 화면을 여는 요청에는 비밀번호 화면을, 파일 요청(색인, zip 등)에는 401 만 돌려준다
      return (request.headers.get("Accept") || "").includes("text/html") ? page("", 401) : new Response("비밀번호가 필요합니다.", { status: 401, headers: { "Content-Type": "text/plain; charset=utf-8", ...NOSTORE } });
    }
    if (url.pathname === "/__store") return store(request, env, url);
    const res = await env.ASSETS.fetch(request);
    const out = new Response(res.body, res);
    const p = url.pathname;
    out.headers.set("Cache-Control", p.startsWith("/index/") && p !== "/index/version.json" ? "private, max-age=31536000, immutable" : "no-cache, private");
    out.headers.set("X-Robots-Tag", "noindex, nofollow");
    out.headers.set("X-Content-Type-Options", "nosniff");
    out.headers.set("Referrer-Policy", "no-referrer");
    return out;
  },
};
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
    (OUT / "_worker.js").write_text(WORKER, encoding="utf-8")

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
        add_file(z, f"{PKG}/자동으로 켜기 설정.command", AUTO_MAC.encode("utf-8"), executable=True)
        add_file(z, f"{PKG}/자동으로 켜기 끄기.command", AUTO_MAC_OFF.encode("utf-8"), executable=True)
        add_file(z, f"{PKG}/자동으로 켜기 설정.bat", AUTO_WIN.replace("\n", "\r\n").encode("utf-8"))
        add_file(z, f"{PKG}/자동으로 켜기 끄기.bat", AUTO_WIN_OFF.replace("\n", "\r\n").encode("utf-8"))
        add_file(z, f"{PKG}/읽어 주세요.txt", README.encode("utf-8"))

    total = sum(p.stat().st_size for p in OUT.rglob("*") if p.is_file())
    big = max((p for p in OUT.rglob("*") if p.is_file()), key=lambda p: p.stat().st_size)
    print(f"site/ 완료: 파일 {sum(1 for p in OUT.rglob('*') if p.is_file())}개, 합계 {total / 1e6:.1f}MB, 가장 큰 파일 {big.relative_to(OUT)} {big.stat().st_size / 1e6:.1f}MB")
    print(f"색인 버전 {ver}, 조각 {len(names)}개")


if __name__ == "__main__":
    main()
