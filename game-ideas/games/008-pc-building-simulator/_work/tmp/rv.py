import json,sys
sys.stdout.reconfigure(encoding='utf-8')
rev={}
for l in open('_work/reviews/raw.jsonl',encoding='utf-8'):
    j=json.loads(l); rev[j['n']]=j
cap=int(sys.argv[1])
for n in sys.argv[2:]:
    j=rev[n]; t=j['text'].replace('\n',' ')
    print(f"== {n} {j['language']} {j['date']} h={j['hours_then']} helpful={j['helpful']} len={len(t)}")
    print(t[:cap])
