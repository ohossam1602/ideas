import json,sys
base='/home/user/gmwork/games/098-superliminal/'
rv={}
for l in open(base+'_work/reviews/raw.jsonl',encoding='utf8'):
    d=json.loads(l); rv[d.get('n')]=d
for x in sys.argv[1:]:
    d=rv[x]; print(f"[{x} {d['date']} {d['language'][:5]} {d['hours_then']}h help{d['helpful']}] {(d['text'] or '').replace(chr(10),' / ')}\n")
