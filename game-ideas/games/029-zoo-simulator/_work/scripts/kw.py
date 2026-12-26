# kw.py RAW kind regex  -> prints for each review with a match: number, language, free, hours, and 110 characters around each match
import sys,re,json
sys.stdout.reconfigure(encoding='utf-8')
p,kind,rx=sys.argv[1:4]; w=int(sys.argv[4]) if len(sys.argv)>4 else 110
n=0
for l in open(p,encoding='utf-8'):
    r=json.loads(l)
    if kind!='all' and r['kind']!=kind: continue
    t=(r.get('text') or r.get('review') or '').replace('\n',' ')
    m=list(re.finditer(rx,t,re.I))
    if m:
        n+=1
        print(r['n'],r['language'],'FREE' if r['free'] else 'bought',r['hours_then'],'h |',' ... '.join(t[max(0,x.start()-w):x.end()+w] for x in m[:4]))
print(n,'reviews')
