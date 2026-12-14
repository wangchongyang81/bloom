#!/usr/bin/env python3
import sys
from paths import CARDS

def sub(name, old, new):
    p = CARDS / name
    t = p.read_text()
    if old not in t:
        sys.exit(f"MISS {name}: {old[:70]!r}")
    p.write_text(t.replace(old, new, 1))

sub("037.md", "orbs: Cheng Yu's FULL SET seen and described; Yi Ran's gone white and gold-less; STYX's single blue chest light",
    "orbs: none — both shed at Arc 24; Cheng Yu and Yi Ran carry a white chest light; STYX's single blue chest light")
sub("020.md", "   almost domestic and it is the last of that.",
    "   almost domestic and it is the last of that. Alice, from the door\n   after, says the moon is going and the city will be quiet by the\n   weekend, and nobody asks her how she knows.")
sub("016.md", "   before Cheng Yu can spot them.",
    "   before Cheng Yu can spot them. A corridor L4 comes round the rail\n   and she says \"down\" and it goes down on its knees and stays.")
sub("038.md", " 2 The scan from the ridge line and the bubble and the iridescent\n   edge and the whole village in colours.",
    " 2 The scan from the ridge line, in old snow, and the bubble and the\n   iridescent edge and the whole village in colours.")
sub("039.md", " 7 The plate and the wet scrape of it and the length of the\n   bend and into the ledge and the ledge having room under a dead\n   sky.",
    " 7 The plate and the wet scrape of it and the length of the bend\n   and snow going in the torch and into the ledge and the ledge\n   having room under a dead sky.")
sub("040.md", " 3 The youngest first and the walk of the spiral down and the\n   ship going up and away as a smudge of black on the last of the\n   light.",
    " 3 The youngest first and the walk of the spiral down through the\n   snow and the ship going up and away as a smudge of black on the\n   last of the light.")

print("applied cards")