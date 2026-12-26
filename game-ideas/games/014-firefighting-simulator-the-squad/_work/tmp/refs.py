import glob, os, re
B = "D:/Omar Games/games/014-firefighting-simulator-the-squad/"
have = {os.path.basename(p) for p in glob.glob(B + "images/*.jpg")}
used = {}
for f in glob.glob(B + "*.md"):
    s = open(f, encoding="utf-8").read()
    for m in re.finditer(r"\b(\d{3}-[a-z0-9-]*(?:\.\.\.|…)?[a-z0-9-]*\.jpg)", s):
        used.setdefault(m.group(1), set()).add(os.path.basename(f))
    for m in re.finditer(r"`(\d{3}-(?:\.\.\.|…))`", s):
        print("SHORT", os.path.basename(f), m.group(1))
missing = sorted(u for u in used if u not in have)
print("cited", len(used), "missing", missing)
print("never cited", len(have - set(used)), sorted(have - set(used))[:40])
