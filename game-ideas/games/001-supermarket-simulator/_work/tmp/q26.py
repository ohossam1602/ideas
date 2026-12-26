exec(open('tmp/chk.py',encoding='utf-8').read())
for i,rx,w in [('P356','касс|самообслуж|10|десят',150),('P86','покупател|клиент|40',150),('P402','計量|weigh',60),('P437','レベル',150),('N565','pay|queue|line|wait',150),('N340','レベル101',50),('N406','code|digit|4',100),('N270','x',1)]:
    if rx=='x': continue
    t=N[i]['text'].replace('\n',' ')
    hits=list(re.finditer(rx,t,re.I))
    print(i,'|',' || '.join(t[max(0,m.start()-w):m.end()+w] for m in hits[:3]) if hits else 'NO MATCH: '+t[:300])
