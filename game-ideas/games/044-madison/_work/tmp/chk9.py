import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
def around(n,q,w=220):
    r=rows.get(n)
    if not r: print(n,'MISSING'); return
    t=r['text']; i=t.lower().find(q.lower()[:25])
    if i<0: i=0
    print('==',n,r['hours_then'],'h |',t[max(0,i-w):i+len(q)+w].replace('\n',' / '))
for n,q in [('P724','regret having ears'),('P51','randomized for no good'),('P104','plays with your memory'),('P29','chase is over'),('P119','streaming this game'),('P465','edges out Visage'),('P11','one minute you'),('N208','timejumps'),('P715','cassette tapes'),('P370','connect the dots'),('P467','mental illness'),('P740','logical if you'),('P241','tedious one'),('P7','most iconic'),('P338','puzzles change each time'),('P304','scariest game'),('P563','didnt make it past'),('P136','month')]:
    around(n,q,170)
