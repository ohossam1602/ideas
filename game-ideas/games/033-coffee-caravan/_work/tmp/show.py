import re,json,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
base='D:/Omar Games/games/033-coffee-caravan/'
raw={}
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); raw[d['n']]=d
lim=int(sys.argv[1]); 
for k in sys.argv[2].split(','):
    d=raw[k]; t=re.sub(r'\s+',' ',d['text']).strip()
    more='' if len(t)<=lim else ' [...%d more]'%(len(t)-lim)
    print(f"{k} [{d['date']} {d['hours_then']}h/{d['hours_total']}h {d['language']} help{d['helpful']}{' REFUND' if d['refunded'] else ''}] {t[:lim]}{more}")
