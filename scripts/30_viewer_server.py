#!/usr/bin/env python3
"""뷰어 연결 프로그램: 뷰어 화면을 띄우고, 'AI로 채우기' 요청을 이 컴퓨터의 Claude Code 로 전달한다.

- 뷰어(viewer/)를 http://127.0.0.1:8791 에서 보여 준다.
- POST /api/ai  {prompt, model}  → `claude -p` 를 실행하여 답과 토큰 사용량을 돌려준다.
- POST /api/cancel {id}        → 쓰고 있는 요청을 중단한다(Claude 프로세스를 끝낸다)
- GET  /api/status              → 쓸 수 있는 모델 목록
- GET  /api/usage               → 오늘과 전체의 사용량 합계(data/logs/claude_usage.jsonl 기준)
- GET/POST /api/store           → 뷰어의 작업 내용 전체를 '작업/상태.json' 에서 읽고 쓴다(하루에 한 번 '작업/백업/'에 사본을 남긴다)
- POST /api/file                → 저장한 조합이나 내보낸 글을 '작업/' 아래에 .md 파일로 쓴다
- POST /api/diagnose {opts}     → 선택지 id 목록으로 수집 작품과의 겹침을 계산한다(33_diagnose.py, AI를 쓰지 않는다)
- POST /api/diagnose {synopsis} → 작품 id 목록(10개까지)의 원자료 줄거리를 돌려준다(줄거리 비교에 쓴다)
- GET  /api/cards               → 선택지마다 자료별 비율(유형별 인기작 화면의 막대). ?id=선택지 를 붙이면 그 선택지의 인기작과 함께 나오는 선택지
- POST /api/index {name,text} / {commit} → (웹 버전) 웹사이트에서 받은 색인 조각을 쓰고, 다 받으면 한 번에 바꾼다
- POST /api/datadir {pick|path}  → (웹 버전) 줄거리 비교에 쓸 원자료 폴더를 고르거나 정한다

웹 버전(2026-12-19): 비밀번호로 잠근 웹사이트(SITE_ORIGINS)의 화면이 이 프로그램에 요청을 보낸다. 그 사이트에서 온 요청만 받고(CORS),
AI는 이 컴퓨터의 Claude Code(이 컴퓨터 사용자의 로그인)로 실행한다. 다른 웹사이트의 요청은 그대로 막는다.
'작업/' 폴더는 깃에 올라가지 않는다. 뷰어를 새 버전으로 받아도 그대로 남는다.
API 키는 쓰지 않는다. Claude Code 에 로그인된 계정을 그대로 쓴다.
이 컴퓨터 안에서만 접속할 수 있고(127.0.0.1), 뷰어 웹사이트(SITE_ORIGINS)가 아닌 다른 웹사이트가 보낸 요청은 받지 않는다.

실행: python3 scripts/30_viewer_server.py  (또는 '뷰어 열기.command' 더블 클릭)
"""
import json
import os
import re
import secrets
import select
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
from datetime import datetime
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VIEWER = ROOT / "viewer"
LOGS = ROOT / "data" / "logs"
USAGE = LOGS / "claude_usage.jsonl"
WORK = Path(os.environ["BL_WORK_DIR"]).resolve() if os.environ.get("BL_WORK_DIR") else ROOT / "작업"  # 시험할 때는 다른 폴더를 지정하여 실제 작업 내용을 건드리지 않는다
if os.environ.get("BL_WORK_DIR"):
    # 시험용 작업 폴더를 쓰는 서버는 사용량 기록도 그 폴더에 따로 둔다. 같이 쓰면 시험 요청이 실제 사용량 숫자에 섞인다.
    USAGE = WORK / "claude_usage.jsonl"
STATE = WORK / "상태.json"
FOLDERS = {"저장한 조합": ".md", "내보내기": ".md", "백업": ".json"}  # 뷰어가 파일을 쓸 수 있는 폴더와 확장자
MAX_STATE = 30 * 1024 * 1024
PORT = int(os.environ.get("BL_VIEWER_PORT", "8791"))
# 웹 버전: 이 주소의 화면이 보낸 요청만 받는다. 사이트 주소가 바뀌면 여기와 scripts/34_build_site.py 의 SITE 를 함께 고친다
SITE_ORIGINS = [o.strip().rstrip("/") for o in os.environ.get("BL_SITE_ORIGINS", "https://bl-story-lab.pages.dev").split(",") if o.strip()]
INDEX_DIR = Path(os.environ["BL_INDEX_DIR"]).resolve() if os.environ.get("BL_INDEX_DIR") else ROOT / "data" / "index"
os.environ["BL_INDEX_DIR"] = str(INDEX_DIR)   # 33_diagnose.py 도 같은 색인 폴더를 쓴다
CONFIG = WORK / "연결 설정.json"   # 원자료 폴더 경로 등 이 컴퓨터의 설정
INDEX_PART = re.compile(r"^(works\.\d{1,2}\.jsonl|cards\.json)$")
MAX_INDEX_PART = 26 * 1024 * 1024
MODELS = [
    {"id": "claude-opus-5-5", "label": "Claude Opus 5.5", "note": "기본 · 공들인 글"},
    {"id": "sonnet", "label": "Claude Sonnet", "note": "빠르고 고른 품질"},
    {"id": "fable", "label": "Claude Fable", "note": "가장 뛰어나지만 사용량이 큼"},
    {"id": "haiku", "label": "Claude Haiku", "note": "가장 빠르고 가벼움"},
]
MODEL_IDS = {m["id"] for m in MODELS}
SYSTEM = ("너는 한국어로 쓰는 숏드라마 작가다. 사용자가 준 조합과 조건에 맞춰 요청받은 글만 쓴다. "
          "등장인물은 모두 성인이고 성적인 묘사는 넣지 않는다. 도구를 쓰지 않고, 작업 과정에 대한 설명 없이 결과만 마크다운으로 내놓는다.")
MAX_PROMPT = 60000
TIMEOUT = 420
WORKDIR = Path(tempfile.gettempdir()) / "bl-viewer-claude"
LOCK = threading.Lock()
TOKEN = secrets.token_urlsafe(24)  # 뷰어 화면이 /api/status 로 받아 가서 요청마다 함께 보낸다. 다른 프로그램의 요청을 걸러 낸다.
SLOTS = threading.BoundedSemaphore(2)  # 동시에 실행하는 Claude 요청의 수


def find_claude():
    p = shutil.which("claude")
    if p:
        return p
    for c in (Path.home() / ".local/bin/claude", Path("/opt/homebrew/bin/claude"), Path("/usr/local/bin/claude")):
        if c.exists():
            return str(c)
    return None


CLAUDE = find_claude()


RUNNING = {}      # 요청 id → 실행 중인 Claude 프로세스
CANCELLED = set()


class Cancelled(Exception):
    """사용자가 중단을 눌렀거나 뷰어 창이 닫혔다."""


def client_gone(conn):
    """요청을 보낸 창이 연결을 끊었는지 본다(중단을 누르거나 창을 닫은 경우)."""
    try:
        if not select.select([conn], [], [], 0)[0]:
            return False
        return conn.recv(1, socket.MSG_PEEK) == b""
    except (OSError, ValueError):
        return True


def ask_claude(prompt, model, rid="", conn=None):
    WORKDIR.mkdir(exist_ok=True)
    # 구독 로그인을 쓴다. 키가 있으면 키 요금으로 나가므로 뺀다.
    # 또 이 서버를 Claude Code 세션 안에서 켜면(예: '작업 시작'을 Claude가 실행) 그 세션의 내부 설정(CLAUDECODE, CLAUDE_CODE_*,
    # ANTHROPIC_BASE_URL 등)을 물려받는다. 그대로 넘기면 자식 claude 가 그 세션의 내부 통로로 요청을 보내고, 세션이 쉬는 동안에는
    # 응답이 오지 않아 7분 제한까지 멈춘다(2026-12-19 진단이 한 번도 끝나지 않던 원인). 이런 값은 모두 빼고 사용자 본인의 로그인으로 실행한다.
    env = {k: v for k, v in os.environ.items()
           if not (k == "CLAUDECODE" or k.startswith(("CLAUDE_CODE_", "ANTHROPIC_")))}
    cmd = [CLAUDE, "-p", "--model", model, "--output-format", "json", "--tools", "", "--no-session-persistence",
           "--strict-mcp-config", "--setting-sources", "", "--disable-slash-commands", "--system-prompt", SYSTEM]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(WORKDIR), env=env)
    if rid:
        RUNNING[rid] = p
    deadline, data, so, se = time.time() + TIMEOUT, prompt.encode("utf-8"), b"", b""
    try:
        while True:
            try:
                so, se = p.communicate(input=data, timeout=0.5)
                break
            except subprocess.TimeoutExpired:
                data = None  # 입력은 처음 한 번만 보낸다
                if rid in CANCELLED or (conn is not None and client_gone(conn)):
                    p.kill()
                    p.communicate()
                    raise Cancelled() from None
                if time.time() > deadline:
                    p.kill()
                    p.communicate()
                    raise subprocess.TimeoutExpired(cmd, TIMEOUT) from None
    finally:
        RUNNING.pop(rid, None)
        CANCELLED.discard(rid)

    out = so.decode("utf-8", "replace").strip()
    try:
        d = json.loads(out)
    except ValueError as e:
        raise RuntimeError((se.decode("utf-8", "replace").strip() or out or "Claude가 응답하지 않았습니다")[:400]) from e
    if d.get("is_error") or not d.get("result"):
        raise RuntimeError(str(d.get("result") or d.get("subtype") or "Claude가 내용을 돌려주지 않았습니다")[:400])
    u = d.get("usage") or {}
    used = sorted((d.get("modelUsage") or {}).items(), key=lambda kv: -(kv[1].get("outputTokens") or 0))
    usage = {
        "input": (u.get("input_tokens") or 0) + (u.get("cache_creation_input_tokens") or 0) + (u.get("cache_read_input_tokens") or 0),
        "output": u.get("output_tokens") or 0,
        "cost_usd": round(d.get("total_cost_usd") or 0, 4),
    }
    return {"text": d["result"], "model": used[0][0] if used else model, "usage": usage, "seconds": round((d.get("duration_ms") or 0) / 1000)}


def log_cancel(model):
    """중단한 요청은 사용량을 알 수 없다. 횟수만 남긴다."""
    USAGE.parent.mkdir(parents=True, exist_ok=True)
    with LOCK, open(USAGE, "a", encoding="utf-8") as f:
        f.write(json.dumps({"at": datetime.now().astimezone().isoformat(timespec="seconds"), "model": model, "cancelled": True}, ensure_ascii=False) + "\n")


def log_usage(model, usage):
    USAGE.parent.mkdir(parents=True, exist_ok=True)
    with LOCK, open(USAGE, "a", encoding="utf-8") as f:
        f.write(json.dumps({"at": datetime.now().astimezone().isoformat(timespec="seconds"), "model": model, **usage}, ensure_ascii=False) + "\n")


def usage_summary():
    today = datetime.now().astimezone().strftime("%Y-%m-%d")
    zero = lambda: {"calls": 0, "input": 0, "output": 0, "cost_usd": 0.0, "cancelled": 0}
    s = {"today": zero(), "all": zero(), "date": today}
    if USAGE.exists():
        with open(USAGE, encoding="utf-8") as fh:
            for line in fh:
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                for k in (["today", "all"] if r.get("at", "").startswith(today) else ["all"]):
                    if r.get("cancelled"):
                        s[k]["cancelled"] += 1
                        continue
                    s[k]["calls"] += 1
                    s[k]["input"] += r.get("input", 0)
                    s[k]["output"] += r.get("output", 0)
                    s[k]["cost_usd"] = round(s[k]["cost_usd"] + r.get("cost_usd", 0), 4)
    return s


CORRUPT = {"moved": False}


def read_state():
    if not STATE.exists():
        return None
    try:
        d = json.loads(STATE.read_text(encoding="utf-8"))
        if not isinstance(d, dict):
            raise TypeError
        return d
    except (ValueError, TypeError):
        # 읽을 수 없는 파일은 덮어쓰지 않고 백업 폴더로 옮겨 둔다(사람이 열어서 고쳐 볼 수 있게).
        try:
            (WORK / "백업").mkdir(exist_ok=True)
            os.replace(str(STATE), str(WORK / "백업" / ("상태 손상 {}.json".format(datetime.now().astimezone().strftime("%Y-%m-%d %H%M%S")))))
            CORRUPT["moved"] = True
        except OSError:
            pass
        return None


class Stale(Exception):
    """다른 창이 그사이에 저장했다. 오래된 내용으로 덮어쓰지 않는다."""


def ensure_dirs():
    """작업 폴더와 하위 폴더(저장한 조합, 내보내기, 백업)를 만든다. 작업 폴더를 통째로 지워도 다시 켜거나 저장할 때 원래 구조대로 생긴다."""
    WORK.mkdir(parents=True, exist_ok=True)
    for name in FOLDERS:
        (WORK / name).mkdir(exist_ok=True)


def write_state(data, base):
    """작업 내용을 파일에 쓴다. 쓰다가 끊겨도 기존 파일이 깨지지 않게 임시 파일에 쓴 뒤 바꿔치기한다.
    base 는 이 창이 마지막으로 알고 있던 파일의 수정 시각이다. 파일이 그 뒤에 다른 창에서 바뀌었으면 쓰지 않는다."""
    with LOCK:
        ensure_dirs()
        cur = read_state()
        if cur and str(cur.get("updated") or "") != str(base or ""):
            raise Stale()
        if STATE.exists():
            bak = WORK / "백업" / ("상태 {}.json".format(datetime.now().astimezone().strftime("%Y-%m-%d")))
            if not bak.exists():
                bak.parent.mkdir(exist_ok=True)
                shutil.copyfile(str(STATE), str(bak))
                # 최근 14일치만 둔다. '상태 손상 ….json'처럼 날짜 백업이 아닌 파일은 세지도 지우지도 않는다
                daily = sorted(f for f in bak.parent.glob("상태 *.json") if re.match(r"^상태 \d{4}-\d{2}-\d{2}\.json$", f.name))
                for old in daily[:-14]:
                    old.unlink()
        tmp = WORK / "상태.json.tmp"
        tmp.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        os.replace(str(tmp), str(STATE))


def write_file(folder, name, text):
    if folder not in FOLDERS:
        raise ValueError
    name = re.sub(r'[\\/:*?"<>|\x00-\x1f]', " ", name)
    name = re.sub(r"\s+", " ", name).strip(" .")[:80] or "이름 없음"
    ensure_dirs()   # 서버가 켜진 채로 작업 폴더를 지웠어도 원래 구조대로 다시 만든다
    d = WORK / folder
    ext = FOLDERS[folder]
    (d / (name + ext)).write_text(text, encoding="utf-8")
    if folder == "백업":
        for pat in ("브라우저 사본 *.json", "다른 창 사본 *.json"):
            for old in sorted(d.glob(pat))[:-20]:  # 종류마다 최근 20개만 둔다
                old.unlink()
    return f"작업/{folder}/{name}{ext}"


DIAG = {}
DIAG_LOCK = threading.Lock()


def diagnose(opts):
    """33_diagnose.py 를 처음 쓸 때 한 번만 불러온다(색인 읽기에 몇 초 걸린다). 동시에 두 요청이 와도 한 번만 불러오게 잠근다."""
    with DIAG_LOCK:
        if "mod" not in DIAG:
            _load_diag()
    return DIAG["mod"].diagnose(opts)


def synopsis(ids):
    with DIAG_LOCK:
        if "mod" not in DIAG:
            _load_diag()
    return DIAG["mod"].synopsis(ids, read_config().get("data_dir"))


def data_dir_ok():
    with DIAG_LOCK:
        if "mod" not in DIAG:
            _load_diag()
    return DIAG["mod"].data_root(read_config().get("data_dir"))


def read_config():
    try:
        d = json.loads(CONFIG.read_text(encoding="utf-8"))
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def write_config(**kw):
    d = read_config()
    d.update(kw)
    WORK.mkdir(parents=True, exist_ok=True)
    CONFIG.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def index_version():
    try:
        return json.loads((INDEX_DIR / "version.json").read_text(encoding="utf-8")).get("version")
    except (OSError, ValueError, AttributeError):
        return None


def index_part(name, text):
    """웹사이트에서 받은 색인 조각을 임시 폴더에 쓴다. 다 받으면 index_commit 이 한 번에 바꾼다."""
    inc = INDEX_DIR / ".받는 중"
    inc.mkdir(parents=True, exist_ok=True)
    (inc / name).write_text(text, encoding="utf-8")


def index_commit(version, parts):
    """works 조각을 이어 붙여 works.jsonl 로, cards.json 은 그대로 옮기고, 마지막에 version.json 을 쓴다(중간에 끊기면 다음에 다시 받는다)."""
    inc = INDEX_DIR / ".받는 중"
    names = [f"works.{i}.jsonl" for i in range(parts)]
    if not all((inc / n).exists() for n in names) or not (inc / "cards.json").exists():
        raise ValueError("색인 조각이 모자랍니다")
    tmp = INDEX_DIR / "works.jsonl.tmp"
    with open(tmp, "w", encoding="utf-8") as out:
        out.writelines((inc / n).read_text(encoding="utf-8") for n in names)
    os.replace(str(tmp), str(INDEX_DIR / "works.jsonl"))
    os.replace(str(inc / "cards.json"), str(INDEX_DIR / "cards.json"))
    (INDEX_DIR / "version.json").write_text(json.dumps({"version": version}), encoding="utf-8")
    shutil.rmtree(str(inc), ignore_errors=True)


def pick_folder():
    """이 컴퓨터의 폴더 고르기 창을 띄워 원자료 폴더를 고르게 한다(맥, 윈도우). 고르지 않으면 None."""
    if sys.platform == "darwin":
        cmd = ["osascript", "-e", 'POSIX path of (choose folder with prompt "원자료 폴더(records, adult 폴더가 든 data 폴더)를 골라 주세요")']
    elif sys.platform.startswith("win"):
        ps = ("Add-Type -AssemblyName System.Windows.Forms; $f = New-Object System.Windows.Forms.FolderBrowserDialog; "
              "$f.Description = '원자료 폴더(records, adult 폴더가 든 data 폴더)를 골라 주세요'; if($f.ShowDialog() -eq 'OK'){ $f.SelectedPath }")
        cmd = ["powershell", "-NoProfile", "-STA", "-Command", ps]
    else:
        raise OSError("이 컴퓨터에서는 폴더 고르기 창을 띄울 수 없습니다. 경로를 직접 적어 주세요")
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=600, check=False)
    p = (r.stdout or "").strip()
    return p or None


def _load_diag():
    import importlib.util
    spec = importlib.util.spec_from_file_location("diagnose", str(ROOT / "scripts" / "33_diagnose.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    DIAG["mod"] = mod


CARDS = {"mtime": None, "data": None}


def cards():
    """data/index/cards.json(32_build_cards.py)을 읽어 둔다. 파일이 새로 만들어지면 다시 읽는다."""
    f = INDEX_DIR / "cards.json"
    m = f.stat().st_mtime
    if CARDS["mtime"] != m:
        CARDS["data"] = json.loads(f.read_text(encoding="utf-8"))
        CARDS["mtime"] = m
    return CARDS["data"]


def cards_summary():
    c = cards()
    return {"totals": c["totals"], "canon": c.get("canon") or {}, "min_votes": c.get("min_votes"),
            "options": {k: {"slot": v["slot"], "label": v["label"], "count": v["count"], "idf": v["idf"]} for k, v in c["options"].items()}}


def cards_one(oid):
    c = cards()
    oid = (c.get("canon") or {}).get(oid, oid)
    v = c["options"].get(oid)
    if not v:
        return None
    best = {}
    for w in v["with"]:   # 같은 선택지가 두 번 들어 있으면 하나만 둔다. 공·수처럼 칸이 다른 것은 둘 다 두고 화면에서 (공)/(수)로 구별한다
        if w["id"] not in best or w["lift"] > best[w["id"]]["lift"]:
            best[w["id"]] = w
    out = dict(v)
    out["id"] = oid
    out["with"] = sorted(best.values(), key=lambda w: -w["lift"])
    return out


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(VIEWER), **kw)

    def log_message(self, fmt, *args):
        if self.path.startswith("/api/"):
            sys.stderr.write("[{}] {}\n".format(datetime.now().astimezone().strftime("%H:%M:%S"), fmt % args))

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        origin = self.headers.get("Origin")
        if origin and origin in SITE_ORIGINS:   # 뷰어 웹사이트만 응답을 읽을 수 있다(다른 사이트는 브라우저가 막는다)
            self.send_header("Access-Control-Allow-Origin", origin)
            self.send_header("Vary", "Origin")
        super().end_headers()

    def from_site(self):
        return self.headers.get("Origin") in SITE_ORIGINS

    def local_only(self):
        """이 컴퓨터의 뷰어 화면이나 뷰어 웹사이트에서 보낸 요청만 받는다(다른 웹사이트가 몰래 보내는 요청을 막는다)."""
        ok = (f"127.0.0.1:{int(PORT):d}", f"localhost:{int(PORT):d}")
        if self.headers.get("Host") not in ok:
            return False
        origin = self.headers.get("Origin")
        return origin is None or origin in tuple("http://" + h for h in ok) or origin in SITE_ORIGINS

    def do_OPTIONS(self):
        # 웹사이트가 이 컴퓨터로 요청하기 전에 브라우저가 먼저 묻는 요청(사전 확인)
        if not (self.local_only() and self.from_site()):
            return self.send_json(403, {"error": "이 컴퓨터의 뷰어에서만 쓸 수 있습니다"})
        self.send_response(204)
        self.send_header("Access-Control-Allow-Methods", "GET, POST")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, X-Viewer-Token")
        self.send_header("Access-Control-Max-Age", "600")
        if self.headers.get("Access-Control-Request-Private-Network"):
            self.send_header("Access-Control-Allow-Private-Network", "true")
        self.send_header("Content-Length", "0")
        self.end_headers()

    def send_json(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.startswith("/api/"):
            if not self.local_only():
                return self.send_json(403, {"error": "이 컴퓨터의 뷰어에서만 쓸 수 있습니다"})
            if self.path.startswith("/api/status"):
                st = {"ok": bool(CLAUDE), "token": TOKEN, "models": MODELS if CLAUDE else [], "error": None if CLAUDE else "Claude Code를 찾지 못했습니다"}
                if self.from_site():
                    try:
                        dd = data_dir_ok()
                    except Exception:  # noqa: BLE001 — 상태 확인은 실패해도 응답한다
                        dd = None
                    st.update(index=index_version(), data_dir=str(dd) if dd else None, app="BL 연결 프로그램")
                return self.send_json(200, st)
            if self.path.startswith("/api/cards"):
                try:
                    m = re.search(r"[?&]id=([^&]{1,64})", self.path)
                    if not m:
                        return self.send_json(200, cards_summary())
                    from urllib.parse import unquote
                    one = cards_one(unquote(m.group(1)))
                    return self.send_json(200, one) if one else self.send_json(404, {"error": "없는 선택지입니다"})
                except (OSError, KeyError, ValueError) as e:
                    return self.send_json(503, {"error": f"유형별 인기작 자료를 읽지 못했습니다({e.__class__.__name__}). scripts/31_build_works_index.py 와 32_build_cards.py 를 먼저 실행해 주세요", "code": "noindex"})
                except Exception as e:  # noqa: BLE001 — 예상하지 못한 오류도 응답 없이 끊지 않는다(끊기면 화면에는 '연결 프로그램이 꺼져 있음'으로 잘못 보인다)
                    return self.send_json(500, {"error": f"유형별 인기작 자료를 처리하다 오류가 났습니다({e.__class__.__name__})"})
            if self.path.startswith("/api/usage"):
                return self.send_json(200, usage_summary())
            if self.path.startswith("/api/store"):
                try:
                    data = read_state()
                except OSError as e:
                    return self.send_json(500, {"error": f"'작업/상태.json'을 열 수 없습니다({e.__class__.__name__}). 브라우저에만 저장됩니다."})
                moved, CORRUPT["moved"] = CORRUPT["moved"], False
                return self.send_json(200, {"data": data, "corrupt": moved})
            return self.send_json(404, {"error": "없는 주소입니다"})
        if not VIEWER.exists():   # 웹 버전용 연결 프로그램 묶음에는 화면 파일이 없다. 화면은 웹사이트에서 연다
            self.send_response(302)
            self.send_header("Location", SITE_ORIGINS[0] + "/")
            self.send_header("Content-Length", "0")
            self.end_headers()
            return None
        return super().do_GET()

    def do_POST(self):
        if not self.path.startswith(("/api/ai", "/api/store", "/api/file", "/api/cancel", "/api/diagnose", "/api/index", "/api/datadir")):
            return self.send_json(404, {"error": "없는 주소입니다"})
        if not self.local_only() or "application/json" not in (self.headers.get("Content-Type") or ""):
            return self.send_json(403, {"error": "이 컴퓨터의 뷰어에서만 쓸 수 있습니다"})
        if not secrets.compare_digest(self.headers.get("X-Viewer-Token") or "", TOKEN):
            return self.send_json(403, {"error": "뷰어를 새로 고친 뒤에 다시 시도해 주세요", "code": "token"})
        if self.path.startswith("/api/cancel"):
            try:
                n = int(self.headers.get("Content-Length") or 0)
                body = json.loads(self.rfile.read(n).decode("utf-8")) if 0 < n < 2000 else {}
                rid = str(body.get("id") or "") if isinstance(body, dict) else ""
            except (ValueError, UnicodeDecodeError):
                rid = ""
            if rid and rid in RUNNING:
                CANCELLED.add(rid)
            return self.send_json(200, {"ok": True})
        if self.path.startswith("/api/index"):
            # 웹사이트의 색인을 이 컴퓨터에 받아 둔다. 뷰어 웹사이트에서 온 요청만 받는다(이 컴퓨터의 다른 화면이 덮어쓰지 못하게)
            if not self.from_site():
                return self.send_json(403, {"error": "뷰어 웹사이트에서만 쓸 수 있습니다"})
            try:
                n = int(self.headers.get("Content-Length") or 0)
                if n <= 0 or n > MAX_INDEX_PART * 2:
                    raise ValueError
                req = json.loads(self.rfile.read(n).decode("utf-8"))
                if not isinstance(req, dict):
                    raise TypeError
                if "commit" in req:
                    ver, parts = str(req.get("commit") or "")[:64], int(req.get("parts") or 0)
                    if not ver or not 1 <= parts <= 20:
                        raise ValueError
                    index_commit(ver, parts)
                    return self.send_json(200, {"ok": True, "index": ver})
                name, text = str(req.get("name") or ""), req.get("text")
                if not INDEX_PART.match(name) or not isinstance(text, str):
                    raise ValueError
                index_part(name, text)
                return self.send_json(200, {"ok": True})
            except (ValueError, TypeError, UnicodeDecodeError):
                return self.send_json(400, {"error": "요청 형식이 올바르지 않습니다"})
            except OSError as e:
                return self.send_json(500, {"error": f"색인을 저장하지 못했습니다({e.__class__.__name__})"})
        if self.path.startswith("/api/datadir"):
            try:
                n = int(self.headers.get("Content-Length") or 0)
                req = json.loads(self.rfile.read(n).decode("utf-8")) if 0 < n < 4000 else None
                if not isinstance(req, dict):
                    raise TypeError
                path = pick_folder() if req.get("pick") else str(req.get("path") or "").strip()
                if not path:
                    return self.send_json(200, {"ok": False, "cancelled": True})
                with DIAG_LOCK:
                    if "mod" not in DIAG:
                        _load_diag()
                root = DIAG["mod"].data_root(path)
                if not root:
                    return self.send_json(200, {"ok": False, "error": f"'{path}'에서 원자료를 찾지 못했습니다. records, adult 폴더가 든 data 폴더를 골라 주세요"})
                write_config(data_dir=str(root))
                return self.send_json(200, {"ok": True, "data_dir": str(root)})
            except (ValueError, TypeError, UnicodeDecodeError):
                return self.send_json(400, {"error": "요청 형식이 올바르지 않습니다"})
            except (OSError, subprocess.SubprocessError) as e:
                return self.send_json(500, {"error": str(e) if isinstance(e, OSError) and e.args and isinstance(e.args[0], str) else f"폴더를 고르지 못했습니다({e.__class__.__name__})"})
        if self.path.startswith("/api/diagnose"):
            try:
                n = int(self.headers.get("Content-Length") or 0)
                body = json.loads(self.rfile.read(n).decode("utf-8")) if 0 < n < 20000 else None
                syn = body.get("synopsis") if isinstance(body, dict) else None
                if syn is not None:   # 줄거리 비교: 작품 id 목록 → 원자료 줄거리
                    if not isinstance(syn, list) or not syn or len(syn) > 10 or not all(isinstance(o, str) and len(o) < 64 for o in syn):
                        raise ValueError
                    try:
                        return self.send_json(200, {"synopsis": synopsis(syn)})
                    except LookupError:
                        return self.send_json(409, {"error": "원자료 폴더가 연결되지 않아 줄거리를 찾지 못했습니다", "code": "nodata"})
                    except Exception as e:  # noqa: BLE001 — 예상하지 못한 오류도 응답 없이 끊지 않는다
                        return self.send_json(500, {"error": f"줄거리를 읽지 못했습니다({e.__class__.__name__})"})
                opts = body.get("opts") if isinstance(body, dict) else None
                if not isinstance(opts, list) or not opts or len(opts) > 200 or not all(isinstance(o, str) and len(o) < 64 for o in opts):
                    raise ValueError
            except (ValueError, UnicodeDecodeError):
                return self.send_json(400, {"error": "요청 형식이 올바르지 않습니다"})
            try:
                return self.send_json(200, diagnose(opts))
            except (OSError, KeyError, ValueError) as e:
                # 색인 파일(data/index)이 없거나 형식이 맞지 않을 때
                return self.send_json(503, {"error": f"진단 색인을 읽지 못했습니다({e.__class__.__name__}). scripts/31_build_works_index.py 와 32_build_cards.py 를 먼저 실행해 주세요", "code": "noindex"})
            except Exception as e:  # noqa: BLE001 — 예상하지 못한 오류도 응답 없이 끊지 않는다
                return self.send_json(500, {"error": f"진단을 계산하다 오류가 났습니다({e.__class__.__name__})"})
        if self.path.startswith(("/api/store", "/api/file")):
            try:
                n = int(self.headers.get("Content-Length") or 0)
                if n <= 0 or n > MAX_STATE:
                    raise ValueError
                req = json.loads(self.rfile.read(n).decode("utf-8"))
                if not isinstance(req, dict):   # 객체가 아닌 JSON은 응답 없이 끊기지 않게 400으로 돌려준다
                    raise TypeError
                if self.path.startswith("/api/store"):
                    if not isinstance(req.get("data"), dict):
                        raise ValueError
                    try:
                        write_state(req["data"], req.get("base"))
                    except Stale:
                        return self.send_json(409, {"error": "다른 창에서 먼저 저장했습니다", "code": "stale"})
                    return self.send_json(200, {"ok": True})
                return self.send_json(200, {"ok": True, "path": write_file(str(req.get("folder") or ""), str(req.get("name") or ""), str(req.get("text") or ""))})
            except (ValueError, TypeError, UnicodeDecodeError):
                return self.send_json(400, {"error": "요청 형식이 올바르지 않습니다"})
            except OSError as e:
                return self.send_json(500, {"error": f"파일을 쓰지 못했습니다: {e.__class__.__name__}"})
        if not CLAUDE:
            return self.send_json(503, {"error": "Claude Code를 찾지 못했습니다. 터미널에서 claude 명령이 실행되는지 확인해 주세요"})
        try:
            n = int(self.headers.get("Content-Length") or 0)
            if n <= 0 or n > MAX_PROMPT * 4 + 2000:
                raise ValueError
            req = json.loads(self.rfile.read(n).decode("utf-8"))
            if not isinstance(req, dict):
                raise TypeError
            prompt, model, rid = str(req.get("prompt") or "").strip(), str(req.get("model") or "sonnet"), str(req.get("id") or "")[:64]
            if len(prompt) > MAX_PROMPT:
                return self.send_json(400, {"error": "보낼 글이 너무 깁니다({}자). 한 번에 {}자까지만 보낼 수 있습니다. 원작 메모나 인물 시트를 줄여 주세요".format(format(len(prompt), ","), format(MAX_PROMPT, ",")), "code": "toolong"})
            if not prompt or model not in MODEL_IDS:
                raise ValueError
        except (ValueError, TypeError, UnicodeDecodeError):
            return self.send_json(400, {"error": "요청 형식이 올바르지 않습니다"})
        if not SLOTS.acquire(blocking=False):
            return self.send_json(429, {"error": "이미 다른 요청 두 개를 쓰는 중입니다. 끝난 뒤에 다시 눌러 주세요"})
        try:
            res = ask_claude(prompt, model, rid, self.connection)
        except Cancelled:
            log_cancel(model)
            sys.stderr.write("[{}] 요청이 중단되었습니다\n".format(datetime.now().astimezone().strftime("%H:%M:%S")))
            try:
                return self.send_json(499, {"error": "중단했습니다", "code": "cancelled"})
            except OSError:
                return None
        except subprocess.TimeoutExpired:
            return self.send_json(504, {"error": f"Claude의 응답이 {int(TIMEOUT // 60):d}분을 넘겨 멈췄습니다. 다시 시도하거나 더 빠른 모델을 골라 주세요"})
        except RuntimeError as e:
            return self.send_json(502, {"error": f"Claude 요청이 실패했습니다: {e}"})
        except OSError as e:
            # claude 실행 파일이 없어졌거나 권한이 없을 때. 응답 없이 끊기면 화면에는 '연결 프로그램이 꺼져 있음'으로 잘못 보인다
            try:
                return self.send_json(502, {"error": f"Claude Code를 실행하지 못했습니다({e.__class__.__name__}). 터미널에서 claude 명령이 실행되는지 확인해 주세요"})
            except OSError:
                return None
        finally:
            SLOTS.release()
        log_usage(res["model"], res["usage"])
        res["total"] = usage_summary()
        return self.send_json(200, res)


def main():
    try:
        srv = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    except OSError:
        sys.exit(f"포트 {int(PORT):d} 를 이미 다른 프로그램이 쓰고 있습니다. 뷰어가 이미 열려 있다면 브라우저에서 http://127.0.0.1:{int(PORT):d} 로 들어가면 됩니다.")
    try:
        ensure_dirs()
    except OSError as e:
        # 작업 폴더를 만들 수 없어도 서버는 켠다(화면과 AI 쓰기는 된다). 저장할 때 오류를 알린다
        print(f"주의: 작업 폴더를 만들지 못했습니다({e.__class__.__name__}). 저장하려면 {WORK} 를 확인해 주세요.")
    print(f"뷰어: http://127.0.0.1:{int(PORT):d}" if VIEWER.exists() else f"뷰어 웹사이트: {SITE_ORIGINS[0]} (이 창을 켜 둔 채로 웹사이트를 쓰면 AI 기능이 이 컴퓨터의 Claude Code로 동작합니다)")
    print(f"작업 폴더: {WORK}")
    print("Claude Code: %s" % (CLAUDE or "찾지 못함(AI로 채우기는 Gemini 키로만 쓸 수 있습니다)"))
    print("끝내려면 이 창에서 Control+C 를 누르거나 창을 닫습니다.")
    sys.stdout.flush()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
