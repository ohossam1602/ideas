import io,contextlib,re,sys
sys.path.insert(0,'/home/claude/gmwork/games/094-this-war-of-mine/_work/tmp')
from c1 import R
# usage: k.py [-w N] [-m MAX] regex  OR  ID regex
a=sys.argv[1:]; w=130; m=12
while a[0] in('-w','-m'):
    if a[0]=='-w': w=int(a[1])
    else: m=int(a[1])
    a=a[2:]
for q in a:
    ids=None
    mm=re.match(r'^([NP]\d+(?:,[NP]\d+)*)::(.*)$',q,re.S)
    if mm: ids=mm.group(1).split(','); q=mm.group(2)
    rx=re.compile(q,re.I); hits=[(k,[x for x in rx.finditer(d['text'])]) for k,d in R.items() if (not ids or k in ids)]
    hits=[h for h in hits if h[1]]
    print(f'#### {q}  reviews: {len(hits)} (neg {sum(k[0]=="N" for k,_ in hits)}, pos {sum(k[0]=="P" for k,_ in hits)})')
    if 0 and ids and len(hits)<len(ids): print('   NO HIT:',[i for i in ids if i not in [h[0] for h in hits]])
    for k,h in hits[:m]:
        t=R[k]['text']; last=-1; 
        for x in h[:3 if not ids else 6]:
            if x.start()<last: continue
            print(' ',k,R[k]['date'],'...',t[max(0,x.start()-w):x.end()+w].replace('\n',' ')); last=x.end()+w
