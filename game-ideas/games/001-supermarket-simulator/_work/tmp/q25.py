exec(open('tmp/chk.py',encoding='utf-8').read())
def around(i,rx,w=110):
    t=N[i]['text'].replace('\n',' ')
    m=re.search(rx,t,re.I)
    print(i,'|',t[max(0,m.start()-w):m.end()+w] if m else 'NO MATCH['+rx+']: '+t[:200])
for i,rx in [('P86','40|level 26|26'),('P816','105|115'),('P356','self|checkout|auto'),('N406','code|sticker|weigh'),('P447','sticker'),('N565','scale'),('P402','scale'),('N270','x'),('P123','x'),('P427','x'),('P497','x'),('N340','101'),('P437','level'),('N627','x'),('N436','x'),('N585','x'),('N212','x'),('N646','x'),('P904','x'),('P206','scrambling'),('N1000','time|order')]:
    if rx=='x': continue
    around(i,rx)
