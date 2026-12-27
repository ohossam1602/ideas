import json,re,glob
R=[json.loads(l) for l in open('reviews/raw.jsonl')]
P={}
for f in glob.glob('reviews/*-0*.txt'):
    for l in open(f):
        m=re.match(r'\[([NP]\d+) .*\[\+(\d+) characters\]\s*$',l)
        if m: P[m[1]]=int(m[2])
buf='';i=1;c=0
for r in R:
    n=P.get(r['n'],0)
    if n>45 and len(r['text'])<=1400:
        c+=1
        s='[%s %s] ..%s\n'%(r['n'],r['date'][:7],re.sub(r'\s+',' ',r['text'][-n-12:]))
        if len(buf.encode())+len(s.encode())>56000:
            open('tmp/mid-%d.txt'%i,'w').write(buf);i+=1;buf=''
        buf+=s
open('tmp/mid-%d.txt'%i,'w').write(buf);print(i,c)
