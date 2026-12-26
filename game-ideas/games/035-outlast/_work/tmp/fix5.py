# -*- coding: utf-8 -*-
"""A short table of player tricks in 02, each with its source."""
import sys, pathlib

sys.stdout.reconfigure(encoding="utf-8")
p = pathlib.Path(r"D:\Omar Games\games\035-outlast\02-content.md")
t = p.read_text("utf-8").replace("\r\n", "\n")
anchor = "## Enemies and other people\n"
if t.count(anchor) != 1 or "## Tricks players use" in t:
    sys.exit("anchor problem")
block = """## Tricks players use

| Trick | What it does | Source |
|---|---|---|
| Wait in a black corner with night vision ready | hunters cannot see in the dark and often pass | gamepressure, survival guide |
| Shut the door behind you, push a cabinet before it | buys seconds: a shut door takes about three blows | N119; P453 |
| Slip into a gap or a narrow crack | the giant cannot follow | gamepressure |
| Reload only when the battery is really empty | a reload throws the rest away | Steam reviews |
| Let yourself be caught with an empty camera (hard levels) | the checkpoint gives battery charge back | P237 |
| Sew yourself in: hide under a sewing table and let Gluskin pass | add-on, Vocational Block | gamepressure |
| Switch off the middle dot and the prompts once the moves are known | the screen stays empty | P28 (274 helpful votes) |

"""
t = t.replace(anchor, block + anchor)
t = t.replace("| Sew yourself in: hide under a sewing table and let Gluskin pass |", "| Hide under a sewing table and let Gluskin walk past |")
p.write_text(t, "utf-8", newline="")
print("02: tricks table added")
