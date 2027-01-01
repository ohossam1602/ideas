import json,re,sys
B='/home/claude/gmwork/games/043-visage/_work/'
rs=[json.loads(l) for l in open(B+'reviews/raw.jsonl',encoding='utf-8')]
R={r['n']:r for r in rs}
for n in sys.argv[2:]:
    r=R[n]; print('##',n,r['date'],r['language'],r['hours_then'],'\n'+r['text'][:int(sys.argv[1])],'\n')
