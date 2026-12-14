#!/usr/bin/env python3
import re
from pathlib import Path

p = Path("cards/021.md")
lines = p.read_text().splitlines(keepends=True)

def end_of(n):
    i = next((k for k, l in enumerate(lines) if re.match(rf"^\s*{n}\s", l)), None)
    if i is None:
        return None
    j = i + 1
    while j < len(lines) and lines[j].strip() and not re.match(r"^(exit_hook|sex_blocks|orbs|props|beats)", lines[j]):
        j += 1
    return j

nums = [int(m.group(1)) for l in lines if (m := re.match(r"^\s*(\d+)\s", l))]
print(f"beats present: {nums}")

if 11 not in nums:
    last = max(nums)
    j = end_of(last)
    lines.insert(j, " 11 Alice's emitter at full into him and he stops moving. Alice\n"
                    "   dashes his head out with the butt of the emitter, his hands\n"
                    "   still up. Yi Ran's left nostril and out cold. The Captain\n"
                    "   logs the body as cargo.\n")
    print("beat 11 rebuilt")
elif "emitter" not in "".join(lines):
    j = end_of(11)
    lines.insert(j, "   Alice's emitter at full into him and he stops moving.\n")
    print("beat 11 clause added")
else:
    print("emitter already present")

p.write_text("".join(lines))
