import json,re,glob
raw={}
for l in open('_work/reviews/raw.jsonl'):
    x=json.loads(l); raw[x['n']]=x
out=[]
for f in sorted(glob.glob('_work/reviews/negative-0*.txt'))+sorted(glob.glob('_work/reviews/positive-0*.txt')):
    for line in open(f):
        m=re.match(r'\[([NP]\d+) \|.*?\] (.*)$',line.rstrip('\n'))
        if not m: continue
        n,t=m.groups()
        c=re.search(r' \[\+(\d+) characters\]$',t)
        if c:
            full=re.sub(r'\s+',' ',raw[n]['text']).strip()
            k=int(c.group(1))
            out.append((n,raw[n]['date'][:7],full[-(k+30):]))
s='\n'.join(f'[{a}|{b}] …{c}' for a,b,c in out)
print(len(out),len(s))
i=0;p=1;buf=''
for a,b,c in out:
    ln=f'[{a}|{b}] …{c}\n'
    if len(buf.encode())+len(ln.encode())>58000:
        open(f'_work/tmp/rest-{p:02}.txt','w').write(buf);p+=1;buf=''
    buf+=ln
open(f'_work/tmp/rest-{p:02}.txt','w').write(buf);print(p)
