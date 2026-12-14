#!/usr/bin/env python3
"""One-shot application of the mechanical rulings. Asserts every anchor."""
import re
from pathlib import Path
R = Path(__file__).resolve().parent.parent
def sub(rel, old, new, n=1):
    p = R / rel; t = p.read_text()
    assert old in t, f"MISS {rel}: {old[:70]!r}"
    p.write_text(t.replace(old, new, n))

F = "bible/_facts.md"

# R-010, R-023
sub(F, "- Waning: decays back to baseline over 3 nights.",
       "- Waning: decays back to baseline over five nights.")
sub(F, "- Campus: outer district. Nothing above 7 storeys. Open, flat, exposed.",
       "- Campus (Arcs 1-6 only): outer district. Nothing above 7 storeys. Open, flat, exposed.")

# R-009, R-010 — calendar
sub(F, "Day 1 = 10 Dec 2026. Total span 134 days.",
       "Day 1 = 10 Dec 2026. Total span 132 days.")
sub(F, """1  : 1-2
2  : 3-4
3  : 5-11
4  : 12-15
5  : 16-22
6  : 23-35
7  : 36-41     NEW MOON 39-40, the crossing""",
"""1  : 1
2  : 3
3  : 5-8
4  : 12
5  : 16
6  : 24
7  : 39        NEW MOON 39-41, the crossing""")
sub(F, """8  : 97-100    FULL MOON 97-98, the saferoom
9  : 101-106
10 : 107-112   waning decay 100-102 still in effect
11 : 113-118
12 : 119-120
13 : 121
14 : 122-123
15 : 124
16 : 125
17 : 126""",
"""8  : 97-100    FULL MOON 97-99, the saferoom
9  : 101-104   decaying
10 : 107
11 : 113-115
12 : 119-120
13 : 121
14 : 122
15 : 124
16 : 125
17 : 126""")
sub(F, """19 : 126-127   DUAL with 20
20 : 127       DUAL with 19""",
"""19 : 126       DUAL with 20
20 : 127       DUAL with 19""")
sub(F, """24 : 128-129
25 : 129
26 : 130-132
27 : 133-134""",
"""24 : 128
25 : 129
26 : 130-131
27 : 132""")
sub(F, """- 97-99 full, orgy window
- 100-102 decaying
- 103-134 waning, baseline""",
"""- 97-99 full, orgy window
- 100-104 decaying
- 105-132 waning, baseline""")

# R-012
sub(F, "Grey, blue and golden by day 124. Grey, blue, golden and white by ch32.",
       "Grey, blue and golden by day 124. Grey, blue and golden by ch32.")

# R-006
sub(F, "Third-year botany-adjacent, Ningbo.", "Third-year genetics, Ningbo.")
sub(F, "Fourth-year, logistics and supply-chain adjacent, Ningbo.",
       "Fourth-year, industrial engineering, Ningbo.")

# R-002 — §9 body and anchor
sub(F, """163 cm. Round and compact, dense through the hips and the upper arms, no
waist to speak of. Skin warm olive, glossy on the shoulders, a darker patch
at the nape from a childhood burn that never evened out. Hair black, thick,
cut blunt at the jaw and pushed behind the ears — it swings when she turns.
Face round, cheeks full, mouth small and wide-lipped with a cupid's bow,
eyes black and slightly upturned. Dimple in the right cheek only. Strong
short hands, a bitten thumbnail. Two piercings in the left earlobe, one
empty. Smiles with the whole face, a half second before it is earned.""",
"""163 cm. Round and compact, dense through the hips and the upper arms, no
waist to speak of and no wanting one. Warm olive, glossy on the shoulders
and the backs of the hands. Black hair blunt at the jaw and behind the
ears. Round face, full cheeks, small wide mouth with a cupid's bow that
makes the whole face read as amused even when it is not. Black upturned
eyes. Dimple in the RIGHT cheek only, and it only shows when she means it.
Mole under the LEFT eye, small. Wire glasses, the same middle-finger push
as Yi Ran and inherited from the same department, and she is the older and
wears them better. Knees grey to the shin. Two piercings in the left
earlobe and the third hole empty. Marks: coin-of-pale burn at the NAPE,
from a pan at eight. Bitten thumbnail on the right hand, always the same
one, and she keeps it bitten.""")

sub(F, """Heavy full breasts set wide on a broad ribcage, low, the undersides
touching the ribs when she leans. Areolae wide and dark with a rough
pebbled edge, nipples thick and blunt and quick. Soft belly with a
crease at the waist, rolls when she sits. Pubic hair black and dense
and cut down short with scissors, ragged. Outer labia full and padded,
inner lips small and hidden; slick is sparse and clear and she gets
wet late and then all at once. Clit small, buried, and she needs a
hand flattened over the whole mound to get anywhere. Buttocks heavy.
The childhood burn shows as a coin of pale shine on the right shoulder
blade.""",
"""Heavy, low, full breasts that sit on the ribs and swing late on the
turn. Areolae wide and pebbled and darker than the breast, nipples thick
and quick. Soft belly with a crease where the waist should be and it is
the part of her she handles most — a flat palm there when she is
thinking. Pubic hair black, dense, cut short and ragged with scissors.
Outer labia padded and full and the inner lips hidden inside them. Clit
small and buried and she needs a flat hand over the whole mound before
anything pointed will do. Buttocks heavy and wide and she moves from
them. Slick sparse and clear and it comes late, and then all at once and
generously, and she is the wettest of the four and the slowest to
start.""")

# R-002 — §10 body and anchor
sub(F, """172 cm. Tall and solid and broad through the back, the build of
someone who has carried everything since she was twelve and has
paid for none of it in fat. Tan to brown, sun-heavy, freckles across
the nose bridge and both shoulders and the tops of the forearms.
Dark brown hair pulled into a low knot and the knot has the tag end
of something red-brown through it. Broad square jaw, freckled lids,
green-brown eyes that come with a slow blink that is not
inattention. Chipped left incisor. Blunt rimmed nails, cut short,
pencil callus on the middle finger.""",
"""172 cm. Tall and solid and broad through the back, the build of
someone who has carried everything since she was twelve and has paid
for none of it in fat. Tan to brown, sun-heavy, freckles across the
nose bridge and both shoulders and the tops of the forearms. Dark
brown hair pulled into a low knot and the knot has the tag end of
something red-brown through it. Broad square jaw, freckled lids,
green-brown eyes that come with a slow blink that is not inattention.
Chipped left incisor. Blunt rimmed nails, cut short, pencil callus on
the middle finger.""")

sub(F, """Thick heavy breasts that sit low on the ribs and swing when she
turns. Nipples deep red-brown, crinkled, and they look sucked even
when they have not been, areolae large and rough. Slack belly with
the crease worn into it and a faint fan of stretch marks low on
the left. Pubic hair coarse and untrimmed and grown down to the
thigh crease. Outer lips heavy and closed, inner small, clit small
and hooded. Cunt wide and hot and she takes to the base and then
stops, deliberately, and holds there and the holding is the thing
she does best. Slick thick and slow and green-white and a lot of
it once it starts.""",
"""Thick heavy breasts that sit low on the ribs and swing when she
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
in the book, habit from carrying.""")

# R-002 — delete the folded patch
p = R / F; t = p.read_text()
a = t.index("## PATCH §9/§10 — BODY SWAP")
b = t.index("ch: 016")
p.write_text(t[:a] + t[b:])

# R-014, R-015
sub(F, "The current body is a corpse out of the Yellow River basin that the dyad took and has not finished.",
       "The current body is a corpse out of the Yellow River basin, five thousand years taken and not finished.")
sub(F, "6. Never speaks in the presence of M alone; it is one voice or nothing.",
       "6. Never two voices at once; the mouth and the hand are the one voice's grammar.")

# R-020, R-025
sub(F, "Alice         | 林爱丽丝 | — (host ID once, Arc 9)                   | ch8",
       "Alice         | 林爱丽丝 | — (host ID once, ch16)                    | ch16")
sub(F, "Original (as a name), Omega, SecretOrg, 依兰, 亦燃.",
       "Original (as a name), Omega, SecretOrg, 依兰, 亦燃, Ning.")

# A1, C11-C16 — first-use column
for old, new in [
 ("Xiao He       | 肖和     | —                                        | ch26",
  "Xiao He       | 肖和     | —                                        | ch30"),
 ("Xiao Yi Xing  | 肖亦星   | Xing (Yi Ran only, once, Arc 24)         | ch3 mention / ch34 on",
  "Xiao Yi Xing  | 肖亦星   | Xing (Yi Ran only, once, Arc 24)         | ch14"),
 ("Ah Feng       | 阿峰     | ge (Ah Rou only)                         | ch21",
  "Ah Feng       | 阿峰     | ge (Ah Rou only)                         | ch17"),
 ("Ah Rou        | 阿柔     | —                                        | ch21",
  "Ah Rou        | 阿柔     | —                                        | ch17"),
 ("Caesar        | 凯撒     | —                                        | ch24",
  "Caesar        | 凯撒     | —                                        | ch21"),
 ("Baelor        | 贝勒     | — (once, Arc 12)                          | ch24",
  "Baelor        | 贝勒     | — (once, ch21)                           | ch21"),
 ("STYX          | 斯堤克斯 | —                                      | ch19",
  "STYX          | 斯堤克斯 | —                                      | ch14 / ch15"),
 ("OM            | 奥姆     | the organisation (dialogue only)         | ch19 mention / ch27",
  "OM            | 奥姆     | the organisation (dialogue only)         | ch15 / ch40"),
 ("Cheng Zhu     | 程祖     | —                                        | ch30",
  "Cheng Zhu     | 程祖     | —                                        | ch38"),
 ("Cheng Han     | 程翰     | —                                        | ch30",
  "Cheng Han     | 程翰     | —                                        | ch38"),
 ("Bai He        | 白荷     | —                                        | ch15",
  "Bai He        | 白荷     | —                                        | ch24"),
 ("Lian Wu       | 莲梧     | —                                        | ch15",
  "Lian Wu       | 莲梧     | —                                        | ch24"),
]:
    sub(F, old, new)

# R-008 — add Qiu Lan
sub(F, "Lian Wu       | 莲梧     | —                                        | ch24",
       "Lian Wu       | 莲梧     | —                                        | ch24\nQiu Lan       | 邱兰     | —                                        | ch38")

# R-013, I3 — §17b
sub(F, """Su Min    | 苏敏   | third year, the Arc 1 saboteur
Wei Dong  | 魏东   | second year, Su Min's friend, Arc 2 mutineer
Du Lan    | 杜兰   | first year, keeps the water count
Kang Rui  | 康睿   | fourth year, the one who can drive
All four are named survivors of the lecture theatre. Su Min and Wei
Dong are written out at the end of Arc 2. Du Lan and Kang Rui are
written out at the end of Arc 3 when the swingers absorb the group.
No minor survives past Ch 11.""",
"""Su Min    | 苏敏   | third year, the Arc 1 saboteur
Wei Dong  | 魏东   | second year, Su Min's friend, Arc 2 mutineer
Du Lan    | 杜兰   | first year, keeps the water count
Kang Rui  | 康睿   | fourth year, the one who can drive
All eight are named survivors of the lecture theatre. Su Min is
written out at the end of Arc 2. Wei Dong, Du Lan and Kang Rui are
written out at the end of Arc 3 when the swingers absorb the group.
No minor survives past Ch 4. Beatrice and Calico are adjuncts, not
minors, and go down in ch16.""")

# I2 — §17c completion
sub(F, """Corrections to §17 first-use column, which was wrong:
STYX ch14 (as file name) / ch15 (as speaker). OM "the organisation"
ch09 / named ch40. Cerebus ch16 first, body ch20.""",
"""Corrections to §17 first-use column, which was wrong:
STYX ch14 (as file name) / ch15 (as speaker). OM "the organisation"
ch15 / named ch40. Cerebus ch16 first, body ch20. Alice ch16.
Tan Wei ch7. Xiao He ch30. Xiao Yi Xing ch14. Ah Feng and Ah Rou
ch17. Caesar and Baelor ch21. Cheng Zhu and Cheng Han ch38.
Bai He and Lian Wu ch24. Qiu Lan ch38. Big Brain ch19-22.""")

# I5 — duplicate Alice orb block
sub(F, """### ORB STATE
Grey and blue, whole book, until Arc 24 death — then blue chest
light only, no body, no orbs.

### relationship stubs""",
"""### relationship stubs""")

# I6, I7
sub(F, "- - CHENG ZHU:", "- CHENG ZHU:")

# ---- cast files ----
sub("bible/mo-li.md", "24, fourth year, industrial engineering", "22, fourth year, industrial engineering")
sub("bible/mo-li.md", "Dies in ch20.", "Dies in ch10.")
sub("bible/mo-li.md", "Says his name into Zhong Pei's face in ch20.", "Says his name into Zhong Pei's face in ch10.")
sub("bible/mo-li.md", "dies in ch20", "dies in ch10")
sub("bible/mo-li.md", "pays out in ch20", "pays out in ch10")

sub("bible/alice.md", "pathology student, 22, recruited", "pathology student, 29, recruited")

sub("bible/xiao-he.md", "54, biomedical", "59, biomedical")

sub("bible/ah-feng.md", "27. Stoic", "31. Stoic")
sub("bible/ah-feng.md", "Ten years between them", "Eleven years between them")
sub("bible/ah-feng.md", "ten years behind him", "eleven years behind him")

sub("bible/ah-rou.md", "ten years behind him, 18 by nine days", "eleven years behind him, 20 by nine days")
sub("bible/ah-rou.md", "Ten years and she is still the child", "Eleven years and she is still the child")
sub("bible/ah-rou.md", "She is 18 by nine days", "She is 20 by nine days")

sub("bible/cheng-yu.md", "174 and thin", "178 and thin")
sub("bible/cheng-yu.md", "HIS PARENTS: Cheng Han and Bai He.", "HIS PARENTS: Cheng Han and Qiu Lan.")

sub("bible/yi-ran.md", "166 cm", "168 cm")
sub("bible/yi-ran.md", "Medical, third year, top of the cohort", "Medical, second year, top of the cohort")

sub("bible/jia-bao.md", "178 cm", "175 cm")

sub("bible/om.md", "Tall, 178, and pared", "Tall, 172, and pared")
sub("bible/om.md", "alive since the Qin", "alive for five thousand years")
sub("bible/om.md", "all five fingers spread", "all four fingers spread")
sub("bible/om.md", "flat and pale as a struck flint", "flat and pale as a struck flint, faintly luminous")
sub("bible/om.md", "- CHENG ZHU: the master's pupils and a schoolboy he abandoned in Yunnan and the only human he ever came back to look at once.",
    "- CHENG ZHU: the disciple, and the founder of the Cheng clan. A schoolboy he abandoned in Yunnan, and the only human he ever came back to look at once.")

# R-021 — cast-index
sub("bible/cast-index.md", "## Zhong Pei — ch8 to ch20", "## Zhong Pei — ch8 to ch10")
sub("bible/cast-index.md", "Seduced and killed by Mo Li in ch20", "Seduced and killed by Mo Li in ch10")
sub("bible/cast-index.md", "## Guo Ting — ch8, ch9, dead off-page into ch29", "## Guo Ting — ch8, ch9, dead off-page into ch10")
sub("bible/cast-index.md", "## Beatrice — ch16, ch17", "## Beatrice — ch16")
sub("bible/cast-index.md", "## Calico — ch16, ch17", "## Calico — ch16")
sub("bible/cast-index.md", """All ten are dead by ch22. Ah Rou, Tan Wei, Kang Rui, Du Lan,
Su Min, Wei Dong and Shen Bo in the run to ch22; Zhong Pei at ch20;
Guo Ting at ch29 is the exception and is dead before the sequence
starts.""",
"""All eight are dead by ch22; Ah Rou is infected at ch22 and does not
die. Tan Wei, Kang Rui, Du Lan, Su Min, Wei Dong and Shen Bo in the
run to ch22; Zhong Pei at ch10; Guo Ting at ch9. Beatrice and Calico
are adjuncts, not minors, and go down in ch16.""")

# R-019 — nude anchor heading
for f in R.joinpath("bible").glob("*.md"):
    if f.name in ("_facts.md", "cast-index.md", "chapter-map.md", "ledger.md",
                  "names.md", "voice.md", "inventory.md", "arcs.md", "beats.md",
                  "profile-rule.md", "handoff.md"):
        continue
    t = f.read_text()
    if "### nude anchor" in t: continue
    m = re.search(r"\n\n(?=[^\n]*(?:cock|cunt|labia|breast|nipple|pubic))", t)
    if m:
        f.write_text(t[:m.start()] + "\n\n### nude anchor" + t[m.start():])

# ---- cards ----
sub("cards/037.md", "orbs: Cheng Yu's FULL SET seen and described; Yi Ran's gone white and gold-less; STYX's single blue chest light",
    "orbs: none — both shed at Arc 24; Cheng Yu and Yi Ran carry a white chest light; STYX's single blue chest light")

sub("cards/020.md", " 8 Sex that night, Yi Ran on top and slow, and the ship's roll\n   making her breath stutter and find a rhythm with it, and it is\n   almost domestic and it is the last of that.",
    " 8 Sex that night, Yi Ran on top and slow, and the ship's roll\n   making her breath stutter and find a rhythm with it, and it is\n   almost domestic and it is the last of that. Alice, from the door\n   after, says the moon is going and the city will be quiet by the\n   weekend, and nobody asks her how she knows.")

sub("cards/016.md", " 3 Alice steps out first and does not attack. Names the emitters\n   before Cheng Yu can spot them.",
    " 3 Alice steps out first and does not attack. Names the emitters\n   before Cheng Yu can spot them. A corridor L4 comes round the rail\n   and she says \"down\" and it goes down on its knees and stays.")

sub("cards/038.md", " 2 The scan from the ridge line and the bubble and the iridescent\n   edge and the whole village in colours.",
    " 2 The scan from the ridge line, in old snow, and the bubble and the\n   iridescent edge and the whole village in colours.")

sub("cards/039.md", " 7 The plate and the wet scrape of it and the length of the\n   bend and into the ledge and the ledge having room under a dead\n   sky.",
    " 7 The plate and the wet scrape of it and the length of the bend\n   and snow going in the torch and into the ledge and the ledge\n   having room under a dead sky.")

sub("cards/040.md", " 3 The youngest first and the walk of the spiral down and the\n   ship going up and away as a smudge of black on the last of the\n   light.",
    " 3 The youngest first and the walk of the spiral down through the\n   snow and the ship going up and away as a smudge of black on the\n   last of the light.")

# F1, F3, R-022 — beats ch1 and arcs hammer
sub("bible/arcs.md", "with a borrowed hammer and three blows", "with the janitor's hammer and three blows")

p = R / "bible/beats.md"; t = p.read_text()
a = t.index("## ch1 — day 1, 09:20")
b = t.index("## ch2 — day 1, 14:40")
p.write_text(t[:a] + """## ch1 — day 1, 09:20, waning — 900/1200/900

1. A lecture that does not finish. Cheng Yu's hands inside a gutted
   laptop, the AI lecture droning, 09:20. He fixes a neighbour's
   charging port with a nail file.
2. Jia Bao beside him, pricing the projector, the chairs, the
   lecturer's shoes. Told to shut up twice.
3. Phone face-up: Yi Ran at a birthday, caught mid-laugh. Jia Bao
   sees it, Cheng Yu turns it over.
4. Third row, a girl goes ahegao. Two beats of nobody reacting, then
   laughter. She mounts the boy beside her. Then he goes. Then five
   more. Then the lecturer.
5. The room filling from the front, the smell arriving, the aisles
   blocked, the door not.
6. Out by the back with Jia Bao and six others. Door shut on it.

""" + t[b:])

print("applied")