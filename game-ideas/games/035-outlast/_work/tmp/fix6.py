# -*- coding: utf-8 -*-
"""Switch buttons from a review found in a last search."""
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

mend("07-controls-and-interface.md", [(
    "- **Xbox One and Switch:** button lists not found (PCGamingWiki, ludo.guide, gamepressure, Metacritic and press looked at; StrategyWiki refuses programs).",
    "- **Switch:** R raises the camcorder, a press on the right stick switches night vision (NintendoWorldReport review). The other Switch buttons and the Xbox One layout: not found (PCGamingWiki, ludo.guide, gamepressure, Metacritic and press looked at; StrategyWiki and gamechronicles refuse programs).")])

mend("12-sources.md", [
 ("| StopGame, add-on (14 May 2014, Russian) | https://stopgame.ru/show/53087/outlast_whistleblower_review |",
  "| StopGame, add-on (14 May 2014, Russian) | https://stopgame.ru/show/53087/outlast_whistleblower_review |\n| NintendoWorldReport (Switch) | https://nintendoworldreport.com/review/46608/outlast-bundle-of-terror-switch-review |"),
 ("| https://games.gg/outlast/ | general description without new facts |",
  "| https://games.gg/outlast/ | general description without new facts |\n| https://www.thexboxhub.com/outlast-review/ | looked at for the Xbox One buttons; none named |"),
 ("| Buttons on Xbox One and Switch | PCGamingWiki, ludo.guide, gamepressure, press |",
  "| Buttons on Xbox One; Switch buttons other than camcorder and night vision | PCGamingWiki, ludo.guide, gamepressure, press (gamechronicles refuses programs) |"),
])
