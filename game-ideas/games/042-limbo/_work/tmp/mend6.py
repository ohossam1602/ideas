import sys
from pathlib import Path
FD = Path(r"D:\Omar Games\games\042-limbo")
L18 = ("A change of height gives variety to a one-colour world; thin lines make the player careful by themselves.",
       "A change of height gives variety to a one-colour world; against the pale sky the thin rope is the one line to aim for.")
E = {
"02-content.md": [("| 019 to 022 |", "| 019 to 022, 025 |"), ("| 024, 025 |", "| 024 |")],
"images/index.md": [L18],
"_work/keep.txt": [L18],
"01-gameplay.md": [("With a stick he can walk slowly (needed for the mosquito, chapter 26)",
                    "With a stick he can probably walk slowly (guess, no source found; a slow walk is needed for the mosquito, chapter 26)")],
"07-controls-and-interface.md": [("with a stick it can be done; how it is done with keys",
                                  "with a stick it is probably done by pushing only a little (guess); how it is done with keys")],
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
