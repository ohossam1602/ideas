import json,sys
sys.stdout.reconfigure(encoding='utf-8')
p='D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl'
rows={}
for l in open(p,encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
lim=int(sys.argv[1])
for w in sys.argv[2:]:
    r=rows.get(w)
    if not r: print(w,'MISSING'); continue
    print('=====',w,r['date'],r['hours_then'],r['hours_total'],r['language'],'helpful',r['helpful'],'free',r['free'],'refund',r['refunded'])
    print(r['text'][:lim])
