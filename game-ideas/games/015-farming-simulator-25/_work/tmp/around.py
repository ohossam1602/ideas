import json,re,sys
R={}
for l in open('reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); R[r['n']]=r
checks=[('P445','crash|construct|project'),('P832','Claas|600'),('P663','夕|sunset'),('P272','косм|корова'),('P440','захід|сонц|радіо'),('P43','сеял|грохот|скрип'),('P711','fog|sound|morning'),('P40','радио|станц'),('N958','HOTAS|Stream'),('N669','Lenkrad|Maus|Tastatur'),('N759','Lenkrad|Rad|Feedback'),('N881','PS5|PS 5|controller'),('P26','')]
for c,p in checks:
    r=R[c]; t=' '.join(r['text'].split())
    hits=[m for m in re.finditer(p,t,re.I)] if p else []
    print('=====',c,'helpful',r['helpful'],'hours',r['hours_total'],'len',len(t))
    last=-999
    for m in hits[:4]:
        if m.start()-last<150: continue
        last=m.start()
        print('...',t[max(0,m.start()-90):m.start()+140])
for c in ['P395','N104','N609','N124','N9','P309','P98']:
    r=R[c]; print('##',c,'helpful',r['helpful'],'hours_then',r['hours_then'],'total',r['hours_total'])
