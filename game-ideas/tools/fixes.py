"""fixes.py NNN [ROUND]: for the lead only. Applies the "Exact corrections" of a check report: rows  FILE | old text | new text | source.
Every old text must stand exactly once in its file; otherwise the row is left alone and named."""
import glob, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.environ.get("GMROOT", r"D:\Omar Games")
no = sys.argv[1]
rep = sys.argv[2] if len(sys.argv) > 2 else max(re.findall(r"-(\d)\.md", " ".join(glob.glob(ROOT + rf"\checks\{no}-*.md"))))
R = ROOT + rf"\checks\{no}-{rep}.md"
fd = glob.glob(ROOT + rf"\games\{no}-*")[0]
t = open(R, encoding="utf-8").read()
part = re.search(r"^## Exact corrections\s*\n(.*?)(?=^## |\Z)", t, re.M | re.S)
rows = []
for l in (part[1].splitlines() if part else []):
    c = [x.strip().replace("\\|", "|") for x in re.split(r"(?<!\\)\|", l.strip().strip("|"))]
    if len(c) >= 3 and c[0].strip("`").endswith(".md"):
        rows.append([c[0].strip("`"), c[1].strip("`"), c[2].strip("`")])
done = 0
for f, old, new in rows:
    p = os.path.join(fd, f.replace("/", os.sep))
    if not os.path.exists(p) and f == "index.md":
        p = os.path.join(fd, "images", f)
    s = open(p, encoding="utf-8").read() if os.path.exists(p) else ""
    if old and s.count(old) == 1:
        open(p + ".new", "w", encoding="utf-8", newline="\n").write(s.replace(old, new)); os.replace(p + ".new", p); done += 1
        print("done:", f, "|", old[:70], "->", new[:70])
    else:
        print(f"LEFT ALONE ({s.count(old) if old else 0} times found):", f, "|", old[:120])
print(f"{done} of {len(rows)} corrections made in {no}")
