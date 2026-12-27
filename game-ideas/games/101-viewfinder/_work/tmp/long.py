import json,re
R=[json.loads(l) for l in open('reviews/raw.jsonl')]
shown=''
import glob
P={}
for f in glob.glob('reviews/*-0*.txt'):
    for l in open(f):
        m=re.match(r'\[([NP]\d+) .*\[\+(\d+) characters\]\s*$',l)
        if m: P[m[1]]=int(m[2])
out=[];
for r in R:
    n=P.get(r['n'],0)
    if len(r['text'])>1400 and n: out.append((r['n'],r['date'][:7],r['language'],re.sub(r'\s+',' ',r['text'][-n-30:])))
print(len(out),sum(len(o[3].encode()) for o in out), sum(P.values()))
buf='';i=1
for o in out:
    s='[%s %s %s] ...%s\n'%o
    if len(buf.encode())+len(s.encode())>54000:
        open('tmp/long-%d.txt'%i,'w').write(buf);i+=1;buf=''
    buf+=s
open('tmp/long-%d.txt'%i,'w').write(buf);print(i)
