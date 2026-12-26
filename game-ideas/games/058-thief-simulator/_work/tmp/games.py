import json, sys, re
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
rows = [json.loads(l) for l in open(r"D:\Omar Games\games\058-thief-simulator\_work\reviews\raw.jsonl", encoding="utf-8")]
names = {
 "TS2": r"thief sim(ulator)? ?2|part 2|the sequel|2代|вторая часть|TS ?2",
 "AmericanTheft": r"american theft",
 "Hitman": r"hitman|杀手",
 "Payday": r"pay ?day",
 "Goose": r"goose",
 "HouseFlipper": r"house flipper|房产达人",
 "HelloNeighbor": r"hello neighbo",
 "Monaco": r"\bmonaco\b",
 "Swindle": r"swindle",
 "ThiefClassic": r"\bthief (the dark|gold|2 |II\b|4|series|games)|dark project|thief 4|metal age",
 "Skyrim": r"skyrim|上古卷轴|скайрим|obliv",
 "GTA": r"\bgta\b|grand theft",
 "Dishonored": r"dishonored",
 "CrimeScene": r"crime scene",
 "BarnFinders": r"barn finders",
 "Contraband": r"contraband",
 "REPO": r"\br\.?e\.?p\.?o\b",
}
for k, p in names.items():
    rx = re.compile(p, re.I)
    m = [r for r in rows if rx.search(r["text"])]
    neg = sum(r["n"].startswith("N") for r in m)
    print("==", k, len(m), "neg", neg)
    lim = 8 if k in ("TS2","Hitman","Payday","ThiefClassic","HouseFlipper","HelloNeighbor") else 4
    for r in sorted(m, key=lambda r: -(r.get("helpful") or 0))[:lim]:
        if r.get("language") not in ("english",):
            continue
        t = " ".join(r["text"].split()); i = rx.search(t)
        s = max(0, i.start() - 80)
        print(" ", r["n"], r.get("helpful"), "|", t[s:s+200])
