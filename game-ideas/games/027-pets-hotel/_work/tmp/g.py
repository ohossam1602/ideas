import json,re,io,sys,os
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
rows=[json.loads(l) for l in open('D:/Omar Games/games/027-pets-hotel/_work/reviews/raw.jsonl',encoding='utf-8') if l.strip()]
def g(name,rx,b=80,a=160,lim=40,per=3):
    rx=re.compile(rx,re.I); c=0
    print('=====',name)
    for r in rows:
        t=r['text'] or ''
        ms=list(rx.finditer(t))
        if ms:
            c+=1
            if c<=lim:
                last=-1; out=[]
                for m in ms:
                    if m.start()<last: continue
                    out.append(t[max(0,m.start()-b):m.end()+a].replace('\n',' ')); last=m.end()+a
                    if len(out)>=per: break
                print(f"[{r['n']}] {r['language'][:3]} {r['date'][:7]} {r['hours_then']}h:", ' || '.join(out))
    print('hits',c)
exec(open(sys.argv[1],encoding='utf-8').read())
