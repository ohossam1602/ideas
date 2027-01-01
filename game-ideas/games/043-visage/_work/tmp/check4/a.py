import json,re
B='/home/claude/gmwork/games/043-visage/_work/'
rs=[json.loads(l) for l in open(B+'reviews/raw.jsonl',encoding='utf-8')]
R={r['n']:r for r in rs if re.fullmatch(r'[NP]\d+',r.get('n') or '')}
L={}
for l in open(B+'notes.md',encoding='utf-8').read().split('## RECOUNT')[1].splitlines():
    m=re.match(r'- (0[89]-[^:(]+?)(?: \([^)]*\))?: (\d+) \(([NP])\): (.*)',l)
    if m:
        ns=m[4].split(); L[m[1]]=(int(m[2]),m[3],[int(x) for x in ns])
        print(m[1],m[2],len(ns),len(set(ns)),[x for x in ns if m[3]+x not in R])
def per(k):
    ns=L[k][2]; return [sum(1 for x in ns if h<=x<h+100) for h in range(1,1000,100)]
for k in ['09-1','09-2','09-3','09-11','09-13']: print(k,per(k),'first110',sum(x<=110 for x in L[k][2]))
v=sum((L[k][2] for k in L if k.startswith('09-14')),[]); print('14',len(v),sum(x<=110 for x in v),sum(110<x<=211 for x in v))
print('dates',R['N110']['date'],R['N211']['date'],R['N212']['date'])
neg=set(x for k in L if L[k][1]=='N' for x in L[k][2]); print('neg in no list',995-len(neg))
for x in v:
    t=R['N%d'%x]['text']
    if re.search(r'\bVR\b|virtual',t,re.I): print('VR',x)
import collections
