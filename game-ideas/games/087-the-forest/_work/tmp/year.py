import re,sys
sys.argv=['x']
sys.path.insert(0,'/home/claude/gmwork/games/087-the-forest/_work/tmp')
import count as c
def per(r):
    d=r['date']; return 'EA to 2018-04' if d<'2018-04-30' else '2018-05..2020' if d<'2021' else '2021..2023' if d<'2024' else '2024..2026'
for k in ['D05','D08','D09','D10','D03','D02','D14']:
    key=[x for x in c.T if x.startswith(k)][0]; kind,p=c.T[key]; rx=re.compile(p,re.I)
    out={}
    for r in c.R:
        if r['kind'][0]!='n': continue
        q=per(r); a,b=out.get(q,(0,0)); out[q]=(a+bool(rx.search(r['text'])),b+1)
    print(key,{q:f'{a}/{b}={100*a/b:.0f}%' for q,(a,b) in sorted(out.items())})
h=sorted(r['hours_then'] or 0 for r in c.R if r['kind'][0]=='n')
print('neg hours',sum(x<2 for x in h),sum(2<=x<10 for x in h),sum(10<=x<30 for x in h),sum(30<=x<100 for x in h),sum(x>=100 for x in h))
