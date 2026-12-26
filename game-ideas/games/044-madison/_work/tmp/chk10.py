import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
def show(n,q=None,w=250,full=False):
    r=rows.get(n)
    if not r: print(n,'MISSING'); return
    t=r['text'].replace('\n',' / ')
    if full or not q: print('==',n,r['date'],r['language'],r['hours_then'],'h |',t[:w*2]); return
    i=t.lower().find(q.lower()[:20]); i=max(i,0)
    print('==',n,r['date'],r['language'],r['hours_then'],'h |',t[max(0,i-w):i+len(q)+w])
show('P315','GTX',200)
show('P327','20 min',300)
show('P78','middle',300)
show('P644','60',300)
show('N40','48',200)
show('N109','48',200)
show('N155',w=300,full=True)
show('N92',w=300,full=True)
show('N51','close enough',200)
show('N307','3 cm',300)
show('N327','foto',300)
show('N321','álbum',300)
show('N149','camera',300)
show('P953','37',300)
