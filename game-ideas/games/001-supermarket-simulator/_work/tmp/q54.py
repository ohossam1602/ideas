exec(open('tmp/chk.py',encoding='utf-8').read())
rx=r"penn(y|ies)|\bcents?\b|coins?\b|quarters?\b|dimes?\b|nickels?\b|small change|копе|мелоч|монет|硬币|零钱|一分|分钱|小銭|一円|동전|잔돈|bozuk|kuruş|centavos?|moedas?|monedas?|centimes|pièces|Cent-|Münzen|Kleingeld|monet[ey]\b|drobn|centesimi|spicc|moneda"
m=[r for r in R if re.search(rx,r['text'],re.I)]
print(len(m), [r['n'] for r in m])
for r in m:
    t=r['text'].replace('\n',' '); mm=re.search(rx,t,re.I); print(r['n'],'|',t[max(0,mm.start()-50):mm.end()+50])
