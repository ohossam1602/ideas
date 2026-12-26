import json,re
R=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
def usable(r): return len(re.findall(r'\w+',r['text']))>1 or len(r['text'])>6
P=[r for r in R if r['kind']=='positive']; N=[r for r in R if r['kind']=='negative']
pats={
 'calm(P)':(P,r'relax|calm|zen\b|therap|peace|chill|de-?stress|stress.?reli|soothing|meditat|entspann|beruhig|d[eé]tent|relaks|odpr[eę][żz]|расслаб|успока|спокой|リラックス|癒|放松|解压|relaja|tranquil|avslapp|rustgevend|ontspan|rahatla|dinlen'),
 'keyboard(N)':(N,r'keyboard|mouse|\bkb\b|\bm&k\b|\bmnk\b|wasd|tastatur|\bmaus\b|clavier|souris|klawiatur|mysz|мыш|клавиат|键盘|鼠标|キーボード|マウス|toetsenbord|teclado'),
 'engine(N)':(N,r'engine|overload|over.?heat|throttle|\bbog|\brpm\b|motor|moteur|silnik|двигат|мотор|发动机|引擎|エンジン'),
 'price(N)':(N,r'\$\s?\d|\bprice|expensive|not worth|overpriced|€|£|\bpreis|teuer|prix|cher\b|cena|drog|цен|дорог|价格|太贵|値段'),
 'cutgrass(N)':(N,r'cut grass|mowed grass|mown|hair|stubble|looks? (bad|ugly|terrible|awful)|uncut|ugly|hässlich|schnitt'),
 'same(N)':(N,r'repetit|same (lawn|map|yard|job|garden|level|thing|few)|boring|samey|monoton|langweilig|ennuy|répét|nud|скуч|однообраз|无聊|重复|飽き|aburrid|repetitiv'),
 'wheel(N)':(N,r'wheel|logitech|g29|g920|g923|lenkrad|volant|руль|方向盘|kierownic'),
 'bugs(N)':(N,r'\bbug|glitch|crash|freez|broken|black screen|no mow|not cut|won.?t cut|fehler|absturz|plant|вылет|баг|闪退|バグ'),
 'sick(N)':(N,r'motion sick|nause|dizzy|headache|vomit|übel|mal de|тошн|晕|酔'),
 'save(N)':(N,r'\bsav(e|ing|ed)\b|speicher|sauvegard|zapis|сохран|存档|セーブ'),
 'eco(N)':(N,r'\beco\b|electric|\bev\b|battery|elektro|электр|电动'),
}
for k,(S,p) in pats.items():
    m=[r for r in S if re.search(p,r['text'],re.I)]
    print(k,len(m),'of',len(S), 'usable', sum(1 for r in S if usable(r)))
