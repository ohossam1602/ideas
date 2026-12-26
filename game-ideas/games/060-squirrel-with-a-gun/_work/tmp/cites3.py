import json,re
R={}
for l in open('reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); R[r['n']]=(r.get('text','').replace('\n',' '),r.get('hours_total'),r.get('date'),r.get('helpful'))
def show(i,keys,w=100):
    t,h,d,hp=R.get(i,('(missing)',0,'',0))
    m=re.search(keys,t,re.I) if keys else None
    if m: print(i,d,hp,'|',t[max(0,m.start()-w):m.end()+w])
    else: print(i,d,hp,'| NOMATCH |',t[:2*w+60])
for spec in [("N150","desperately beg"),("N397","before you want"),("N501","joke"),("N473","lulls|actively"),("N74","50/50"),("N139","95%"),("N159","see|above|camera"),
 ("N379","update|month"),("P260","update"),("N324","10 out of 10|support"),("N443","nauseat"),("N294","remap"),("P644","5090|优化|帧"),("N303","half"),("P591","collect|shoot"),("P805","explore"),
 ("N301","スキップ|5|五|6"),("N110","blur"),("N421","blur"),("N264","Only Up"),("P110","bullet"),("P937","double"),("P792","stayed"),("P3","Mario"),("N406","takedowns"),("P246","disc"),("P457","euros"),("P646","god"),("P578","copy paste"),("P676","LOVES"),("P841","Einstieg|Shooter|Nervos"),("P392","humor|joke|funny"),("P933","legitimately"),("P34","unstoppable"),("P767","fox"),("P324","dying"),("N228","quality")]:
    show(spec[0],spec[1])
