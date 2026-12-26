# -*- coding: utf-8 -*-
"""The two screen signs as really seen; the struggle note agrees with 01."""
import sys, pathlib

sys.stdout.reconfigure(encoding="utf-8")
p = pathlib.Path(r"D:\Omar Games\games\035-outlast\07-controls-and-interface.md")
t = p.read_text("utf-8").replace("\r\n", "\n")
pairs = [
    ("| under it | eye and lamp sign | night vision is on (`050-walrider-outline-night-vision.jpg`) |",
     "| under it | eye sign and speaker sign | shown with night vision in the pictures (`050-walrider-outline-night-vision.jpg`, `087-dlc-love-makes-a-house-a-home.jpg`); their meaning is not named in the sources read |"),
    ("the shaking of the mouse was taken out on 24 Sep 2013 (Steam news) |",
     "the shaking of the mouse was taken out on 24 Sep 2013 (Steam news), though guide pages of May 2014 still say to move the mouse (gamepressure) |"),
]
for old, new in pairs:
    if t.count(old) != 1:
        sys.exit(f"{t.count(old)}x {old[:80]!r}")
    t = t.replace(old, new)
p.write_text(t, "utf-8", newline="")
print("07 mended", len(pairs))
