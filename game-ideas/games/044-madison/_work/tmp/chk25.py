import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
def full(n,limit=1500):
    r=rows.get(n)
    if not r: print(n,'MISSING'); return
    t=r['text'].replace('\n',' / ')
    print('==',n,r['date'],r['language'],r['hours_then'],'h helpful',r['helpful'],'len',len(t),'|',t[:limit])
full('N109'); full('N155',900); full('N378',600); full('P974',900); full('P865',600); full('N185',900); full('P649',500); full('P973',500); full('P73',600); full('N24',300)
t=rows['N434']['text']; i=t.find('scariest'); print('N434 scariest:',t[max(0,i-150):i+100], '| helpful',rows['N434']['helpful'])
i=t.find('padding'); print('N434 padding:',t[max(0,i-150):i+100])
