"""뷰어에 쓰인 용어 전체를 viewer/용어집.md 로 내보낸다. data.js 를 고친 뒤에 다시 실행한다.
실행: python3 scripts/20_export_terms.py
화면 문구(UI 목록)는 index.html 을 고칠 때 이 파일의 목록도 함께 고친다.
"""
import json
import subprocess

V = "/Users/conanconan/BL/viewer/"
# 2) 용어집: data.js 의 칸·선택지와 화면 문구를 key 와 함께 내보낸다
js = (f"global.window={{}};require('{V}data.js');try{{require('{V}options.js')}}catch(e){{}};var D=window.DATA,X=window.EXTRA||{{}};"
      "D.slots.forEach(function(s){(X[s.id]||[]).forEach(function(e){if(!s.options.some(function(o){return o.label===e.label}))s.options.push(e)})});"
      "process.stdout.write(JSON.stringify(D))")
D = json.loads(subprocess.check_output(["node", "-e", js]).decode("utf-8"))
UI = [
 ("ui.brand", "BL 스토리 조합"), ("ui.preset.button", "인기작에서 시작하기"), ("ui.preset.sub", "검증된 조합을 불러와 일부만 바꿉니다"),
 ("ui.wild.title", "뻔하지 않은 설정 섞기"), ("ui.wild.0", "안 섞기"), ("ui.wild.1", "하나만"), ("ui.wild.9", "마음껏"),
 ("ui.wild.help", "레이싱, 타임루프처럼 흔하지 않은 설정을 조합에 넣을지 정합니다. 누르면 바로 다시 뽑습니다."),
 ("ui.strict.title", "어울리는 것끼리만 뽑기"), ("ui.strict.1", "켜기"), ("ui.strict.0", "끄기"),
 ("ui.strict.help", "켜면 \"사극인데 재벌\"처럼 안 맞는 조합이 나오지 않습니다. 끄면 엉뚱한 조합도 나옵니다."),
 ("ui.saved.title", "저장한 조합"), ("ui.saved.memo", "메모"), ("ui.export", "파일로 내보내기"), ("ui.import", "불러오기"),
 ("ui.kicker", "이번 조합"), ("ui.origin", "출발점"), ("ui.flag.rare", "드묾"), ("ui.flag.rare.list", "뻔하지 않은 설정"), ("ui.flag.clash", "안 어울림"), ("ui.flag.mine", "직접 입력"),
 ("ui.roll", "다시 뽑기"), ("ui.unlock", "잠금 풀기"), ("ui.save", "저장"), ("ui.gomake", "이 조합으로 만들기 ↓"),
 ("ui.sub.top", "공의 태도"), ("ui.sub.bottom", "수의 태도"), ("ui.sub.tone", "분위기"),
 ("ui.row.off", "쓰지 않음"), ("ui.tip.toggle", "이 칸 쓰기/끄기"), ("ui.tip.one", "이 칸만 다시 뽑기"), ("ui.tip.lock", "잠금"),
 ("ui.make.title", "이 조합으로 만들기"), ("ui.ai.fill", "AI로 채우기"), ("ui.ai.again", "AI로 다시 쓰기"), ("ui.prompt.copy", "프롬프트 복사"), ("ui.key", "Gemini 키 설정"),
 ("ui.panel.input", "직접 입력"), ("ui.panel.add", "넣기"), ("ui.panel.source", "선택지의 바탕"), ("ui.log.title", "업데이트 내역"),
 ("ui.skel.trailer.cols", "시간 / 컷 / 내용"), ("ui.skel.single.cols", "시간 / 장면 / 내용"), ("ui.skel.series.cols", "화 / 구간 / 이번 화의 사건 / 복선과 반전 / 끊는 장면"),
 ("ui.skel.single.scenes", "첫 3초 훅 / 상황 / 붙음 / 가까워지는 순간 / 급전 / 선택 / 마지막 이미지"),
 ("ui.skel.trailer.cuts", "훅 / 세계관 / 감정이 쌓임 / 반전의 질문 / 제목"),
 ("ui.skel.series.phases", "만남 / 끌림 / 위기 / 되찾음"),
]
out = []
w = out.append
w("# BL 스토리 조합 뷰어 용어집")
w("")
w("- 기준 버전: v{} (2026-12-17)".format(D["version"]))
w("- 원본 파일: `viewer/data.js`(칸과 선택지), `viewer/index.html`(화면 문구)")
w("")
w("## 고쳐서 돌려주는 방법")
w("")
w("1. 표의 **첫 칸(위치)은 그대로 두십시오.** 이 값으로 어느 용어인지 찾습니다.")
w("2. 바꾸고 싶은 줄의 **마지막 칸(바꿀 용어)**에만 새 용어를 적습니다. 그대로 둘 줄은 비워 둡니다.")
w("3. 새 선택지를 넣고 싶으면 해당 칸의 표 아래에 `+ 새 선택지 이름` 형식으로 한 줄씩 적습니다.")
w("4. 지우고 싶은 줄은 바꿀 용어 칸에 `삭제`라고 적습니다.")
w("5. 고친 내용을 이 파일 전체로 붙여 넣어도 되고, 고친 줄만 붙여 넣어도 됩니다.")
w("")
def table(rows, extra=False):
    w("| 위치 | 현재 용어 |%s 바꿀 용어 |" % (" 설명 |" if extra else ""))
    w("|---|---|%s---|" % ("---|" if extra else ""))
    for r in rows:
        cells = [f"`{r[0]}`", r[1].replace("|", "/")] + ([r[2].replace("|", "/")] if extra else []) + [""]
        w("| " + " | ".join(cells) + " |")
    w("")
w("## 1. 화면 문구")
w("")
table(UI)
w("## 2. 칸 묶음과 칸 이름")
w("")
table([("group.{}".format(g["id"]), g["name"]) for g in D["groups"]] + [("slot.{}.name".format(s["id"]), s["name"]) for s in D["slots"]])
w("## 3. 칸별 선택지")
w("")
gname = {g["id"]: g["name"] for g in D["groups"]}
for s in D["slots"]:
    w("### {} · {} (`slot.{}`)".format(gname[s["group"]], s["name"], s["id"]))
    w("")
    w("선택지의 바탕: {}".format(s.get("source", "")))
    w("")
    has_desc = any(o.get("desc") for o in s["options"])
    rows = []
    for o in s["options"]:
        tag = " (드묾)" if o.get("rare") else ""
        rows.append(("opt.{}.{}".format(s["id"], o["id"]), o["label"] + tag) + ((o.get("desc", ""),) if has_desc else ()))
    table(rows, has_desc)
w("## 4. 형식")
w("")
table([("format.{}".format(f["id"]), f["label"], f.get("note", "")) for f in D["formats"]], True)
w("## 5. 인기작에서 시작하기")
w("")
table([("preset.{}".format(p["id"]), p["title"], p["summary"]) for p in D["presets"]], True)
with open(V + "용어집.md", "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
print("ok", sum(len(s["options"]) for s in D["slots"]), len(UI))
