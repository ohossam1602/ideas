import json,sys,re,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
raw={}
for l in open('D:/Omar Games/games/033-coffee-caravan/_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); raw[d['n']]=d
lim=int(sys.argv[1])
for k in sys.argv[2].split(','):
    d=raw.get(k)
    if not d: print(k,'MISSING'); continue
    t=re.sub(r'\s+',' ',d['text']).strip()
    print(f"{k} [{d['date']} {d['hours_then']}h/{d['hours_total']}h {d['language'][:4]} help{d['helpful']}{' REF' if d['refunded'] else ''}] {t[:lim]}{'' if len(t)<=lim else ' [+%d]'%(len(t)-lim)}")
