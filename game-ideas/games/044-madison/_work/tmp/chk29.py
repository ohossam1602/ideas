import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
def s(n,rx,w=220):
    r=rows.get(n)
    if not r: print(n,'MISSING'); return
    t=r['text'].replace('\n',' / '); m=re.search(rx,t,re.I); i=m.start() if m else 0
    print(n,r['date'],f"len{len(t)}",'' if m else 'NOHIT','|',t[max(0,i-w):i+w])
s('N321','0 jumpscare|bunker|amnesia'); s('N315','bunker|amnesia'); s('N186','jump'); s('N19','prefer|instead|better|visage|outlast|layers'); s('N27','prefer|instead|better|visage|outlast'); s('N190','martha')
