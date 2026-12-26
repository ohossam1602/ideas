import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l)
    if r.get('n'): rows[r['n']]=r
def s(n,rx,w=130):
    r=rows.get(n)
    if not r: print(n,'MISSING'); return
    t=r['text'].replace('\n',' / '); m=re.search(rx,t,re.I)
    i=m.start() if m else 0
    print(n,f"[{r['language'][:4]} h{r['helpful']} len{len(t)}]",'' if m else 'NOHIT','|',t[max(0,i-w):i+w])
s('P291','visage'); s('P322','visage'); s('P448','visage'); s('P688','visage'); s('P892','visage'); s('P14','visage'); s('P31','visage')
s('P9','locura|años|2 personas'); s('N100','first|hour|beginning|start'); s('N235','first|hour|beginning|start'); s('P13','door|puert|drawer|caj|porta')
s('N150','50|fps'); s('N430','chases'); s('N123','worms'); s('P197','clock'); s('N412','clock'); s('N440','safe|visage'); s('N305','copy of visage'); s('N6','drunk'); s('P389','boat')
s('N167','tears'); s('P81','soliloqu'); s('N431','Audio'); s('N318','clock'); s('N92','死|やり直|ロード|演出'); s('N112','камер|фото'); s('N180','picture|photo'); s('N233','camera|photo'); s('N245','fotoğraf|kamera')
