import re,json,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
base='D:/Omar Games/games/033-coffee-caravan/'
raw={}
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); raw[d['n']]=d
for a in sys.argv[1].split(','):
    k,s=a.split(':'); s=int(s)
    t=re.sub(r'\s+',' ',raw[k]['text']).strip()
    print(f"{k}>> {t[s:s+5300]}\n")
