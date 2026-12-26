import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
def full(n,a=0,b=900):
    t=rows[n]['text'].replace('\n',' / '); print('==',n,rows[n]['date'],'|',t[a:b])
full('P9',0,342)
full('P615',0,200)
full('N92',150,331)
t=rows['N440']['text'].replace('\n',' / ')
for m in re.finditer(r'safe|anywhere|afraid|threat|die|roam|chase',t,re.I):
    print('N440 ..',t[max(0,m.start()-100):m.start()+120])
full('N233',0,942)
