import json,re,sys,collections
sys.stdout.reconfigure(encoding="utf-8")
rows=[json.loads(l) for l in open("D:/Omar Games/games/039-little-nightmares/_work/reviews/raw.jsonl",encoding="utf-8")]
en=[r for r in rows if r["language"]=="english"]
pos=[r for r in en if r["n"].startswith("P")]; neg=[r for r in en if r["n"].startswith("N")]
src=open("D:/Omar Games/games/039-little-nightmares/_work/tmp/cnt.py",encoding="utf-8").read()
P=eval("{"+src.split("P={",1)[1].split("\n}",1)[0]+"\n}")
def word(t,m):
    a=m.start(); b=m.end()
    while a>0 and t[a-1].isalpha(): a-=1
    while b<len(t) and t[b].isalpha(): b+=1
    return t[a:b].lower()
for k in sys.argv[1:]:
    p=P[k]
    for nm,S in (("pos",pos),("neg",neg)):
        hits=[r for r in S if re.search(p,r["text"],re.I)]
        c=collections.Counter()
        for r in hits:
            for w in {word(r["text"],m) for m in re.finditer(p,r["text"],re.I)}: c[w]+=1
        print(k,nm,"reviews",len(hits),"of",len(S),"= %.1f%%"%(100*len(hits)/len(S)),"| words:",", ".join(f"{w} {n}" for w,n in c.most_common(14)))
