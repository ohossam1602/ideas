import json,re
R={}
for l in open('../reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); R[d['n']]=d
for k in ['P312','P504','N672','N646','P1314']:
    t=' '.join(R[k]['text'].split())
    ms=[m.start() for m in re.finditer(r'\b(\d{1,2}([.,]5)?)\s*(h|hours?|heures|stunden|時間|小时|часов|часа|saat|godzin)|(\d{1,2})(時間|小时|시간)',t,re.I)]
    print(k,R[k]['hours_then'],'::',' | '.join(t[max(0,s-80):s+80] for s in ms[:3]) or t[:200])
