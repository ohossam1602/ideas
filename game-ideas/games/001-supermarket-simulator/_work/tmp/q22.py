exec(open('tmp/chk.py',encoding='utf-8').read())
def around(i,rx,w=110):
    t=N[i]['text'].replace('\n',' ')
    m=re.search(rx,t,re.I)
    print(i,N[i]['kind'],'|',t[max(0,m.start()-w):m.end()+w] if m else 'NO MATCH['+rx+']: '+t[:240])
for i,rx in [('P774','50|car|drive|fetch'),('P853','bak|麵包|面包'),('N36','more stock'),('N180','incentive'),('P810','管理|stock|品|库|庫'),('N646','1k'),('N779','nothing new'),('N16','worker|operator'),('N334','AFK'),('N329','phone'),('N677','90'),('N888','47'),('N931','carved'),('N832','seven|parts|7'),('N962','Together'),('N221','money'),('N616','AI'),('N198','artist'),('P642','multi'),('N1091','box'),('N655','save|update'),('N427','lanes'),('N388','dizz|drop'),('N285','sick'),('N305','カメラ|視点|camera'),('N415','運命|宿命|fate|悲'),('P505','配達|delivery|courier|デリバリ'),('N1088','textures|same')]:
    around(i,rx)
