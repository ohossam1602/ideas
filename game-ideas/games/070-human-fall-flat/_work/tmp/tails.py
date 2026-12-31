import json,re,glob
rows={}
for l in open('reviews/raw.jsonl'):
    d=json.loads(l); rows[d['n']]=d
print(list(next(iter(rows.values())).keys()))
out={'N':[], 'P':[]}
for f in sorted(glob.glob('reviews/negative-*.txt')+glob.glob('reviews/positive-*.txt')):
    for l in open(f):
        m=re.match(r'\[([NP]\d+) \|.*?\] (.*)',l)
        if not m: continue
        t=re.search(r' \[\+(\d+) characters\]\s*$',l)
        if t:
            n=m.group(1); full=re.sub(r'\s+',' ',rows[n]['text'] if 'text' in rows[n] else rows[n]['review']).strip()
            k=int(t.group(1)); out[n[0]].append((n,rows[n].get('lang',rows[n].get('language')),full[-(k+30):]))
for c in 'NP':
    tot=0;p=1;buf=''
    for n,la,t in out[c]:
        s=f'[{n}|{la}] …{t}\n'
        if len(buf)+len(s)>52000:
            open(f'tmp/tail-{c}-{p:02d}.txt','w').write(buf);p+=1;buf=''
        buf+=s; tot+=len(s)
    open(f'tmp/tail-{c}-{p:02d}.txt','w').write(buf)
    print(c,len(out[c]),tot,p)
