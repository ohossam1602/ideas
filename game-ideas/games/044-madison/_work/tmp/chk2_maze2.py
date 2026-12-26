import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R={r['n']:r for r in (json.loads(l) for l in open('raw.jsonl',encoding='utf-8')) if r['n']}
ids="N31 N59 N61 N98 N120 N123 N129 N160 N168 N188 N212 N238 N256 N257 N285 N296 N302 N305 N307 N309 N321 N366 N392 N398 N412 N418 N425".split()
pat=re.compile(r".{0,90}(maze|labyrinth|laberint|lab[iy]r|迷宫|迷宮|미로|迷路|lab[ui]rynt|Irrgarten|bludiš|лабиринт|labirent|tunnel maze).{0,90}", re.I)
for k in ids:
    t=R[k]['text'].replace('\n',' ')
    m=pat.search(t)
    print(k,R[k]['date'],'::',(m.group(0) if m else '(no match)'))
