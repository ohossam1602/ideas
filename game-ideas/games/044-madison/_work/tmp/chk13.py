import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
def show(n,q='',w=300,full=False):
    r=rows.get(n)
    if not r: print(n,'MISSING'); return
    t=r['text'].replace('\n',' / ')
    if q:
        i=t.lower().find(q.lower()); i=max(i,0); s=t[max(0,i-w):i+w]
    else: s=t[:w*3]
    print('==',n,r['date'],r['language'],r['hours_then'],'h helpful',r['helpful'],'|',s)
show('N439','留',400); show('N439',w=400)
show('N434','gramophone',350); show('N97'); show('N129','safe',300); show('N36'); show('P36','',200); show('P143','',200)
show('P950','FEAR',200); show('N222'); show('N76','clue',250); show('P256','padlock',250); show('P438','padlock',200)
