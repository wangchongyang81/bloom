#!/usr/bin/env python3
import json, re
from pathlib import Path

def drop(path, old):
    p = Path(path); t = p.read_text()
    if old not in t:
        print(f"{path}: drop MISS"); return
    p.write_text(t.replace(old, "", 1)); print(f"{path}: dropped")

def set_exit(path, new):
    p = Path(path); lines = p.read_text().splitlines(keepends=True)
    i = next((k for k, l in enumerate(lines) if l.startswith("exit_hook:")), None)
    if i is None:
        raise SystemExit(f"MISS {path}: no exit_hook")
    j = i + 1
    while j < len(lines) and lines[j].strip() and not re.match(r"^(sex_blocks|orbs|props|beats)", lines[j]):
        j += 1
    lines[i:j] = [new + "\n"]
    p.write_text("".join(lines)); print(f"{path}: exit_hook set")

# 021 dedupe + trim
drop("cards/021.md", " Alice's emitter up into Caesar's abdomen at full and he goes down on his knees.")
set_exit("cards/021.md", "exit_hook: Ah Rou's hands still in the rack, and the first interlock\ngoing over under them.")
p = Path("cards/021.md"); t = p.read_text()
t = re.sub(r"^sex_blocks:\n(?: .*\n)+", """sex_blocks:
 1 Ah Rou taking the initiative under it and being bad at it, and
   good at it inside ninety seconds, and talking all the way
   through in broken technical fragments.
 2 Cheng Yu's leak through the open fly, the stain on the inner
   thigh of his trousers, and her thumb in it and her laugh.
 3 Jia Bao and Lian Hua on the crate, her knees hooked, him got at
   by two hosts and her hand flat on his sternum holding him down.
 4 Lian Hua's coin out mid-act for no reason and dropped.
 5 The four of them cresting in a stagger and the fight going on
   behind it and Alice calling positions through her teeth.
""", t, flags=re.M)
p.write_text(t); print("021: sex_blocks trimmed to 5")

# 002-004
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
print("002-004 written")

r = Path("state/rulings.md"); t = r.read_text(); add = ""
if "R-030" not in t:
    add += "\n## R-030 — A — Caesar kill staged in ch21\nCloses I26. Beats 10-11 stage the release, the emitter at full and the head dashed with the butt; the exit hook moves to Ah Rou at the interlocks.\n"
if "R-031" not in t:
    add += "\n## R-031 — A — cards 002-004 built from beats\nCloses I27 and R-022. All three written to card format with props from the beats and phone custody carried ch1-4.\n"
if add:
    r.write_text(t.rstrip() + "\n" + add); print("rulings appended")

b = Path("state/burndown.json"); d = json.loads(b.read_text()); ids = {i["id"] for i in d["items"]}
for rid, title, files, closed in [
    ("I26", "Caesar kill not staged", ["cards/021.md"], "R-030"),
    ("I27", "cards 002-004 missing", ["cards/002.md", "cards/003.md", "cards/004.md"], "R-031"),
]:
    if rid in ids: print(f"{rid} exists"); continue
    d["items"].append({"id": rid, "class": "I", "status": "closed", "title": title,
                       "files": files, "depends_on": [], "closed_by": closed})
    print(f"{rid} added")
b.write_text(json.dumps(d, indent=2) + "\n")
