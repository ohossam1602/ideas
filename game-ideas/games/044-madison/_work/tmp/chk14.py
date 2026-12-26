import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
def show(n,q='',w=300):
    r=rows.get(n)
    if not r: print(n,'MISSING'); return
    t=r['text'].replace('\n',' / ')
    i=t.lower().find(q.lower()) if q else 0
    if i<0: print('==',n,'NO HIT for',q,'len',len(t)); i=0
    print('==',n,r['language'],r['hours_then'],'h |',t[max(0,i-w):i+w])
show('N129','inventory',300); show('N129','pause',200)
show('N232','19',250); show('N109','28',100); show('N386','69',200); show('N328','80',200)
show('N24','4 hour',200); show('P21','4',150); show('N142','dynamic',200); show('N246','ghost',250)
show('N378','2',300); show('N427',"100",200); show('P615','',300); show('P643','',200); show('P704','',200)
