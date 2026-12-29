import re,json,sys
base='/home/user/gmwork/games/091-grounded/'
read=set('''P600 P735 P844 P639 P680 P706 P817 N628 N831 P978 N684 N572 P615 P762 N541 N297 N901 N939 N883 N630 P170 N524 P834 N858 P930 P693 P804 N895 P427 P560 P625 P940 P654 P415 N230 N649 N210 P498 P690 P168 N836 N526 P429 N98 P288 P549 N242 N742 P142 P205 P290 N950 N718 N917 N923 N407 P347 P781 P944 P971 P717 P677 P710 P585 N290 N750 N642 P794 N941 N864 N208 P147 N852 P151 P222 P394 P390 P579 P611 P573 P574'''.split())
R={}
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf8'):
    r=json.loads(l)
    if r['n']: R[r['n']]=r
from collections import defaultdict
cl=defaultdict(list)
import glob
for f in sys.argv[1].split(','):
    p=glob.glob(base+f+'-*.md')[0]
    for i,l in enumerate(open(p,encoding='utf8'),1):
        for m in re.finditer(r'\b[NP]\d{1,3}\b',l):
            if m.group() in read: continue
            s=max(0,m.start()-150); cl[m.group()].append(f+':'+str(i)+' '+l[s:m.end()+4].strip())
skip=set()
if len(sys.argv)>5:
    for f in sys.argv[5].split(','):
        p=glob.glob(base+f+'-*.md')[0]
        skip|=set(re.findall(r'\b[NP]\d{1,3}\b',open(p,encoding='utf8').read()))
for k in list(cl):
    if k in skip: del cl[k]
lo,hi=int(sys.argv[2]),int(sys.argv[3]); mx=int(sys.argv[4])
ks=sorted(cl,key=lambda x:(x[0],int(x[1:])))
print(len(ks),sum(min(mx,len(R[k]['text'])) for k in ks))
for k in ks[lo:hi]:
    t=re.sub(r'\s+',' ',R[k]['text'])
    print(f"### {k} {R[k]['date'][:7]} {R[k]['hours_then']}h")
    for c in cl[k]: print('  >',c)
    print('  ',t[:mx]+(f' [...{len(t)}]' if len(t)>mx else ''))
