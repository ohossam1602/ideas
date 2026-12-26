exec(open('tmp/chk.py',encoding='utf-8').read())
rx=r'right.?click|take (the )?(money|change|bill|note|coin)s? back|put (the )?(money|bill|note|coin|change)s? back|undo|geld zurück|rechtsklick|右键|右クリック|отмен|вернуть (сдач|деньг|купюр|монет)|botón derecho|bouton droit|sağ t[ıi]k|clic derecho|pravé'
for r in R:
    if re.search(rx,r['text'],re.I):
        t=r['text'].replace('\n',' '); m=re.search(rx,t,re.I); print(r['n'],'|',t[max(0,m.start()-100):m.end()+80])
