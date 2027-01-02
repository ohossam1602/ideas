import json,re,sys
rows=[json.loads(l) for l in open(sys.argv[1],encoding='utf-8')]
rows=[r for r in rows if r['n']]
for r in rows:
    if r['date']>='2026' and re.search(r'boat|ship|flash|memory|past|корабл|船|회상|배|bateau|barco',r['text'],re.I): print(r['n'],r['date'],r['language'],r['text'][:900].replace('\n',' ')); print()
for n in ('P126','P563','P162','N325','P103'):
    for r in rows:
        if r['n']==n: print(n,r['date'],r['text'][:1500].replace('\n',' ')); print()
