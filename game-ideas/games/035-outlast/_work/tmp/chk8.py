import json,re
R=[json.loads(l) for l in open('raw.jsonl',encoding='utf-8') if l.strip()]
N=[r for r in R if r['kind']=='negative' and r.get('text')]
L=re.compile(r"short|hours|hrs|коротк|час[ао]|kısa|saat|curt|horas|cort[oa]|kurz|stunden|krótk|godzin|太短|很短|小时|短|時間",re.I)
P=re.compile(r"\$ ?\d|\d ?\$|dollar|bucks|full price|price|worth|€|£|\beuro|руб|денег|деньг|цен[аеуы]|fiyat|para\b|preço|reais|precio|preis|złot|\bzł|价|元|块钱|値段|円",re.I)
h=[r for r in N if L.search(r['text']) and P.search(r['text']) and re.search(r"short|коротк|kısa|curt|cort[oa]|kurz|krótk|太短|很短|短|not (that )?long|only (took|lasted)|(4|5|6) ?(hours|hrs|часов|часа)",r['text'],re.I)]
print(len(h),'before 2017-04:',sum(r['date']<'2017-04-01' for r in h))
for r in h: 
    m=re.search(r"short|коротк|kısa|curt|cort[oa]|kurz|krótk|太短|很短|短|not (that )?long|only (took|lasted)|(4|5|6) ?(hours|hrs|часов|часа)",r['text'],re.I); s=max(0,m.start()-70)
    print(r['n'],r['date'],r['text'][s:m.end()+80].replace(chr(10),' '))
