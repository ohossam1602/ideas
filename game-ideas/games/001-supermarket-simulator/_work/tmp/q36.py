exec(open('tmp/chk.py',encoding='utf-8').read())
def around(i,rx,w=130):
    t=N[i]['text'].replace('\n',' ')
    m=re.search(rx,t,re.I)
    print(i,N[i]['language'],N[i]['hours_then'],'|',t[max(0,m.start()-w):m.end()+w] if m else 'NO MATCH['+rx+']: '+t[:300])
around('N258','King of Retail')
around('P143','agréable|plaisant',200)
around('P388','冷|frozen|surgel|congel|frigo|замор|холод',180)
around('P582','lighting',20)
