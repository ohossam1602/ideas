import json,sys,re,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
raw=sys.argv[1]; outdir=sys.argv[2]
rows=[json.loads(l) for l in open(raw,encoding='utf-8')]
def key(r):
    return (0 if r['kind'].startswith('neg') else 1, int(re.sub(r'\D','',str(r['n'] or '')) or 9999))
rows.sort(key=key)
print(rows[0]['kind'],rows[-1]['kind'],rows[0]['date'])
buf=[];parts=[];size=0
for r in rows:
    t=re.sub(r'\s+',' ',str(r['text'] or ''))
    m=f"[{r['n']}|{r['date'][:10] if isinstance(r['date'],str) else r['date']}|{r['hours_then']}/{r['hours_total']}h|{r['language']}"
    if r['refunded']: m+='|REFUND'
    if r['free']: m+='|FREE'
    if r['helpful']: m+=f"|+{r['helpful']}"
    if r['funny']: m+=f"|lol{r['funny']}"
    m+='] '
    s=m+t
    buf.append(s); size+=len(s.encode('utf-8'))
    if size>58000:
        parts.append(buf);buf=[];size=0
if buf: parts.append(buf)
for i,p in enumerate(parts,1):
    open(f"{outdir}/full-{i}.txt",'w',encoding='utf-8').write('\n'.join(p)+'\n')
    print(i,len(p),p[0][:20],p[-1][:20],sum(len(x.encode('utf-8')) for x in p))
ans=[(r['n'],re.sub(r'\s+',' ',str(r['developer_answer'] or ''))) for r in rows if r.get('developer_answer')]
print('answers',len(ans),sum(len(a) for _,a in ans))
open(f"{outdir}/answers.txt",'w',encoding='utf-8').write('\n'.join(f'[{n}] {a}' for n,a in ans))
neg=[r for r in rows if r['kind'].startswith('neg')];pos=[r for r in rows if r['kind'].startswith('pos')]
import statistics as st
print('neg',len(neg),'pos',len(pos))
print('refund neg',sum(1 for r in neg if r['refunded']),'pos',sum(1 for r in pos if r['refunded']))
print('refund hours neg',sorted(r['hours_then'] for r in neg if r['refunded']))
print('free neg',sum(1 for r in neg if r['free']),'pos',sum(1 for r in pos if r['free']))
print('median total', st.median([r['hours_total'] for r in rows]), st.quantiles([r['hours_total'] for r in rows],n=4), max(r['hours_total'] for r in rows))
print('median then neg',st.median([r['hours_then'] for r in neg]),'pos',st.median([r['hours_then'] for r in pos]))
from collections import Counter
print(Counter(r['language'] for r in rows))
print(max(str(r['date']) for r in rows),min(str(r['date']) for r in rows))
def mon(d): return str(d)[:7]
c=Counter((mon(r['date']),r['kind'][:3]) for r in rows)
print({k:c[k] for k in sorted(c)})
