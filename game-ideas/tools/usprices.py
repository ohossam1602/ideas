"""usprices.py: US prices for every Steam page that teammates read without the US setting (such pages show this region's prices, also in dollars).
For the lead only. Writes state/us-prices.json; `gm check NNN` then names every line in which a regional price stands as the US price. Run it again when new games were read."""
import glob, importlib.util, json, os, re, sys, time
sys.stdout.reconfigure(encoding="utf-8")
sp = importlib.util.spec_from_file_location("gm", r"D:\Omar Games\tools\gm.py"); g = importlib.util.module_from_spec(sp); sp.loader.exec_module(g)
OUT = g.STATE / "us-prices.json"
P = g.load(OUT, {}) or {}
money = lambda s: f"{float(s.replace(',', '')):.2f}"
seen = 0
for log in glob.glob(str(g.GAMES / "*" / "_work" / "requests.tsv")):
    fd = os.path.dirname(log)
    for l in open(log, encoding="utf-8", errors="replace"):
        c = l.rstrip("\n").split("\t")
        m = re.search(r"store\.steampowered\.com/app/(\d+)", c[2]) if len(c) > 3 and c[1] == "OK" else None
        if not m or "cc=us" in c[2].lower() or not c[3]:
            continue
        try:
            t = open(os.path.join(fd, "pages", c[3]), encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        seen += 1
        x = P.setdefault(m[1], {"name": "", "regional": []})
        h = re.search(r"^# (?:Save \d+% on )?(.+?) on Steam", t, re.M)
        x["name"] = x["name"] or (h[1].replace("\u2122", "").replace("\u00ae", "").strip() if h else "")
        q = re.search(r"\$([\d.,]+)(?: USD)? normally, discounted to \$([\d.,]+)", t)
        got = [money(q[1]), money(q[2])] if q else []
        shop = re.split(r"^#* ?(?:Features|About This Game|Content For This Game|What Curators Say|Languages)\b", t, maxsplit=1, flags=re.M)[0]
        got += [money(v) for v in re.findall(r"^\$([\d.,]*\d)(?: USD)?\s*$", shop, re.M)[:4]]          # the page's first offer can be a bundle, so not only the first figure
        x["regional"] = sorted(set(x["regional"]) | set(got))
need = [a for a, x in P.items() if x["regional"] and "full" not in x]
print(f"{seen} pages read with regional prices, {len(P)} different games; {len(need)} US prices to fetch")
for i in range(0, len(need), 40):
    d = g.get_json(f"{g.STORE}api/appdetails?appids={','.join(need[i:i + 40])}&cc=us&filters=price_overview", 120)
    for a, r in (d or {}).items():
        o = (r.get("data") or {}).get("price_overview") if r.get("success") and isinstance(r.get("data"), dict) else None
        P[a]["date"] = time.strftime("%Y-%m-%d")
        if o and o.get("currency") == "USD":
            P[a]["full"], P[a]["now"] = f'{o["initial"] / 100:.2f}', f'{o["final"] / 100:.2f}'
g.save(OUT, P)
ok = [x for x in P.values() if x.get("full")]
diff = [x for x in ok if x["full"] not in x["regional"]]
print(f"US price known for {len(ok)}; the regional price differs for {len(diff)}, for example:", "; ".join(f'{x["name"]}: US {x["full"]}, here {"/".join(x["regional"])}' for x in diff[:5]))
