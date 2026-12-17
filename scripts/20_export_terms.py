# -*- coding: utf-8 -*-
"""뷰어에 쓰인 용어 전체를 viewer/용어집.md 로 내보낸다. data.js 를 고친 뒤에 다시 실행한다.
실행: python3 scripts/20_export_terms.py
화면 문구(UI 목록)는 index.html 을 고칠 때 이 파일의 목록도 함께 고친다.
"""
import io, json, subprocess
V = "/Users/conanconan/BL/viewer/"
# 2) 용어집: data.js 의 칸·선택지와 화면 문구를 key 와 함께 내보낸다
js = ("global.window={};require('%sdata.js');try{require('%soptions.js')}catch(e){};var D=window.DATA,X=window.EXTRA||{};"
      "D.slots.forEach(function(s){(X[s.id]||[]).forEach(function(e){if(!s.options.some(function(o){return o.label===e.label}))s.options.push(e)})});"
      "process.stdout.write(JSON.stringify(D))") % (V, V)
D = json.loads(subprocess.check_output(["node", "-e", js]).decode("utf-8"))
UI = [
 ("ui.brand", u"BL 스토리 조합"), ("ui.preset.button", u"인기작에서 시작하기"), ("ui.preset.sub", u"검증된 조합을 불러와 일부만 바꿉니다"),
 ("ui.wild.title", u"뻔하지 않은 설정 섞기"), ("ui.wild.0", u"안 섞기"), ("ui.wild.1", u"하나만"), ("ui.wild.9", u"마음껏"),
 ("ui.wild.help", u"레이싱, 타임루프처럼 흔하지 않은 설정을 조합에 넣을지 정합니다. 누르면 바로 다시 뽑습니다."),
 ("ui.strict.title", u"어울리는 것끼리만 뽑기"), ("ui.strict.1", u"켜기"), ("ui.strict.0", u"끄기"),
 ("ui.strict.help", u"켜면 \"사극인데 재벌\"처럼 안 맞는 조합이 나오지 않습니다. 끄면 엉뚱한 조합도 나옵니다."),
 ("ui.saved.title", u"저장한 조합"), ("ui.saved.memo", u"메모"), ("ui.export", u"파일로 내보내기"), ("ui.import", u"불러오기"),
 ("ui.kicker", u"이번 조합"), ("ui.origin", u"출발점"), ("ui.flag.rare", u"드묾"), ("ui.flag.rare.list", u"뻔하지 않은 설정"), ("ui.flag.clash", u"안 어울림"), ("ui.flag.mine", u"직접 입력"),
 ("ui.roll", u"다시 뽑기"), ("ui.unlock", u"잠금 풀기"), ("ui.save", u"저장"), ("ui.gomake", u"이 조합으로 만들기 ↓"),
 ("ui.sub.top", u"공의 태도"), ("ui.sub.bottom", u"수의 태도"), ("ui.sub.tone", u"분위기"),
 ("ui.row.off", u"쓰지 않음"), ("ui.tip.toggle", u"이 칸 쓰기/끄기"), ("ui.tip.one", u"이 칸만 다시 뽑기"), ("ui.tip.lock", u"잠금"),
 ("ui.make.title", u"이 조합으로 만들기"), ("ui.ai.fill", u"AI로 채우기"), ("ui.ai.again", u"AI로 다시 쓰기"), ("ui.prompt.copy", u"프롬프트 복사"), ("ui.key", u"Gemini 키 설정"),
 ("ui.panel.input", u"직접 입력"), ("ui.panel.add", u"넣기"), ("ui.panel.source", u"선택지의 바탕"), ("ui.log.title", u"업데이트 내역"),
 ("ui.skel.trailer.cols", u"시간 / 컷 / 내용"), ("ui.skel.single.cols", u"시간 / 장면 / 내용"), ("ui.skel.series.cols", u"화 / 구간 / 이번 화의 사건 / 복선과 반전 / 끊는 장면"),
 ("ui.skel.single.scenes", u"첫 3초 훅 / 상황 / 붙음 / 가까워지는 순간 / 급전 / 선택 / 마지막 이미지"),
 ("ui.skel.trailer.cuts", u"훅 / 세계관 / 감정이 쌓임 / 반전의 질문 / 제목"),
 ("ui.skel.series.phases", u"만남 / 끌림 / 위기 / 되찾음"),
]
out = []
w = out.append
w(u"# BL 스토리 조합 뷰어 용어집")
w(u"")
w(u"- 기준 버전: v%s (2026-12-17)" % D["version"])
w(u"- 원본 파일: `viewer/data.js`(칸과 선택지), `viewer/index.html`(화면 문구)")
w(u"")
w(u"## 고쳐서 돌려주는 방법")
w(u"")
w(u"1. 표의 **첫 칸(위치)은 그대로 두십시오.** 이 값으로 어느 용어인지 찾습니다.")
w(u"2. 바꾸고 싶은 줄의 **마지막 칸(바꿀 용어)**에만 새 용어를 적습니다. 그대로 둘 줄은 비워 둡니다.")
w(u"3. 새 선택지를 넣고 싶으면 해당 칸의 표 아래에 `+ 새 선택지 이름` 형식으로 한 줄씩 적습니다.")
w(u"4. 지우고 싶은 줄은 바꿀 용어 칸에 `삭제`라고 적습니다.")
w(u"5. 고친 내용을 이 파일 전체로 붙여 넣어도 되고, 고친 줄만 붙여 넣어도 됩니다.")
w(u"")
def table(rows, extra=False):
    w(u"| 위치 | 현재 용어 |%s 바꿀 용어 |" % (u" 설명 |" if extra else ""))
    w(u"|---|---|%s---|" % ("---|" if extra else ""))
    for r in rows:
        cells = [u"`%s`" % r[0], r[1].replace("|", "/")] + ([r[2].replace("|", "/")] if extra else []) + [u""]
        w(u"| " + u" | ".join(cells) + u" |")
    w(u"")
w(u"## 1. 화면 문구")
w(u"")
table(UI)
w(u"## 2. 칸 묶음과 칸 이름")
w(u"")
table([("group.%s" % g["id"], g["name"]) for g in D["groups"]] + [("slot.%s.name" % s["id"], s["name"]) for s in D["slots"]])
w(u"## 3. 칸별 선택지")
w(u"")
gname = {g["id"]: g["name"] for g in D["groups"]}
for s in D["slots"]:
    w(u"### %s · %s (`slot.%s`)" % (gname[s["group"]], s["name"], s["id"]))
    w(u"")
    w(u"선택지의 바탕: %s" % s.get("source", ""))
    w(u"")
    has_desc = any(o.get("desc") for o in s["options"])
    rows = []
    for o in s["options"]:
        tag = u" (드묾)" if o.get("rare") else u""
        rows.append(("opt.%s.%s" % (s["id"], o["id"]), o["label"] + tag) + ((o.get("desc", ""),) if has_desc else ()))
    table(rows, has_desc)
w(u"## 4. 형식")
w(u"")
table([("format.%s" % f["id"], f["label"], f.get("note", "")) for f in D["formats"]], True)
w(u"## 5. 인기작에서 시작하기")
w(u"")
table([("preset.%s" % p["id"], p["title"], p["summary"]) for p in D["presets"]], True)
io.open(V + u"용어집.md", "w", encoding="utf-8").write(u"\n".join(out) + u"\n")
print("ok", sum(len(s["options"]) for s in D["slots"]), len(UI))
