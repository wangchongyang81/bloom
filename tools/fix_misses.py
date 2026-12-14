#!/usr/bin/env python3
import re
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

NEW_ANCHOR = """Thick heavy breasts that sit low on the ribs and swing when she
turns. Nipples deep red-brown, crinkled, and they look sucked even
when they have not been, areolae large and rough. Slack belly with
the crease worn into it and a faint fan of stretch marks low on the
left. Pubic hair coarse and untrimmed and grown down to the thigh
crease. Outer lips heavy and closed, inner small, clit small and
hooded. Cunt wide and hot and she takes to the base and then stops,
deliberately, and holds there and the holding is the thing she does
best. Slick thick and slow and green-white and a lot of it once it
starts. Buttocks dimpled and broad, thighs very thick, ankles thick,
narrow feet. She stands with her feet further apart than anyone else
in the book, habit from carrying."""

f = Path("_facts.md")
t = f.read_text()
for pat, new, label in [
    (r"172 cm\..*?middle finger\.", NEW_BIO, "bio"),
    (r"Thick heavy breasts.*?once it starts\.", NEW_ANCHOR, "anchor"),
]:
    t, n = re.subn(pat, lambda m, new=new: new, t, count=1, flags=re.S)
    print(f"{label}: {n}")
f.write_text(t)

o = Path("cast/om.md")
t = o.read_text()
t, n = re.subn(r"- - CHENG ZHU:.*?look at once\.",
    "- CHENG ZHU: the disciple, and the founder of the Cheng clan. A schoolboy he abandoned in Yunnan, and the only human he ever came back to look at once.",
    t, count=1, flags=re.S)
print(f"om: {n}")
o.write_text(t)
