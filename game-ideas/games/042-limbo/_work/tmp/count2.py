import json,re
R=[json.loads(l) for l in open(r'D:/Omar Games/games/042-limbo/_work/reviews/raw.jsonl',encoding='utf-8')]
R=[d for d in R if d.get('text') and len(re.sub(r'\W','',d['text']))>0]
neg=[d for d in R if d['kind']=='negative']; pos=[d for d in R if d['kind']=='positive']
timing=re.compile(r'timing|precis|frame[- ]perfect|split[- ]second|milli?second|reflex|reaction|时机|极限|精准|毫秒|反应|手速|操作难|тайминг|точност|миллисекунд|реакц|секунд|zamanlama|refleks|타이밍|タイミング|反射|timming|sincron|exatid|cronometr',re.I)
price=re.compile(r'\bshort\b|too short|price|expensive|overpriced|not worth|worth the money|\$\s?\d|\d+\s?(dollar|usd|€|euro)|on sale|wait for a sale|短|贵|价格|便宜|打折|不值|коротк|дорог|цен[ауые]|скидк|kısa|pahalı|fiyat|indirim|corto|caro|precio|curto|preço|짧|비싸|短い|高い|値段',re.I)
def share(S,pat,y0,y1):
    s=[d for d in S if y0<=d['date'][:4]<=y1]
    h=[d for d in s if pat.search(d['text'])]
    return len(h),len(s), (100*len(h)/len(s) if s else 0)
for a,b in [('2011','2015'),('2016','2018'),('2019','2020'),('2021','2022'),('2023','2026')]:
    print(a,b,'timing neg %d/%d %.0f%%'%share(neg,timing,a,b),'| price/length neg %d/%d %.0f%%'%share(neg,price,a,b))
import collections
print(collections.Counter(d['date'][:4] for d in neg))
