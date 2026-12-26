import json, glob, sys
app = sys.argv[1]
d = r"D:/Omar Games/games/006-gas-station-simulator/_work/pages"
for f in glob.glob(d + "/*appdetails-appids-" + app + "-*.txt"):
    t = open(f, encoding="utf-8").read()
    j = json.loads(t[t.find("{"):t.rfind("}") + 1])
    print("\n".join(s["path_full"] for s in j[app]["data"].get("screenshots", [])))
