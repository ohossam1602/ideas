import json, collections, sys
sys.stdout.reconfigure(encoding="utf-8")
d = json.load(open(r"D:/Omar Games/games/036-amnesia-the-dark-descent/_work/cand.json", encoding="utf-8"))
c = collections.Counter(x["page"].split("/")[2] for x in d)
print(c)
for x in d:
    if "frictional" in x["page"]:
        print(x["id"], x["w"], x["h"], x["page"], x["url"][-60:])
