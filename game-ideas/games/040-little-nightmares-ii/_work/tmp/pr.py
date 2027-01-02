import json,sys
rows={}
for l in open('/home/user/gmwork/games/040-little-nightmares-ii/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); rows[r['n']]=r
for a in sys.argv[1:]:
    n,*lim=a.split(':'); r=rows[n]; t=' '.join(r['text'].split())
    s=int(lim[0]) if lim else 0; e=int(lim[1]) if len(lim)>1 else 3000
    print('###',n,r['date'],r['language'],'votes',r['helpful'],'h',r['hours_then'],'len',len(t)); print(t[s:e]); print()
