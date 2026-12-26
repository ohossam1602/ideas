import re,json,sys,glob,random,os
sys.stdout.reconfigure(encoding='utf-8')
base='D:/Omar Games/games/028-animal-shelter-simulator/'
rv={}
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); rv[d['n']]=d
pairs=[]
for f in sorted(glob.glob(base+'[01]*.md')):
    name=os.path.basename(f)
    for i,line in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'\b([NP]\d{1,3})\b',line):
            n=m.group(1)
            if n in rv:
                s=max(0,m.start()-170); e=min(len(line),m.end()+60)
                pairs.append((name,i,n,line[s:e].strip()))
print('total cites',len(pairs),'distinct',len(set(p[2] for p in pairs)))
seen=set('P812 P422 N364 P62 N184 P245 P20 P30 P11 P673 N365 N184 P9 P272 P331 P459 P320 P5 N489 N60 N293 P417 P127 P486 P990 P835 P466 N452 N268 N153 P532 N108 P566 N430 P866'.split())
random.seed(int(sys.argv[1]))
cand=[p for p in pairs if p[2] not in seen]
pick=[]
used=set()
for p in random.sample(cand,len(cand)):
    if p[2] not in used:
        pick.append(p); used.add(p[2])
    if len(pick)>=int(sys.argv[2]): break
for name,i,n,ctx in pick:
    t=rv[n]['text'].replace('\n',' ')
    print('==',n,name[:2],i,'::',ctx)
    print('   REVIEW',rv[n]['language'][:5],len(t),':',t[:int(sys.argv[3])])
