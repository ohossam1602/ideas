import json,sys,re
sys.stdout.reconfigure(encoding='utf-8')
pat=re.compile(sys.argv[1],re.I); W=int(sys.argv[2]); lim=int(sys.argv[3])
n=0
for line in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(line); t=re.sub(r'\s+',' ',r['text']); m=pat.search(t)
    if m:
        n+=1
        if n<=lim: print(r['n'],r['date'],'|',t[max(0,m.start()-W//2):m.start()+W//2])
print('total',n)
