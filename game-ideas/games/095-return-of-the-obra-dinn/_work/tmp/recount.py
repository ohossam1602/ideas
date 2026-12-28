import re,json
raw=[json.loads(l) for l in open('/home/user/gmwork/games/095-return-of-the-obra-dinn/_work/reviews/raw.jsonl',encoding='utf-8')]
print(len(raw),sum(1 for r in raw if (r['text'] or '').strip() and (r['n'] or '?')[0]=='N'),sum(1 for r in raw if (r['text'] or '').strip() and (r['n'] or '?')[0]=='P'))
X={'maker':r'one (man|person|guy|dude)|solo dev|single.?hand|一个人|一人|Lucas Pope|卢卡斯|один человек|1인',
'book':r'book|journal|logbook|日志|手记|журнал','bookb':r'\bbook\b|\bjournal\b|logbook|日志|手记|журнал','detail':r'detail|细节|細節|детал',
'detail+':r'detail|细节|細節|детал|détail|detal|dettagl|디테일|ディテール|細部|detay',
'back':r'revers(e|ed) (order|chrono)|backwards|non.?linear|out of order|倒叙','back+':r'revers(e|ed)|backwards?|non.?linear|out of order|倒叙|倒敘|rückwärts|обратном порядке|envers',
'tut':r'tutorial|教程|引导|обучени','tut+':r'tutorial|tutoriel|教程|引导|引導|обучени|туториал|튜토리얼|チュートリアル',
'price2':r'\bprice|pricey|expensive|overpriced|\$ ?\d|\d ?(\$|€|£|dollars|euros|usd|gbp)\b|\d ?[€£$]|on sale\b|\bdiscount|价格|價格|原价|原價|打折|史低|折扣|特价|(?<![а-яё])цен[аыуеойм]\w{0,2}\b(?!т)|скидк|распродаж|\bprix\b|\bpreis|\bprecio|\bpreço|가격|세일|할인|\bfiyat|\bcenę\b|\bceny\b|\bprezzo|値段|セール|価格|\bsaldi\b|\bpromoç'}
for k,p in X.items():
    for fl,nm in ((re.I|re.S,'I'),(re.S,'-')):
        c=re.compile(p,fl);print(k,nm,sum(1 for r in raw if (r['n'] or '?')[0]=='N' and c.search((r['text'] or ''))),sum(1 for r in raw if (r['n'] or '?')[0]=='P' and c.search((r['text'] or ''))))
