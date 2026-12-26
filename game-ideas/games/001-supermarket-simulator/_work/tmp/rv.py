# rv.py N1,P2 [maxlen] : print reviews from raw.jsonl by number
import json,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
R='D:/Omar Games/games/001-supermarket-simulator/_work/reviews/raw.jsonl'
d={}
for l in open(R,encoding='utf-8'):
    j=json.loads(l); d[j['n']]=j
w=int(sys.argv[2]) if len(sys.argv)>2 else 900
for n in sys.argv[1].split(','):
    j=d.get(n)
    if not j: print(n,'MISSING'); continue
    t=j['text'].replace('\n',' / ')
    print(f"[{n} {j['date']} then {j['hours_then']}h total {j['hours_total']}h {j['language']} helpful {j['helpful']} len {len(t)}] {t[:w]}")
