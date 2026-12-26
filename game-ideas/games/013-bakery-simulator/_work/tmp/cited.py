import json,re,sys
base='D:/Omar Games/games/013-bakery-simulator/'
raw={}
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); raw[r.get('n')]=r
import glob
files=sys.argv[1].split(','); lim=int(sys.argv[2])
done=set()
for f in sys.argv[3].split(',') if len(sys.argv)>3 else []:
    t=open(glob.glob(base+f+'-*.md')[0],encoding='utf-8').read()
    done|=set(re.findall(r'\b([NP]\d{1,4})\b',t))
seen={}
for f in files:
    t=open(glob.glob(base+f+'-*.md')[0],encoding='utf-8').read()
    for m in re.finditer(r'\b([NP]\d{1,4})\b',t):
        n=m.group(1); s=t.rfind('\n',0,m.start())+1
        seen.setdefault(n,[]).append(f+': '+t[max(s,m.start()-90):m.end()+2].replace('\n',' '))
for n in sorted(seen,key=lambda x:(x[0],int(x[1:]))):
    if n in done: continue
    r=raw.get(n)
    print(f"## {n} <- "+" || ".join(seen[n][:2]))
    print("  ", (re.sub(r'\s+',' ',r['text'])[:lim] if r else 'NOT IN RAW'), f"({len(r['text'])})" if r else '')
