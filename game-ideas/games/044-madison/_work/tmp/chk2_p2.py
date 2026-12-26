import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
R={r['n']:r for r in (json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')) if r['n']}
rx=re.compile(r'maze|labyrinth|лабиринт|迷宫|迷宮|church|церк|教堂|igreja|iglesia|교회|clock|час[ао]|时钟|时间|cuckoo|кукуш|relog|reloj|시계|뻐꾸기',re.I)
t=open('D:/Omar Games/games/044-madison/_work/reviews/positive-02.txt',encoding='utf-8').read()
ns=list(dict.fromkeys(re.findall(r'(?m)^\W*(P[0-9]+)\b',t)))
for n in ns:
    if n not in R: continue
    s=R[n]['text']
    for m in list(rx.finditer(s))[:2]:
        print(n,'|',s[max(0,m.start()-50):m.end()+60].replace('\n',' '))
