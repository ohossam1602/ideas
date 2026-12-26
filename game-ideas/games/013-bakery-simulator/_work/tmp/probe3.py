import json,re
R={}
for l in open('../reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); R[d['n']]=d
rx=re.compile(r'rest|proof|prov|ferment|rise|rising|ruhe|gehen lassen|gäre|reposer|repos|lever|расстойк|подход|отдых|发酵|發酵|醒|寝か|寝かし|発酵|休ま|발효|휴지|wyrast|fermentac|leudar|reposo|mayalan|dinlendir|lievit',re.I)
for k in ['N180','N289','P8','P127','P134','P217','P520','P1074','P86']:
    t=' '.join(R[k]['text'].split())
    ms=list(rx.finditer(t))
    print(k,R[k]['language'],'::',' || '.join(t[max(0,m.start()-100):m.start()+100] for m in ms[:2]) or ('NO HIT '+t[:200]))
