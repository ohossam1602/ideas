import sys
from pathlib import Path
p = Path(r"D:\Omar Games\games\042-limbo\02-content.md")
t = p.read_text("utf-8")
old = "The egg for a run without death is not only on the Xbox 360: a player writes that it also works on iOS and PC and is needed for 111%, with no achievement (old forum post, Google Groups; weak source)."
new = "A forum player writes of this last egg too (a run without one death, needed for 111%, no achievement), but the post does not say clearly on which versions (old post, Google Groups; weak source)."
if t.count(old) != 1:
    print("NOT FOUND"); sys.exit(1)
p.write_text(t.replace(old, new), "utf-8", newline="\n")
print("written")
