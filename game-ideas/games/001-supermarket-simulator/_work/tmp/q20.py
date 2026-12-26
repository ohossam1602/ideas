exec(open('tmp/chk.py',encoding='utf-8').read())
def around(i,rx,w=250):
    t=N[i]['text'].replace('\n',' ')
    hits=list(re.finditer(rx,t,re.I))
    print(i,N[i]['kind'],N[i]['date'],'|',' || '.join(t[max(0,m.start()-w):m.end()+w] for m in hits[:2]) if hits else 'NO MATCH: '+t[:400])
around('N916','31|million|2\\.5|3 m')
around('P490','price|profit',200)
around('P756','x',1) if False else None
around('P974','80')
around('N630','EUPHORIC',100)
around('P998','nothing')
around('N578','x') if 'N578' in N else None
around('P862','text|font|read',100)
