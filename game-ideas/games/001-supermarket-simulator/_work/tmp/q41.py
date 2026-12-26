exec(open('tmp/chk.py',encoding='utf-8').read())
def around(i,rx,w=130):
    t=N[i]['text'].replace('\n',' ')
    m=re.search(rx,t,re.I)
    print(i,N[i]['date'],'|',t[max(0,m.start()-w):m.end()+w] if m else 'NO MATCH['+rx+']: '+t[:300])
around('N136','music',160); around('P658','music|радио|музык',160); around('P762','music|müzik|musique|musik|музык',160)
around('N137','sound|volume|audio',140); around('N209','quirky',60); around('P156','money back',60); around('P345','ding|sound|scale|звук|音',150); around('P388','трактор|tractor',80); around('P494','пилик',80); around('N149','recorder|phone',60)
