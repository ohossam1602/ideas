import json,random,re
B='/home/claude/run/game-ideas/games/105-stray/_work/tmp/check1/'; H=B+'g/_work/tmp/r2/'
R={r['n']:r for r in json.load(open(H+'all.json'))}; C={}
for f in('codes-neg.tsv','codes-pos.tsv'):
    for l in open(H+f): n,c=l.rstrip('\n').split('\t'); C[n]=set(c.split())
PT={'08-1':'+g','08-2':'+s','08-3':'+c','08-12':'+i','09-1':'st ch','09-2':'sh pr','09-3':'ga','09-13':'sk bt oc'}
rnd=random.Random(10501); S={}
for g in 'NP':
    base=sorted(n for n in C if n[0]==g and n[1:].isdigit()); s=rnd.sample(base,90); top={}
    for p,c in PT.items():
        c=set(c.split()); w=[n for n in s if C[n]&c]; pool=[n for n in base if C[n]&c and n not in s]; rnd.shuffle(pool)
        add=pool[:max(0,25-len(w))]; top[p]=add
    S[g]=dict(srs=s,top=top)
json.dump(S,open(B+'sample.json','w'))
k=0
for g in 'NP':
    al=sorted(set(S[g]['srs'])|set(x for v in S[g]['top'].values() for x in v),key=lambda n:int(n[1:]))
    print(g,len(al),sum(len(R[n]['text']) for n in al),{p:len(v) for p,v in S[g]['top'].items()})
    buf='';i=1
    for n in al:
        t=re.sub(r'\s+',' ',R[n]['text']); t=re.sub(r'\[/?[a-z0-9*=]+\]','',t); e=f"{n}: {t}\n"
        if len((buf+e).encode())>29500: open(f'{B}read-{g}{i}.txt','w').write(buf); i+=1; buf=''
        buf+=e
    open(f'{B}read-{g}{i}.txt','w').write(buf); print('files',i)
