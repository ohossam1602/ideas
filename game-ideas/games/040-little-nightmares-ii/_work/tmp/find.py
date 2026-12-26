import json,re,sys
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl' if False else 'reviews/raw.jsonl',encoding='utf-8')]
pat=sys.argv[1]; w=int(sys.argv[2]) if len(sys.argv)>2 else 90; mx=int(sys.argv[3]) if len(sys.argv)>3 else 12
rx=re.compile(pat,re.I)
n=0
for r in rows:
    m=rx.search(r.get('text',''))
    if m:
        n+=1
        if n<=mx: print(r['n'],r.get('helpful'),str(r.get('date',''))[:7],'|',r['text'][max(0,m.start()-w):m.end()+w].replace(chr(10),' '))
print('== total',n)
