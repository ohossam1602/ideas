import json,re,io,sys
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
G='D:/Omar Games/games/001-supermarket-simulator/'
d={}
for l in open(G+'_work/reviews/raw.jsonl',encoding='utf-8'):
    j=json.loads(l); d[j['n']]=j
import glob
for f in sorted(glob.glob(G+'[01]*.md')):
    for i,line in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'(?<![\w])([NP]\d{1,4})\b([^()\n.;|]{0,25}?)\b(\d{1,3})(\.\d)? hours|\b(\d{1,3})(\.\d)? hours[^()\n.;|]{0,25}?\(?\b([NP]\d{1,4})\b',line):
            n=m.group(1) or m.group(7); h=int(m.group(3) or m.group(5))
            j=d.get(n)
            if j: print(f"{f[len(G):][:2]}:{i} {n} says {h}; then {j['hours_then']} total {j['hours_total']} :: {line[max(0,m.start()-40):m.end()+20].strip()}")
