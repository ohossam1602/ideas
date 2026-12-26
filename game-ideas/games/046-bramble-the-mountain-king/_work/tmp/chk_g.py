import json,re,sys
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
P=r"D:/Omar Games/games/046-bramble-the-mountain-king/_work/reviews/raw.jsonl"
rows=[json.loads(l) for l in open(P,encoding="utf-8")]
by={r['n']:r for r in rows if r.get('n')}
def show(ids,maxlen=600):
    for i in ids:
        r=by.get(i)
        if not r: print(i,"MISSING"); continue
        print(f"--- {i} [{r['kind']} {r['date']} h={r['hours_then']} help={r['helpful']} ref={r['refunded']} {r['language']}] "+r['text'][:maxlen].replace("\n"," "))
def find(pat,kind=None,maxn=60,w=160):
    rx=re.compile(pat,re.I)
    res=[]
    for r in rows:
        if not r.get('n'): continue
        if kind and r['kind']!=kind: continue
        m=rx.search(r['text'])
        if m:
            s=max(0,m.start()-w); res.append((r['n'],r['text'][s:m.end()+w].replace("\n"," ")))
    print("count",len(res))
    for n,t in res[:maxn]: print(n,":",t)
