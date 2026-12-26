import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
def full(n,a=0,b=1100):
    t=rows[n]['text'].replace('\n',' / '); print('==',n,rows[n]['date'],'|',t[a:b])
full('N108')
t=rows['P438']['text'].replace('\n',' / ')
i=t.find('humming'); print('P438 ..',t[max(0,i-400):i+100])
