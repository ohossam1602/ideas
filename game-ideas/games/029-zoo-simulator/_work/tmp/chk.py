import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
rows=[json.loads(l) for l in open('D:/Omar Games/games/029-zoo-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
for r in rows:
    d=str(r['date'])[:10]; a=re.sub(r'\s+',' ',r.get('developer_answer') or ''); t=re.sub(r'\s+',' ',r['text'])
    if d>='2026-11' : print('REV',r['n'],d,r['language'],t[:200],'|| DEV:',a[:250])
    if re.search(r'40 achievements|all (the )?achievements|achievable|possible to (get|obtain|unlock)',a,re.I): print('DEV40',r['n'],d,a[:300])
    if re.search(r'10\+? times within|within 5 minutes',t,re.I): print('X10',r['n'],d,r['hours_then'],t[:300])
    if str(r['n']) in ('P99',): print('P99',t[:400])
neg=[r for r in rows if r['kind'].startswith('neg')]
kw=r'crash|not start|doesn.t start|won.t start|absturz|abst[üu]rz|stürzt|plante|вылет|crasht|se cierra|fecha sozinho|parvi|zacina|zamr|crasha|boot|launch|闪退|崩溃|起動|落ち'
ids=[(r['n'],r['hours_then'],r['language']) for r in neg if re.search(kw,r['text'],re.I)]
print('crash-like neg',len(ids),ids)
