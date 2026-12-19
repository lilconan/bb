"""버전 찍기: 사용자가 "이게 버전 1", "이건 버전 1.1"이라고 정하면 실행한다.

지금 뷰어의 선택지 전체를 그 버전의 기준으로 저장하고, 바로 앞 버전과 비교하여
칸마다 추가된 선택지와 빠진 선택지를 viewer/versions.js 에 기록한다(뷰어의 '업데이트 내역'이 이 파일을 읽는다).

실행: python3 scripts/25_release.py 1.1 "이번 버전의 한 줄 메모"
- 첫 버전은 항목을 나열하지 않고 칸별 개수만 적는다.
- 같은 버전 번호로 다시 실행하면 그 버전의 기록을 새로 만든다.
"""
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
V = ROOT / "viewer"
SNAP = V / "versions"
SNAP.mkdir(exist_ok=True)


def current():
    js = (f"global.window={{}};require('{V}/data.js');try{{require('{V}/options.js')}}catch(e){{}};try{{require('{V}/my-options.js')}}catch(e){{}};var D=window.DATA,X=window.EXTRA||{{}},M=window.MY||{{}};"
          "D.slots.forEach(function(s){(X[s.id]||[]).concat(M[s.id]||[]).forEach(function(e){if(e&&e.label&&!s.options.some(function(o){return o.label===e.label}))s.options.push(e)})});"
          "process.stdout.write(JSON.stringify({groups:D.groups,slots:D.slots.map(function(s){return {id:s.id,name:s.name,group:s.group,options:s.options.map(function(o){return o.label})}}),"
          "presets:(D.presets||[]).map(function(p){return p.title})}))")
    return json.loads(subprocess.check_output(["node", "-e", js]).decode("utf-8"))


def main():
    if len(sys.argv) < 2:
        sys.exit('사용법: python3 scripts/25_release.py 1.1 "한 줄 메모"')
    ver, note = sys.argv[1].lstrip("vV"), (sys.argv[2] if len(sys.argv) > 2 else "")
    cur = current()
    path = V / "versions.js"
    versions = []
    if path.exists():
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        versions = json.loads(text[text.index("["):text.rindex("]") + 1])
    versions = [x for x in versions if x["v"] != ver]
    prev = versions[0] if versions else None
    gname = {g["id"]: g["name"] for g in cur["groups"]}
    entry = {"v": ver, "date": datetime.now().astimezone().date().isoformat(), "note": note, "total": sum(len(s["options"]) for s in cur["slots"]),
             "counts": [{"slot": gname[s["group"]] + " · " + s["name"], "n": len(s["options"])} for s in cur["slots"]], "changes": []}
    if prev:
        with open(SNAP / ("v{}.json".format(prev["v"])), encoding="utf-8") as fh:
            old = json.load(fh)
        old_slots = {s["id"]: s for s in old["slots"]}
        for s in cur["slots"]:
            before = set(old_slots.get(s["id"], {}).get("options", []))
            now = s["options"]
            added = [x for x in now if x not in before]
            removed = [x for x in old_slots.get(s["id"], {}).get("options", []) if x not in set(now)]
            if added or removed:
                entry["changes"].append({"slot": gname[s["group"]] + " · " + s["name"], "new_slot": s["id"] not in old_slots, "added": added, "removed": removed})
        for sid, s in old_slots.items():
            if sid not in {x["id"] for x in cur["slots"]}:
                entry["changes"].append({"slot": s["name"], "gone_slot": True, "added": [], "removed": s["options"]})
        op, np_ = set(old.get("presets", [])), cur["presets"]
        pa, pr = [x for x in np_ if x not in op], [x for x in old.get("presets", []) if x not in set(np_)]
        if pa or pr:
            entry["changes"].append({"slot": "인기작에서 시작하기", "added": pa, "removed": pr})
        entry["added_total"] = sum(len(c["added"]) for c in entry["changes"])
        entry["removed_total"] = sum(len(c["removed"]) for c in entry["changes"])
    with open(SNAP / (f"v{ver}.json"), "w", encoding="utf-8") as fh:
        json.dump(cur, fh, ensure_ascii=False)
    versions.insert(0, entry)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("// 버전 기록. scripts/25_release.py 가 만든다. 직접 고치지 않는다.\nwindow.VERSIONS = " + json.dumps(versions, ensure_ascii=False, indent=1) + ";\n")
    print("버전 {} 기록 완료: 선택지 {:d}개{}".format(ver, int(entry["total"]), (", 추가 {:d}개, 제외 {:d}개".format(int(entry["added_total"]), int(entry["removed_total"]))) if prev else " (첫 버전)"))


if __name__ == "__main__":
    main()
