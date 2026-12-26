import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
pos=[r for r in rows if r['n'].startswith('P')]
neg=[r for r in rows if r['n'].startswith('N')]
def cnt(rs,pat):
    p=re.compile(pat,re.I); return sum(1 for r in rs if p.search(r['text']))
t=r"tens(e|ion)|adrenal|thrill|nervous|nerve|heart (rate|beat|racing|pound|attack)|my heart|scar(y|ed|ing)|stress|excit|intense|suspense|panic|anxi|sweat|on edge|paranoi|rush of|heart in|紧张|刺激|心跳|惊险|紧迫|害怕|胆战|напряж|адреналин|волнен|страх|мандраж|стрёмно|стремно|очко|нервы|gerilim|heyecan|gergin|korku|stres|adrenalin|spannung|spannend|nervenkitzel|aufreg|tensi|emoci|nervios|adrenalina|adrénaline|stressant|peur|napięc|stres|emocj|adrenalin|긴장|스릴|쫄|スリル|緊張|ドキドキ|ハラハラ|hồi hộp|kích thích|ตื่นเต้น"
print('pos tension broad', cnt(pos,t))
pr=r"price|overpriced|not worth|expensive|full price|too much money|cost(s)? |价格|价钱|原价|不值|太贵|贵了|定价|cena|цен[аыу]|ценник|дорог|не стоит сво|fiyat|pahalı|preis|teuer|precio|caro|prix|cher |preço|caro|가격|비싸|値段|価格|高すぎ"
print('neg price tight', cnt(neg,pr))
bur=r"thief|burglar|steal|rob|stealing|heist|小偷|偷|вор|краж|воров|hırsız|soy|dieb|klauen|stehlen|einbruch|ladr|robar|voleur|cambriol|złodzi|kra(ść|dzież)|도둑|훔|泥棒|盗"
print('pos burglar-kw (upper bound)', cnt(pos,bur))
