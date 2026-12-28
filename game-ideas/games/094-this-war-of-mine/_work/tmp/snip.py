import json,re,sys
R={}
for l in open('/home/claude/gmwork/games/094-this-war-of-mine/_work/reviews/raw.jsonl',encoding='utf8'):
    r=json.loads(l); R[('N' if r['kind']=='negative' else 'P')+re.sub(r'\D','',str(r['n']))]=r
w=int(sys.argv[1]) if len(sys.argv)>1 else 160
for l in sys.stdin:
    l=l.strip()
    if not l: continue
    k,_,rx=l.partition(':'); k=k.strip(); t=re.sub(r'\s+',' ',R[k]['text']) if k in R else None
    if t is None: print(k,'NO SUCH'); continue
    if rx=='*': print(f'== {k} {R[k]["date"][:7]} {t}'); continue
    ms=list(re.finditer(rx,t,re.I)) if rx else []
    if rx and not ms: print(f'== {k} /{rx}/ NOT FOUND: {t[:120]}'); continue
    if not ms: print(f'== {k} {t[:2*w]}'); continue
    out=[];e=-1
    for m in ms[:4]:
        if m.start()<e: continue
        out.append(t[max(0,m.start()-w):m.end()+w]); e=m.end()+w
    print(f'== {k} {R[k]["date"][:7]} /{rx}/ '+' ... '.join(out))
