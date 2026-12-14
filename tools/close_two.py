#!/usr/bin/env python3
import json, re
from pathlib import Path

def replace_line(path, old, new):
    p = Path(path)
    t = p.read_text()
    if old in t:
        p.write_text(t.replace(old, new, 1))
        print(f"{path}: ok")
    elif new in t:
        print(f"{path}: already")
    else:
        raise SystemExit(f"MISS {path}: {old[:50]!r}")

def insert_beats(path, new_beats):
    p = Path(path)
    t = p.read_text()
    if new_beats[0][1][:40] in t:
        print(f"{path}: already")
        return
    m = re.search(r"^exit_hook:", t, re.M)
    if not m:
        raise SystemExit(f"MISS {path}: no exit_hook")
    block = "".join(f" {n} {txt}\n" for n, txt in new_beats)
    p.write_text(t[:m.start()] + block + t[m.start():])
    print(f"{path}: +{len(new_beats)} beats")

# --- item 1: Caesar kill staged in 021 ---
replace_line("cards/021.md",
    "Alice's emitter up into Caesar's abdomen at full and he goes down on his knees.",
    "Caesar's second wind through the crates and the fight dragged to the ground behind them.")

insert_beats("cards/021.md", [
    (10, "Yi Ran's full release with the consciousness and the killer intent in\n   the one fit and no guard on it. He goes to both knees, roaring."),
    (11, "Alice's emitter at full into him and he stops moving. Alice dashes\n   his head out with the butt of the emitter, his hands still up. Yi\n   Ran's left nostril and out cold. The Captain logs the body as cargo."),
])

replace_line("cards/021.md",
    "exit_hook: Caesar's second wind through the crates, and Yi Ran's eyes already closed.",
    "exit_hook: Ah Rou's hands still in the rack, and the first interlock\ngoing over under them.")

# --- item 2: cards 002, 003, 004 ---
Path("cards/002.md").write_text("""ch: 002
arc: 1
pov: cheng-yu
day: 1 clock: 14:40 moon: waning
wc: 3000 sex: 900 dlg: 1200
beats:
 1 Five hours on. The hall has people in it and no water plan. Du Lan
   starts a water count because nobody else will.
 2 Jia Bao arrives, out of breath, from the same lecture hall, and is
   the only one who came. Cheng Yu's phone is in his hand and there is
   no signal on it.
 3 Su Min argues the building should be abandoned and loses. She is
   right and cannot say why.
 4 Kang Rui holds a trolley in a doorway without being asked. Cheng Yu
   counts it and puts him down as useful.
 5 Night. The bar on the fire door has moved. Nobody moved it.
exit_hook: The bar on the fire door has moved and nobody in the hall
moved it.
sex_blocks: 1, 4, 5 (the hall filling as scenery; the trolley; the
night)
orbs: none
props: phone, water count, trolley, fire door, bar
""")
print("cards/002.md: written")

Path("cards/003.md").write_text("""ch: 003
arc: 2
pov: cheng-yu
day: 3 clock: 08:10 moon: waning
wc: 3000 sex: 900 dlg: 1200
beats:
 1 The water count will not stretch. Mo Li, over from the library,
   unnamed, prices it and reads the figure out and it says library.
 2 Wei Dong runs the mutiny on that figure. Takes four. Goes first.
 3 Su Min leaves alone at dawn ahead of them. No apology, no goodbye.
 4 The service lane. Kang Rui opens his shin on a bolt. Cheng Yu stays
   because the count said the hall holds until morning. The phone is in
   his pocket and he does not look at it.
 5 Midnight. Wei Dong back, defeated, sullen, no apology.
exit_hook: Wei Dong back at midnight, defeated, sullen, and no apology.
sex_blocks: 1, 4, 5 (the hall emptying; the service lane; the night)
orbs: none
props: phone, water count, service lane, bolt
""")
print("cards/003.md: written")

Path("cards/004.md").write_text("""ch: 004
arc: 3
pov: cheng-yu
day: 5 clock: 16:00 moon: waning
wc: 3000 sex: 900 dlg: 1200
beats:
 1 Two days of Wei Dong in the corner. The hall is going.
 2 Cheng Yu takes the service lane alone to look at the library.
 3 Through the glass: Yi Ran. Eleven years and she is forty feet away
   and behind a door he cannot open until morning.
 4 Back at the hall he puts the phone down on the bedroll, counts the
   hours, and does not sleep.
exit_hook: He counts the hours to morning and does not sleep, and the
library glass is still in front of him.
sex_blocks: 1, 2, 4 (the hall going; the lane; the night)
orbs: none
props: phone, service lane, glass
""")
print("cards/004.md: written")

# --- rulings + burndown ---
r = Path("state/rulings.md")
t = r.read_text()
add = ""
if "R-030" not in t:
    add += "\n## R-030 — A — Caesar kill staged in ch21\nCloses I26. The death shape is locked but no beat carried it. Beats 10 and 11 of ch21 stage the release, the emitter at full and the head dashed with the butt; the exit hook moves to Ah Rou at the interlocks.\n"
if "R-031" not in t:
    add += "\n## R-031 — A — cards 002-004 built from beats\nCloses I27 and R-022. ch2, ch3 and ch4 had beats and no cards. All three written to the card format with props drawn from the beats and phone custody carried ch1-4.\n"
if add:
    r.write_text(t.rstrip() + "\n" + add)
    print("rulings.md: appended")

b = Path("state/burndown.json")
d = json.loads(b.read_text())
ids = {i["id"] for i in d["items"]}
for rid, title, files, closed in [
    ("I26", "Caesar kill not staged in any beat", ["cards/021.md"], "R-030"),
    ("I27", "cards 002-004 missing", ["cards/002.md", "cards/003.md", "cards/004.md"], "R-031"),
]:
    if rid in ids:
        print(f"{rid} exists")
        continue
    d["items"].append({"id": rid, "class": "I", "status": "closed",
                       "title": title, "files": files,
                       "depends_on": [], "closed_by": closed})
    print(f"{rid} added")
b.write_text(json.dumps(d, indent=2) + "\n")
