exec(open('tmp/chk.py',encoding='utf-8').read())
def around(i,rx,w=130):
    r=N[i]; t=r['text'].replace('\n',' ')
    m=re.search(rx,t,re.I)
    print(i,r['date'],'|',t[max(0,m.start()-w):m.end()+w] if m else 'NO MATCH['+rx+']: '+t[:260])
for i,rx in [('N188','bankrupt|delete|save|-\\$?100|below'),('P957','loan|2000|2,000'),('N945','15|loan'),('N1022','loan|circle|loop'),('N235','rename|name|fee'),('N730','100|99|discount'),('P460','99|discount|9\\.9'),('N684','50|km|30'),('N1086','8 boxes|8|pickup|box'),('P65','potato|four|old'),('P243','potato'),('N293','マッチ|ポンプ'),('P827','skate'),('P123','7|minute'),('N338','25|minute'),('N569','30 min|30')]:
    around(i,rx)
