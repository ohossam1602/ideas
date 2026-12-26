import re,json,sys
sys.stdout.reconfigure(encoding='utf-8')
rv={}
for l in open('D:/Omar Games/games/028-animal-shelter-simulator/_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); rv[d['n']]=d
dizz=r'motion ?sick|dizz|nause|head ?ache|schwindel|übel|тошнит|укачива|晕|멀미|kręci|mal de|mareo|enjôo|mide bulan'
for n in ['N11','N226','N364','N370','N397','N410','N420','N461','N511','P13','P40','P55','P68','P327','P476','P481','P591','P668','P767']:
    t=rv[n]['text']
    m=re.search(dizz,t,re.I)
    print(n, rv[n]['language'], '...',t[max(0,m.start()-100):m.end()+100].replace(chr(10),' '))
