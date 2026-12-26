import json,re,sys,io,glob,os,subprocess
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
base='D:/Omar Games/games/029-zoo-simulator/_work'
rows=[json.loads(l) for l in open(base+'/reviews/raw.jsonl',encoding='utf-8')]
pages={os.path.basename(p):open(p,encoding='utf-8',errors='replace').read() for p in glob.glob(base+'/pages/*.txt')}
def norm(s): return re.sub(r'[^\w]+',' ',str(s).lower()).split()
def best(q):
    qw=norm(q); qs=set(qw); res=[]
    for r in rows:
        w=norm(r['text']); 
        if not w: continue
        n=len(qw)+3; top=0; at=0
        for i in range(0,max(1,len(w)-n+1)):
            c=len(qs&set(w[i:i+n]))
            if c>top: top,at=c,i
        res.append((top,str(r['n']),r['language'],r['free'],' '.join(w[max(0,at-4):at+n+4])))
    res.sort(reverse=True,key=lambda x:x[0])
    return len(qs),res[:2]
def inpages(q):
    qw=' '.join(norm(q))
    return [k for k,v in pages.items() if qw in ' '.join(norm(v))]
for q in open(base+'/tmp/quotes.txt',encoding='utf-8').read().splitlines():
    if not q.strip(): continue
    f,qt=q.split('\t',1)
    k,res=best(qt)
    print(f'## {f}: {qt}')
    pg=inpages(qt)
    if pg: print('   PAGE:',pg[:3])
    for top,n,lang,free,snip in res:
        if top>=max(3,int(k*0.5)): print(f'   {top}/{k} [{n}|{lang}{"|FREE" if free else ""}] {snip[:260]}')
