import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
F=r"D:/Omar Games/games/032-kebab-chefs-restaurant-simulator/_work/reviews/raw.jsonl"
R=[json.loads(l) for l in open(F,encoding="utf-8")]
def c(pat): return [r for r in R if re.search(pat,r["text"],re.I)]
for name,pat in [("CookSim exact",r"cooking simulator"),("Overcooked",r"over ?cooked(?! food| meat| kebab)"),("PlateUp",r"plate ?up[!]?"),("Fast Food Sim",r"fast ?food sim"),("Chef Life",r"chef'?s? life"),("Supermarket",r"supermarket sim"),("House Flipper",r"house ?flipper"),("Cooking Mama",r"cooking mama")]:
    a=c(pat); print(name,len(a),[r["n"] for r in a][:60])
for r in c(r"cooking simulator"):
    m=re.search(r".{0,60}cooking simulator.{0,40}",r["text"].replace("\n"," "),re.I); print(r["n"],m.group(0) if m else "")
