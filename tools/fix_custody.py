#!/usr/bin/env python3
import json, re
from pathlib import Path

def append_to_beat(path, n, clause):
    p = Path(path)
    lines = p.read_text().splitlines(keepends=True)
    if any(clause in l for l in lines):
        print(f"{path}: already")
        return
    start = next((i for i, l in enumerate(lines) if re.match(rf"^\s*{n}\s", l)), None)
    if start is None:
        raise SystemExit(f"MISS {path}: beat {n}")
    j = start + 1
    while j < len(lines):
        l = lines[j]
        if not l.strip() or re.match(r"^\s*\d+\s", l) or re.match(r"^(exit_hook|sex_blocks|orbs|props|beats)", l):
            break
        j += 1
    lines.insert(j, "   " + clause + "\n")
    p.write_text("".join(lines))
    print(f"{path}: beat {n} +clause")

for path, n, clause in [
    ("cards/011.md", 1, "The fire axe is not on anyone. It stayed in the map room."),
    ("cards/014.md", 7, "The satcom is open on the floor beside him."),
    ("cards/015.md", 7, "Alice has the emitter off the Level 17 bench and in her hand before the first clears the door."),
    ("cards/018.md", 9, "The emitter is on her hip."),
    ("cards/019.md", 6, "The emitter is down on the bunk between them."),
    ("cards/020.md", 1, "The satcom goes face-down on the bunk and stays there."),
    ("cards/020.md", 5, "The emitter is on her hip and the room knows what it is."),
    ("cards/021.md", 9, "Alice's emitter up into Caesar's abdomen at full and he goes down on his knees."),
    ("cards/022.md", 1, "The emitter is knocked out of Alice's hand and skids under a crate."),
    ("cards/022.md", 5, "The emitter got back out from under the crate and into her hand."),
    ("cards/022.md", 9, "The satcom open on the console."),
    ("cards/023.md", 7, "Alice has the emitter out and does not fire it."),
    ("cards/024.md", 5, "The emitter is down on the table."),
    ("cards/025.md", 1, "Alice has the emitter out."),
    ("cards/026.md", 9, "The emitter set down on the reading table."),
    ("cards/027.md", 9, "Alice's emitter up into his abdomen at arm's length and the trigger at the stop."),
]:
    append_to_beat(path, n, clause)

r = Path("state/rulings.md")
t = r.read_text()
add = ""
if "R-028" not in t:
    add += "\n## R-028 — A — emitter acquisition moves to ch15\nCloses I24. The Level 17 bench is on the descent, not the ground corridor. Acquisition moves ch14 to ch15; the ch15 security-room beat carries it and Alice is seen to take it and hold it before the dogs clear the door.\n"
if "R-029" not in t:
    add += "\n## R-029 — A — Caesar emitter use is ch21, not ch17\nCloses I25. Caesar is Arc 12 (ch20-21). The inventory put the use at ch17, which is Arc 10 and has no Caesar. Moves to ch21; the ch21 sweep beat carries it.\n"
if add:
    r.write_text(t.rstrip() + "\n" + add)
    print("rulings.md: appended")

b = Path("state/burndown.json")
d = json.loads(b.read_text())
ids = {i["id"] for i in d["items"]}
for rid, title, files, closed in [
    ("I24", "emitter acquired ch14, beats put it at ch15", ["bible/inventory.md", "cards/014.md", "cards/015.md"], "R-028"),
    ("I25", "inventory puts Caesar emitter use at ch17, Caesar is Arc 12", ["bible/inventory.md", "cards/021.md"], "R-029"),
]:
    if rid in ids:
        print(f"{rid} exists")
        continue
    d["items"].append({"id": rid, "class": "I", "status": "closed",
                       "title": title, "files": files,
                       "depends_on": [], "closed_by": closed})
    print(f"{rid} added")
b.write_text(json.dumps(d, indent=2) + "\n")
