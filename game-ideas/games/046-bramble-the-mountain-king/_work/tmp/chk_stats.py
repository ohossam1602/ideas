import json,sys,collections,re
P=r"D:/Omar Games/games/046-bramble-the-mountain-king/_work/reviews/raw.jsonl"
rows=[json.loads(l) for l in open(P,encoding="utf-8")]
print(len(rows), rows[0].keys())
neg=[r for r in rows if str(r.get('n','')).startswith('N')]
pos=[r for r in rows if str(r.get('n','')).startswith('P')]
print("neg",len(neg),"pos",len(pos))
other=[r for r in rows if not str(r.get('n','')).startswith(('N','P'))]
print("other",len(other), [ (r.get('kind'),r.get('n'),r.get('hours_then'),r.get('refunded')) for r in other][:5])
def stats(sel,name):
    h=[r['hours_then'] for r in sel if r.get('hours_then') is not None]
    h.sort()
    print(name,"n",len(sel),"under1",sum(1 for x in h if x<1),"under2",sum(1 for x in h if x<2),"refunded",sum(1 for r in sel if r.get('refunded')),"median",h[len(h)//2], "4-7h", sum(1 for x in h if 4<=x<7), "under4.5", sum(1 for x in h if x<4.5))
allneg=[r for r in rows if r.get('kind')=='negative']
allpos=[r for r in rows if r.get('kind')=='positive']
stats(allneg,"allneg(450?)"); stats(neg,"neg usable"); stats(allpos,"allpos"); stats(pos,"pos usable")
print("dates", min(r['date'] for r in rows), max(r['date'] for r in rows))
for key in ['hours_then','hours_total']:
    for name,sel in [('allneg',allneg),('neg',neg)]:
        h=[r[key] for r in sel if r.get(key) is not None]
        print(key,name,len(h),"<1",sum(1 for x in h if x<1),"<=1",sum(1 for x in h if x<=1),"<2",sum(1 for x in h if x<2),"<=2",sum(1 for x in h if x<=2),"4..7",sum(1 for x in h if 4<=x<=7),"4..<7",sum(1 for x in h if 4<=x<7),"<4.5",sum(1 for x in h if x<4.5))
nonref=[r for r in allneg if not r.get('refunded')]
print("nonrefunded under2", sum(1 for r in nonref if (r.get('hours_then') or 99)<2), "under1", sum(1 for r in nonref if (r.get('hours_then') or 99)<1))
