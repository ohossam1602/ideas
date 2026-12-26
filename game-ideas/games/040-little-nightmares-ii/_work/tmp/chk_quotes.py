import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
R=[json.loads(l) for l in open(sys.argv[1],encoding='utf-8')]
def norm(s): return re.sub(r'\s+',' ',s.replace('\u2019',"'").replace('\u201c','"').replace('\u201d','"').lower())
T=[(r,norm(r['text'])) for r in R]
def find(q,width=160):
    k=norm(q)
    out=[(r,t) for r,t in T if k in t]
    print('##',q,'->',len(out))
    for r,t in out[:3]:
        i=t.find(k); print('  ',r['n'],r['kind'][:3],'helpful',r['helpful'],r['language'],'h=',r['hours_total'],'|',t[max(0,i-width):i+len(k)+width])
for q in sys.argv[2].split("|"):
    find(q)
