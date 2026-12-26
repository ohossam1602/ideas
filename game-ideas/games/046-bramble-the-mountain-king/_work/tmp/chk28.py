import sys,re,glob; sys.path.insert(0,r"D:/Omar Games/games/046-bramble-the-mountain-king/_work/tmp")
from chk_g import *
print("== fear/silence in P327 P726")
for k in ["P327","P726"]:
    t=by[k]["text"].replace("\n"," ")
    for m in re.finditer(r"scar|frighten|fear|creep|silen|peur|effray|terrif|angoiss",t,re.I): print(k, len(t), "…"+t[max(0,m.start()-90):m.end()+90]+"…")
print("== times in P386 P630 P1029")
for k in ["P386","P630","P1029"]:
    t=by[k]["text"].replace("\n"," ")
    print(k,len(t),"| time words:",[m.group(0) for m in re.finditer(r"\d+\s*(min|hour|h\b|минут|час)|half an hour|first hour|полчаса",t,re.I)])
print("== quit / resume / chapter save reports")
find(r"(quit|exit|close|leave|closing|restart).{0,80}(chapter|checkpoint|save)|(chapter|checkpoint|save).{0,80}(quit|exit|closing|close the game)|チャプター.{0,60}(保存|再開)|章节.{0,30}(存档|保存|开头)",None,maxn=14,w=110)
print("== violin ending")
for f in glob.glob(r"D:/Omar Games/games/046-bramble-the-mountain-king/_work/pages/*.txt")+[r"D:/Omar Games/games/046-bramble-the-mountain-king/_work/steam/news.md"]:
    for l in open(f,encoding="utf-8",errors="replace"):
        for m in re.finditer(r"[^.]{0,200}(violin|fiddle|n[aä]cken)[^.]{0,200}",l,re.I):
            s=m.group(0)
            if re.search(r"(walk|went|wade|return|drown|threw|jump|fled|left|wander).{0,50}(water|lake|pond|river|himself|woods|forest)",s,re.I): print("["+f.split("\\")[-1][:40]+"]",s.strip()[:300])
for r in rows:
    if r.get("n") and re.search(r"n[aä]cken|violin",r["text"],re.I) and re.search(r"(walk|went|drown).{0,40}(water|lake|pond|river|himself)",r["text"],re.I): print(r["n"],r["text"][:200])
