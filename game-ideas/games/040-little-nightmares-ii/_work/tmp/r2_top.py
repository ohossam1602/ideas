import json,sys
rows=[json.loads(l) for l in open('/home/user/gmwork/games/040-little-nightmares-ii/_work/reviews/raw.jsonl',encoding='utf-8')]
rows=[r for r in rows if r['n']]
rows.sort(key=lambda r:-r['helpful'])
a,b,c=map(int,sys.argv[1:4])
for r in rows[a:b]:
    t=' '.join(r['text'].split())
    print('###',r['n'],r['date'][:7],r['language'][:6],'v',r['helpful'],'len',len(t)); print(t[:c])
