import sys
from pathlib import Path
FD = Path(r"D:\Omar Games\games\042-limbo")
E = {
"04-art-and-look.md": [
 ("None at all, not even in the menus. The engine could show only shades of grey (Wikipedia). Colour shows only in the friend and achievement pop-ups of the console versions;",
  "None at all in the game, not even in the menus. The engine could show only shades of grey (Wikipedia). The only colour comes from outside the game, in the friend and achievement pop-ups of the console versions;"),
 ("Hands lift to a thing before he touches it (`011-pushing-cart-to-tower.jpg`).",
  "His arms go out to a thing as he comes near it (Game Developer 2010; the grip is in `011-pushing-cart-to-tower.jpg`)."),
],
"07-controls-and-interface.md": [
 ("the hands reach out by themselves (`011-pushing-cart-to-tower.jpg`)",
  "his arms go out by themselves near such a thing (Game Developer 2010; the grip is in `011-pushing-cart-to-tower.jpg`)"),
],
}
bad, out = [], {}
for n, pairs in E.items():
    p = FD / n
    t = p.read_text("utf-8")
    for old, new in pairs:
        if t.count(old) != 1:
            bad.append(f"{n}: {t.count(old)}x {old[:70]}")
        else:
            t = t.replace(old, new)
    out[p] = t
if bad:
    print("NOTHING WRITTEN", *bad, sep="\n"); sys.exit(1)
for p, t in out.items():
    p.write_text(t, "utf-8", newline="\n")
print("written", len(out))
