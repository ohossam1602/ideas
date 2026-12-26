import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=[json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')]
rx=re.compile(r'bl+u+e*[ \-_]*k?n+[eao]+|blue (man|boy|guy|dude|monster|demon|thing|ghost|fella)|mr\.? ?blue|синий (человек|монстр|демон|мужик)|青(腿|色)|蓝(人|腿)',re.I)
for r in R:
    n=r.get('n','')
    if not n.startswith('P'): continue
    t=r['text'].replace('\n',' ')
    for m in rx.finditer(t):
        if re.search(r'blue[ \-_]{0,3}knee',m.group(0),re.I): continue
        print(n,r['language'][:3],'|',t[max(0,m.start()-60):m.end()+40]); break
