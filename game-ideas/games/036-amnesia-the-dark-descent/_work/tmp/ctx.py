# usage: ctx.py WIDTH  "pagepattern::regex" ["pagepattern::regex" ...]   prints places in saved pages
import sys, re, pathlib
base = pathlib.Path(r"D:/Omar Games/games/036-amnesia-the-dark-descent/_work")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
w = int(sys.argv[1])
for q in sys.argv[2:]:
    pat, rx = q.split("::", 1)
    mx = 6
    m = re.match(r"^(\d+)#(.*)$", rx)
    if m:
        mx, rx = int(m.group(1)), m.group(2)
    n = 0
    print(f"=== {pat} :: {rx}")
    files = [p for d in ("pages", "steam") for p in sorted((base / d).glob("*")) if re.search(pat, p.name)]
    for p in files:
        t = re.sub(r"\s+", " ", p.read_text("utf-8", "replace"))
        last = -10**9
        for h in re.finditer(rx, t, re.I):
            if h.start() - last < w:
                continue
            last = h.start()
            print(f"[{p.name[:46]}] ..{t[max(0, h.start()-w):h.end()+w]}..")
            n += 1
            if n >= mx:
                break
        if n >= mx:
            break
    if n == 0:
        print("   NOTHING in", len(files), "files")
