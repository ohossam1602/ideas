import json,sys,io,re
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
d={}
for l in open('D:/Omar Games/games/001-supermarket-simulator/_work/reviews/raw.jsonl',encoding='utf-8'):
    j=json.loads(l); d[j['n']]=j
for a in sys.argv[1:]:
    n,p=a.split(':',1); j=d[n]; t=j['text'].replace('\n',' ')
    hits=[t[max(0,m.start()-70):m.end()+70] for m in re.finditer(p,t)][:3]
    print(f"[{n} then {j['hours_then']} total {j['hours_total']}]",' || '.join(hits))
