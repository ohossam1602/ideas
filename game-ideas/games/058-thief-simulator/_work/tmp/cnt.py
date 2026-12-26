import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
pos=[r for r in rows if r['n'].startswith('P')]
neg=[r for r in rows if r['n'].startswith('N')]
def cnt(rs,pat):
    p=re.compile(pat,re.I); return sum(1 for r in rs if p.search(r['text']))
print('pos',len(pos),'neg',len(neg))
print('neg dizzy', cnt(neg,r'dizz|nause|motion sick|sickness|headache|vomit|晕|眩|тошн|укачив|mareo|başım dön|mide bulan|übel|schwindel|mal au cœur|enjoo|tontura|어지|멀미|酔'))
print('neg price', cnt(neg,r'price|expensive|not worth|overpriced|€|\$|\beur\b|\busd\b|money\'s worth|価|価格|价格|价钱|原价|不值|太贵|цен|дорог|руб|pahalı|fiyat|değmez|para|preis|teuer|precio|caro|prix|cher|cena|drogie|가격|비싸'))
print('pos tension', cnt(pos,r'tension|tense|adrenal|thrill|nervous|heart|scar|stress|excit|紧张|刺激|心跳|напряж|адреналин|волни|gerilim|heyecan|spannung|adrenalin|nervenkitzel|tensión|emoción|adrénaline|napięc|emocj|긴장|スリル|緊張'))
print('pos value', cnt(pos,r'sale|discount|worth|cheap|price|打折|特价|便宜|值|скидк|деньг|indirim|fiyat|Angebot|preis|oferta|rebaja|solde|promo|przecen|wyprzeda|할인|セール'))
