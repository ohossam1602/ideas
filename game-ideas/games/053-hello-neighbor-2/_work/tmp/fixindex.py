import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
p = Path(r"D:\Omar Games\games\053-hello-neighbor-2\images\index.md")
t = p.read_text("utf-8")
rows = sorted([l for l in t.splitlines() if re.match(r"\| \d{3}-", l)], key=lambda l: int(l[2:5]))
def sub(num, old, new):
    global rows
    n = 0
    for i, r in enumerate(rows):
        if r.startswith(f"| {num}-"):
            if old not in r: print("NOT FOUND", num, old); return
            rows[i] = r.replace(old, new); n += 1
    print(num, n)
#sub("044", 'a street sign points to the "SUMEUM"', 'a large wooden board at the foot of the hill says "SUMEUM"')
#sub("044", 'The scrambled street sign can still be read at a glance.', 'The scrambled board can still be read at a glance.')
head = ("# Pictures\n\nFor study only: never use these in a game, a shop page or anything public.\n\n"
        "Numbers that are missing (006, 028, 055, 059, 062, 069, 077, 089, 097, 098, 099) were dropped for better pictures.\n\n"
        "| File | Kind | What it shows | What an artist or designer can learn | Source |\n|---|---|---|---|---|\n")
tail = ("\n\nKinds of pictures searched for but not found on open pages (2026-12-25): the options screens, the open bag, a sure picture of each nightmare, "
        "planks nailed up by the player in the forest (only joke pictures), and the finale with bear traps. "
        "Pictures drawn over with red marks by guide writers, players' joke pictures, pictures with fan-made changes (snow, free camera, several players) and pictures of the first game were left out.\n")
p.write_text(head + "\n".join(rows) + tail, "utf-8")
print(len(rows), "rows")
