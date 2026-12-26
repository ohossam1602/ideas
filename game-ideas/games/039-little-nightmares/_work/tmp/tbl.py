import os, re, glob, json, sys
sys.stdout.reconfigure(encoding="utf-8")
P = r"D:\Omar Games\games\039-little-nightmares\_work\pages"
for f in sorted(glob.glob(os.path.join(P, "store-steampowered-com-app-*.txt"))):
    n = os.path.basename(f)
    if re.search(r"app-5840|app-601710|app-640920", n):
        continue
    t = open(f, encoding="utf-8", errors="replace").read()
    title = next((l for l in t.splitlines() if l.startswith("# ")), "")
    rev = re.findall(r"(\d+)% of the ([\d,]+) user reviews", t)[:2]
    prices = re.findall(r"-\d+%\s*\$[\d.]+\s*\$[\d.]+|\$\d+\.\d\d(?:\s*USD)?", t)[:4]
    print(n[len("store-steampowered-com-"):-len(".txt")][:42], "|", title[:60], "|", rev, "|", prices)
for f in sorted(glob.glob(os.path.join(P, "store-steampowered-com-api-appdetails-*.txt"))):
    t = open(f, encoding="utf-8", errors="replace").read()
    name = re.search(r'"name":\s*"([^"]+)"', t)
    cur = re.search(r'"currency":\s*"(\w+)"', t)
    ini = re.search(r'"initial_formatted":\s*"([^"]*)"', t)
    fin = re.search(r'"final_formatted":\s*"([^"]*)"', t)
    rec = re.search(r'"recommendations":\s*\{\s*"total":\s*(\d+)', t)
    ap = re.search(r"appids-(\d+)", f).group(1)
    print("API", ap, name.group(1)[:50] if name else None, "|", cur.group(1) if cur else None, ini.group(1) if ini else None, fin.group(1) if fin else None, "| rec", rec.group(1) if rec else None)
