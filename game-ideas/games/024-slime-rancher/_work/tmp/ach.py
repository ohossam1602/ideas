import re, glob
base = "D:/Omar Games/games/024-slime-rancher/"
t = open(base + "_work/steam/achievements.md", encoding="utf-8").read()
t = t[t.index("ACHIEVEMENTS (57)"):]
pct = {}
for n, d, p in re.findall(r"(?m)^# (.+?)\s*\n\s*\n(.+?)\n\s*\n([0-9.]+)%", t):
    pct[n.strip().lower().replace("’", "'")] = p
g = open(glob.glob(base + "_work/pages/gameplay-tips-guides-1094*.txt")[0], encoding="utf-8").read()
g = g[g.index("## How to Unlock All Achievements"):]
task = {}
for l in g.splitlines():
    m = re.match(r"^\s*(?:- )?(.+?) – (.+?)\s*$", l)
    if m and not l.startswith("#"):
        task[m.group(1).strip().replace("’", "'")] = m.group(2).strip().replace("’", "'")
for old in ["5-Day Challenger", "5-Day Champion", "5-Day Plortmaster"]:
    task.pop(old, None)
task["Rush Challenger"] = "reach 10,000 NB in Rush mode"
task["Rush Champion"] = "reach 35,000 NB in Rush mode"
task["Rush Plortmaster"] = "reach 75,000 NB in Rush mode"
task["Burstin' at the Seams"] = "fill every slot of a fully upgraded silo with at least 50 items (BlueStacks)"
task["Well-Off Rancher"] = "earn over 25,000 newbucks"
G = {
 "Selling and money": ["Plort Peddler", "Transplorter", "Plort Authority", "Plort Powerhouse", "Plort Tycoon", "Fortunate", "Well-Off Rancher", "Upper Crust", "A Quick Newbuck"],
 "Places and story": ["Mine, All Mine", "On The Other Side", "Into the Past", "Smoke, Fire, and Mirrors", "Open Says Me", "Doors Like These", "Renewal", "The Adventure Continues!"],
 "Ranch": ["Fruit Cocktail", "Salad Bar", "Fully Loaded", "Burstin' at the Seams", "Diversification", "Six Pack", "Risky Business", "Pool Party", "Ball Pit", "Buck Buck Bagu", "Omnivorous", "Tasty!", "Mint in Box", "Hasty Exchange", "While You Were Away", "Color Me Impressed", "One Person at a Time", "You... Monster!", "Carousel"],
 "Slimes and tricks": ["Boop!", "Catch!", "Free Rangin'", "Controlling the Chaos", "That Only Works in Comic Books", "Once Bitten, Twice... Bitten", "Fireworks", "Jelly Belly Burst", "Hat Trick", "Not My Morning", "Up All Night"],
 "Science": ["Onward... to SCIENCE!", "Bea the Builder", "Never Stop Creating", "The Hunter Has Become.. The Other Thing", "Best of the Worst", "She's on Fire!", "Pro Style"],
 "Rush mode": ["Rush Challenger", "Rush Champion", "Rush Plortmaster"],
}
norm = lambda s: s.replace("…", "...").replace("’", "'")
task = {norm(k): v for k, v in task.items()}
names = [n for l in G.values() for n in l]
miss = [n for n in names if norm(n) not in task and not any(k.startswith(n) for k in task)]
extra = [k for k in task if k not in [norm(n) for n in names] and not any(k.startswith(n) for n in names)]
print("names", len(names), "miss", miss, "extra", extra)
L = ["## 13. Achievements (57)\n",
     "The game lists them in a window of its own (103-achievements-window.jpg). Tasks as told by a guide of 2017 (gameplay.tips), with the three Rush goals of today; the share of Steam players is given where the public page showed it (the first 26, 2026-12-25).\n",
     "| Group | Name | Task | Players |", "|---|---|---|---|"]
for grp, l in G.items():
    for n in l:
        k = norm(n)
        d = task.get(k)
        if d is None:
            d = task[[x for x in task if x.startswith(n)][0]]
        p = pct.get(n.lower()) or pct.get(n.lower() + "-") or pct.get(n.lower().replace("...", "…"))
        L.append("| %s | %s | %s | %s |" % (grp, n, d.rstrip("."), (p + " %") if p else ""))
left = [k for k in pct if k.rstrip("-") not in [n.lower() for n in names]]
print("pct not matched", left, "rows", len(L) - 4, "pct", sum(1 for x in L if x.endswith("% |")))
L.append("")
L.append("Read from the list: two thirds of the players never reach the Ancient Ruins (Into the Past, 35.4 %), so the fourth zone and everything after it is seen by a minority. The hardest ones ask for long grinding (100 gadgets), luck (three gold plorts from one slime) or the Rush mode.\n")
open(base + "_work/tmp/sec13.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
