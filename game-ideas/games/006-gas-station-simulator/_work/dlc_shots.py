import json, glob, re, os
d = r"D:/Omar Games/games/006-gas-station-simulator/_work/pages"
for f in sorted(glob.glob(d + "/*appdetails*.txt")):
    t = open(f, encoding="utf-8").read()
    i = t.find("{")
    try:
        j = json.loads(t[i:t.rfind("}") + 1])
    except Exception as e:
        print("cannot parse", os.path.basename(f), e); continue
    for k, v in j.items():
        if not v.get("success"):
            print(k, "no data"); continue
        x = v["data"]
        print("==", k, x["name"], "| release", x.get("release_date"), "| shots", len(x.get("screenshots", [])), "| movies", len(x.get("movies", [])))
        for s in x.get("screenshots", []):
            print("  ", s["id"], s["path_full"])
