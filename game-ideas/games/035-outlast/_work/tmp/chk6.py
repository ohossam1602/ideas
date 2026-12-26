import json,re
R=[json.loads(l) for l in open('raw.jsonl',encoding='utf-8') if l.strip()]
rx=re.compile(r"look(ing)? (back|behind|over (your|his) shoulder)|turn(ing)? (your|his) head|оглян|обернуться|посмотреть назад|arkana? bak|olhar para tr|mirar atr|hinter (sich|dich) sch|回头|振り返",re.I)
for r in R:
    t=r.get('text','')
    m=rx.search(t)
    if m:
        s=max(0,m.start()-120); print(r['n'],t[s:m.end()+140].replace('\n',' '))
