import json,sys,io,re
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
for l in open('D:/Omar Games/games/007-fast-food-simulator/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r['n']==sys.argv[1]:
        t=' '.join(r['text'].split())
        for m in re.finditer(sys.argv[2],t,re.I):
            print(r['n'],r['date'],':',t[max(0,m.start()-int(sys.argv[3])):m.start()+int(sys.argv[4])]); print('---')
