import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if r.get('n')]
rx=re.compile(sys.argv[1],re.I|re.S); side=sys.argv[2] if len(sys.argv)>2 else 'NP'; w=int(sys.argv[3]) if len(sys.argv)>3 else 60
mx=int(sys.argv[4]) if len(sys.argv)>4 else 2
c=0
for r in rows:
    if r['n'][0] not in side: continue
    t=re.sub(r'\s+',' ',r['text']); ms=list(rx.finditer(t))
    if not ms: continue
    c+=1; out=[];last=-1
    for m in ms:
        if m.start()<last: continue
        a=max(0,m.start()-w); b=min(len(t),m.end()+w); out.append(t[a:b]); last=b
        if len(out)>=mx: break
    print(f"{r['n']}|{r['hours_then']:.0f}h|{r['language'][:3]}|{r['helpful']}| "+' … '.join(out))
print('COUNT',c)
