import json,random,re
R=[json.loads(l) for l in open('/home/claude/gmwork/games/101-viewfinder/_work/reviews/raw.jsonl')]
N=[r for r in R if r['n'].startswith('N') and len(r['text'])>40]; P=[r for r in R if r['n'].startswith('P') and len(r['text'])>40]
print(len(R),len(N),len(P),len([r for r in R if r['n'].startswith('N')]))
random.seed(101)
d='/home/claude/gmwork/games/101-viewfinder/_work/tmp/'
for nm,S in(('neg',random.sample(N,100)),('pos',random.sample(P,100))):
    S.sort(key=lambda r:int(r['n'][1:]))
    out=[]
    for r in S:
        t=re.sub(r'\s+',' ',r['text'])
        if len(t)>2600: t=t[:2600]+' [CUT]'
        out.append('[%s] %s'%(r['n'],t))
    s='\n'.join(out);print(nm,len(s))
    k=0;buf='';
    for l in out:
        if len(buf)+len(l)>52000: k+=1;open(d+'s-%s-%d.txt'%(nm,k),'w').write(buf);buf=''
        buf+=l+'\n'
    k+=1;open(d+'s-%s-%d.txt'%(nm,k),'w').write(buf)
