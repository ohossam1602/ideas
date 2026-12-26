# -*- coding: utf-8 -*-
"""Field-of-view numbers, store features, VR and fan translations; one faithful wording from Engadget."""
import sys, pathlib

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(r"D:\Omar Games\games\035-outlast")

def mend(name, pairs):
    p = ROOT / name
    t = p.read_text("utf-8").replace("\r\n", "\n")
    for old, new in pairs:
        if t.count(old) != 1:
            sys.exit(f"{name}: found {t.count(old)}x: {old[:90]!r}")
        t = t.replace(old, new)
    p.write_text(t, "utf-8", newline="")
    print(name, "mended", len(pairs))

mend("04-art-and-look.md", [(
    "wide view that opens further while running (PCGamingWiki names separate values for running, camcorder and zoom), strong sway.",
    "wide view that opens further while running (game values in the config file: 100 walking, 120 running, camcorder 90 down to 15 at full zoom; PCGamingWiki), strong sway.")])

mend("07-controls-and-interface.md", [(
    "| Sway, blur, grain |",
    "| Listed on Steam | full controller support, captions, Steam Cloud, Remote Play on TV, Family Sharing (store page, 2026-12-25) |\n| VR | none from the studio; only through third-party tools such as vorpX (PCGamingWiki) |\n| Missing languages | fan translations for Turkish and Ukrainian can be downloaded (PCGamingWiki) |\n| Sway, blur, grain |")])

mend("05-story-and-characters.md", [(
    "who made money by bringing us here?", "who made money getting us here?")])
