import json,re
R={r['n']:r for r in (json.loads(l) for l in open('D:/Omar Games/games/044-madison/_work/reviews/raw.jsonl',encoding='utf-8')) if r['n']}
def c(k,rx): x=re.compile(rx,re.I); return [n for n,r in R.items() if n.startswith(k) and x.search(r['text'])]
print('sick N', len(c('N',r'head ?bob|bobbing|sway|motion sick|dizz|nause|укач|тошн|качает|晕|晕3d|mareo|marea|enjoo|enjôo|멀미|baş ?dön|kafa sall|übel|schwindel|kopfbeweg|chor[ou]b|mdło')))
print('sick P', len(c('P',r'head ?bob|bobbing|sway|motion sick|dizz|nause|укач|тошн|качает|晕|晕3d|mareo|marea|enjoo|enjôo|멀미|baş ?dön|kafa sall|übel|schwindel|kopfbeweg|chor[ou]b|mdło')))
print('price N', len(c('N',r'price|\$|usd|€|\bshort\b|too short|цена|стоит|коротк|价格|太短|가격|precio|corto|preço|curto|fiyat|kısa|preis|kurz|cena|krótk')))
