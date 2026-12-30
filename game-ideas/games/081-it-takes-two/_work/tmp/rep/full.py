import json,re,sys
rows={}
for l in open('/home/user/gmwork/games/081-it-takes-two/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); rows[r['n']]=r
m=int(sys.argv[1])
for n in sys.argv[2:]:
    t=re.sub(r'\s+',' ',rows[n]['text']); print('['+n+' '+rows[n]['language'][:7]+' '+str(rows[n].get('hours_then'))+'h]',t[:m],'\n')
