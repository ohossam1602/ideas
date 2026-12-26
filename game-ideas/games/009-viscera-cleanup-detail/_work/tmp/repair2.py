import sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path("D:/Omar Games")
M = "games/009-viscera-cleanup-detail/"
E = {}   # file -> list of (line prefix or None, old, new)
def e(f, old, new, row=None): E.setdefault(f, []).append((row, old, new))

e(M+"09-what-players-disliked.md",
  "5. **After 70 to 100 hours:** everything is done and there is little reason to clean the same place again (P198, P457).",
  "5. **After 70 to 100 hours (P198, P457):** everything is done, and there is little reason to clean the same place again (P198).")

ix = M+"images/index.md"
e(ix, "The monster is only an exhibit, never an enemy:", "This creature is only an exhibit:", row="| 036-")
e(ix, "orange gloves and boots", "yellow gloves and boots", row="| 018-")
e(ix, "stand near each other at the starting place;", "stand near each other;", row="| 032-")
e(ix, "stands before a creature frozen in ice.", "stands before the creature behind blue-lit glass that 036 shows, so probably Cryogenesis (guess).", row="| 101-")
e(ix, "score and target side by side tell at a glance how one stands.", "the running clock against the par time tells at a glance how one stands, with the live score between them.", row="| 101-")

c = M+"07-controls-and-interface.md"
e(c, "| Number keys, wheel | hands, mop, sniffer (3), pocket computer (5) | reviews do not agree on every number |",
     "| Number keys, wheel | pick a tool: mop (1), hands (2), sniffer (3), pocket computer (5) | 1 and 2 from the slot numbers of the pad file and the guide's names (below), 3 also P496, 5 from the patch notes (v0.60) |")
e(c, "| X | pocket computer (tool slot 5) |", "| X | tool slot 5, the pocket computer (patch notes, v0.60); the file also binds it to \"Use\" |")
e(c, "| Direction pad up, down, right, left | mop, hands, sniffer, broom |",
     "| Direction pad up, down, right | mop, hands, sniffer (tool slots 1, 2, 3; the names are the guide's) |\n| Direction pad left | tool slot 4: the broom in the guide's level, not confirmed for the main game |")
e(c, "the score so far in red", "the live score in red")

e(M+"04-art-and-look.md", "- Dark levels sell well as pictures and badly as workplaces: see 09, point 12.",
     "- Dark levels look good in pictures (my judgement) and are bad workplaces: see 09, point 12.")

s = M+"10-similar-games.md"
e(s, "review shares are for English reviews;", "review shares are for English reviews, except where a cell says all reviews;")
e(s, "84% of 1,372 |", "84% of 1,372 (all reviews) |", row="| Serial Cleaner |")
e(s, "82% of 1,711 |", "82% of 1,711 (all reviews) |", row="| Moving Out |")
e(s, "In December 2025 one level (a mine on a desert planet) was nearly finished and the office was being furnished; the save system, the story and the network play were still to be built in, and the last of these \"has fallen behind a bit\".",
     "In December 2025 the plan for 2026 was to finish the last bits of the first large level (a mine on a desert planet) and to flesh out the office; after that come the save system, more story, sound and then network play, which \"has fallen behind a bit\".")

r = "checks/009-1.md"
e(r, "3 to 5 wipes and 70 to 100 h (00; 09 cites P457 too);", "3 to 5 wipes and 70 to 100 h (00; 09 cites P457 for the hours, P198 for the low replay value);")
e(r, "Pictures of the six levels and main menu: nothing to do.",
     "Pictures of the six levels and main menu: nothing to do.\n\n"
     "From the two tables of the check: \"sell well as pictures\" marked as my judgement (04); the successor's office and level are plans for 2026 (10); gloves and boots yellow (index, 018); \"at the starting place\" taken out (index, 032).\n\n"
     "Also: 10 labels the three shares that count all reviews (Goblin Cleanup, Serial Cleaner, Moving Out). Prices in 03, 09, 10, 11 and their comparisons were checked against the saved US price data: nothing to change. The pad table and the number keys say which names come from the guide only.")

bad = 0
for name, lst in E.items():
    p = ROOT / name
    text = p.read_bytes().decode("utf-8")
    nl = "\r\n" if "\r\n" in text else "\n"
    done = 0
    for row, old, new in lst:
        new = new.replace("\n", nl)
        if row is None:
            n = text.count(old)
            if n != 1:
                print("FAIL", name, n, old[:80]); bad += 1; continue
            text = text.replace(old, new)
        else:
            rows = text.split(nl)
            hit = [i for i, x in enumerate(rows) if x.startswith(row)]
            if len(hit) != 1 or rows[hit[0]].count(old) != 1:
                print("FAIL row", name, row, len(hit), old[:80]); bad += 1; continue
            rows[hit[0]] = rows[hit[0]].replace(old, new)
            text = nl.join(rows)
        done += 1
    p.write_bytes(text.encode("utf-8"))
    print(name, done, "changes")
print("failures:", bad)
