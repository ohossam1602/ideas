import json,re
R={}
for l in open('D:/Omar Games/games/013-bakery-simulator/_work/reviews/raw.jsonl',encoding='utf-8'):
    d=json.loads(l); R[d['n']]=d
P=[d for d in R.values() if d['kind']=='positive']; N=[d for d in R.values() if d['kind']=='negative']
def c(name,pat,grp=None):
    rx=re.compile(pat,re.I)
    p=[d['n'] for d in P if rx.search(d['text'])]; n=[d['n'] for d in N if rx.search(d['text'])]
    print(name,'good',len(p),'bad',len(n), 'all', len(p)+len(n))
    return p,n
c('music', r'\bmusic|soundtrack|ost\b|musik|musique|música|musica|müzik|muzyk|музык|音乐|音樂|音楽|BGM|음악')
c('calm', r'relax|\bcalm|co[sz]y|chill|sooth|therap|entspann|gemütlich|ruhig|détente|relaxant|reposant|relaj|tranquil|rilass|relaxante|rahatlat|sakin|huzur|odpręż|relaks|расслаб|спокой|уют|медитат|治愈|治癒|解压|解壓|放松|放鬆|休闲|悠闲|癒|リラックス|まったり|のんびり|힐링|편안')
p,n=c('bagel/pretzel', r'bagel|pretzel|brezel|bretzel|simit|贝果|貝果|椒盐卷饼|扭结|ベーグル|プレッツェル|베이글|프레첼|бублик|крендел|бейгл|precel|bajgl')
p2,n2=c('bagel/pretzel machine', r'(bagel|pretzel|brezel|bretzel|贝果|椒盐|卷饼|扭结|ベーグル|プレッツェル|베이글|프레첼|бублик|крендел|precel|bajgl|simit).{0,80}(machine|maschine|机器|機械|マシン|기계|машин|автомат|makine|maszyn|máquina|macchina|automat)|(machine|maschine|机器|機械|マシン|기계|машин|автомат|makine|maszyn|máquina|macchina|automat).{0,80}(bagel|pretzel|brezel|bretzel|贝果|椒盐|扭结|ベーグル|プレッツェル|베이글|프레첼|бублик|крендел|precel|bajgl|simit)')
print(p2)
c('two players', r'co-?op|multiplayer|multi-?joueur|mehrspieler|two players|with (a )?friend|联机|聯機|多人|協力|マルチ|멀티|кооп|мультиплеер|по сети|çok oyunculu|multijugador|multigiocatore|wieloosob|couch')
c('House Flipper', r'house ?flipper|房产达人|房屋清道夫|装修模拟')
c('cooking sim', r'cooking ?sim|cooking simulator|chef simulator|烹饪模拟|料理模拟|炸厨房|cooking 시뮬|クッキングシミュ')
c('GTA', r'\bGTA\b|侠盗')
c('gas station', r'gas ?station|加油站|tankstelle|ガソリン|주유소|заправк|benzin')
c('translation', r'translat|übersetz|tradu|çeviri|перевод|翻译|翻譯|機翻|机翻|翻訳|번역|tłumacz')
c('price/sale', r'\bsale|discount|price|worth|打折|折扣|史低|价格|价钱|元|セール|値段|価格|할인|가격|세일|скидк|распродаж|цена|руб|indirim|fiyat|TL\b|angebot|preis|rabatt|promo|solde|prix|oferta|precio|sconto|prezzo|cena|przecen|zł|€|\$|desconto|preço')
