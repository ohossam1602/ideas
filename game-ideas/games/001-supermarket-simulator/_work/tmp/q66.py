exec(open('tmp/chk.py',encoding='utf-8').read())
def around(i,rx,w=130):
    t=N[i]['text'].replace('\n',' ')
    m=re.search(rx,t,re.I)
    print(i,'|',t[max(0,m.start()-w):m.end()+w] if m else 'NO MATCH['+rx+']: '+t[:300])
around('P756','light|lamp|fps|lag',150); around('N609','60|fps|low',150); around('N935','dark|light|lamp|暗|灯|темн|свет|ciemn|lumi|karanl|oscur|escur|暗い|어두',120); around('N111','graphic',60); around('P632','cozy',60); around('N768','bought|premade',80)
