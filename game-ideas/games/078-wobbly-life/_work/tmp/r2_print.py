import json,sys
rows=[json.loads(l) for l in open('/home/user/gmwork/games/078-wobbly-life/_work/reviews/raw.jsonl',encoding='utf8')]
d={r['n']:r for r in rows if r['n']}
for a in sys.argv[1:]:
    n,_,o=a.partition(':'); r=d[n]; t=r['text'].replace('\n',' / ')
    print(n,r['date'],r['language'],r['hours_then'],'h:',t[int(o or 0):]); 
    if r['developer_answer']: print('   ANSWER:',r['developer_answer'][:900].replace('\n',' '))
    print()
