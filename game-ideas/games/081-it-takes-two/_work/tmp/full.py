import json,re,sys
rows={}
for l in open('/home/user/gmwork/games/081-it-takes-two/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); rows[r['n']]=r
for n in sys.argv[1:]:
    t=re.sub(r'\s+',' ',rows[n]['text']); print('['+n+' '+str(rows[n].get('date'))+']',t,'\n')
