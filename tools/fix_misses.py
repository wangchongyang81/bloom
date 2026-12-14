#!/usr/bin/env python3
from pathlib import Path

NEW_BIO = """172 cm. Tall and solid and broad through the back, the build of
someone who has carried everything since she was twelve and has paid
for none of it in fat. Tan to brown, sun-heavy, freckles across the
nose bridge and both shoulders and the tops of the forearms. Dark
brown hair pulled into a low knot and the knot has the tag end of
something red-brown through it. Broad square jaw, freckled lids,
green-brown eyes that come with a slow blink that is not inattention.
Chipped left incisor. Blunt rimmed nails, cut short, pencil callus on
the middle finger."""

ANCHOR_BASE = """Thick heavy breasts that sit low on the ribs and swing when she
turns. Nipples deep red-brown, crinkled, and they look sucked even
when they have not been, areolae large and rough. Slack belly with
the crease worn into it and a faint fan of stretch marks low on the
left. Pubic hair coarse and untrimmed and grown down to the thigh
crease. Outer lips heavy and closed, inner small, clit small and
hooded. Cunt wide and hot and she takes to the base and then stops,
deliberately, and holds there and the holding is the thing she does
best. Slick thick and slow and green-white and a lot of it once it
starts."""

ANCHOR_FULL = ANCHOR_BASE + """ Buttocks dimpled and broad, thighs very
thick, ankles thick, narrow feet. She stands with her feet further
apart than anyone else in the book, habit from carrying."""

NEW_OM = ("- CHENG ZHU: the disciple, and the founder of the Cheng clan. "
          "A schoolboy he abandoned in Yunnan, and the only human he ever "
          "came back to look at once.")

def replace_block(path, start, new):
    p = Path(path)
    lines = p.read_text().splitlines(keepends=True)
    i = next((k for k, l in enumerate(lines) if start(l)), None)
    if i is None:
        print(f"{path}: NOT FOUND")
        return
    j = i + 1
    while j < len(lines) and lines[j].strip() and not lines[j].startswith("- "):
        j += 1
    lines[i:j] = [new + "\n"]
    p.write_text("".join(lines))
    print(f"{path}: replaced {j - i} line(s)")

replace_block("_facts.md", lambda l: l.startswith("172 cm, tallest of the group."), NEW_BIO)
replace_block("_facts.md", lambda l: l.startswith("Thick, heavy breasts, low-set"), ANCHOR_BASE)
replace_block("cast/mo-li.md", lambda l: l.startswith("Thick heavy breasts"), ANCHOR_FULL)
replace_block("cast/om.md", lambda l: l.startswith("- CHENG ZHU:"), NEW_OM)
