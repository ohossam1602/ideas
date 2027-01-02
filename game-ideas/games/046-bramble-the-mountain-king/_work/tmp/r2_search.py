import sys,re,json,glob
sys.stdout.reconfigure(encoding="utf-8")
D="/home/user/gmwork/games/046-bramble-the-mountain-king/_work/reviews/"
rows=[json.loads(l) for l in open(D+"raw.jsonl",encoding="utf-8")]
print(len(rows), list(rows[0].keys()))
