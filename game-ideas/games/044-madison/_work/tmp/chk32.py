import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
keys=set()
for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); keys|=set(r)
    blob=json.dumps(r,ensure_ascii=False)
    if re.search(r'2017',blob) and re.search(r'infliction',blob,re.I):
        print(r.get('n'),r.get('date'),'|',blob[:700])
print(sorted(keys))
