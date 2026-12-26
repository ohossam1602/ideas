import re,json,sys
B='D:/Omar Games/games/014-firefighting-simulator-the-squad/_work/reviews/raw.jsonl'
rows={}
for l in open(B,encoding='utf-8'):
    r=json.loads(l); rows[r['n']]=r
W=int(sys.argv[2]); MAXN=int(sys.argv[3])
for line in open(sys.argv[1],encoding='utf-8'):
    line=line.strip()
    if not line: continue
    k,rx=line.split('|',1)
    r=rows[k]; t=re.sub(r'\s+',' ',r['text'])
    out=[]; last=-1
    for m in re.finditer(rx,t,re.I):
        if m.start()<last: continue
        a=max(0,m.start()-W); b=min(len(t),m.end()+W); last=b
        out.append(t[a:b])
        if len(out)>=MAXN: break
    print(f"{k} [{len(t)}|h{r.get('helpful')}|{r.get('hours_then')}/{r.get('hours_total')}|{r.get('date')}] "+(' ## '.join(out) if out else '!!NF!! '+t[:240]))
