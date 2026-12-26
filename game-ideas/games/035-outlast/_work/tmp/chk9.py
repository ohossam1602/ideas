import json,re
R=[json.loads(l) for l in open('raw.jsonl',encoding='utf-8') if l.strip()]
N=[r for r in R if r['kind']=='negative' and r.get('text') and r['date']<'2017-04-01']
print('neg before 2017-04:',len(N))
rx=re.compile(r"(\b[2-8](-[3-9])? ?(hours?|hrs|h\b|stunden|horas|часа|часов|ч\.|godzin|saat|小时|時間))|short|curt[oa]|cort[oa]|kurz|коротк|krótk|kısa|短|20 ?(\$|dollar|euro|€|bucks)|\$ ?20|full price|price|waste of money|not worth",re.I)
for r in N:
    m=rx.search(r['text'])
    if m:
        s=max(0,m.start()-60); print(r['n'],r['date'],r['text'][s:m.end()+60].replace(chr(10),' '))
