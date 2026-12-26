import json,re,sys
S=[json.loads(l) for l in open(r'D:/Omar Games/games/024-slime-rancher/_work/reviews/raw.jsonl',encoding='utf-8')]
rx=re.compile(r"\bprice[ds]?\b|overpric|expensive|\$ ?\d|\d ?\$|\bdollars?\b|\bbucks?\b|€|£|\beuros?\b|\bcost(s|ed)? (me|\$|too|way)|full price|on sale|\bsale\b|cheap|refund|\bpaid\b|worth (it|the (money|price|cost)|buying|\$)|not worth|waste of (my )?money|save your money"
 r"|цен[аыуе]\b|дорого|руб|价格|价钱|原价|打折|折扣|史低|太贵|不值|값|가격|비싸|원\b|값어치|値段|価格|セール|高い|定価|\bcaro\b|precio|preço|\breais\b|R\$|prix|\beuros\b|Preis|teuer|Geld zurück|fiyat|pahalı|\bTL\b|\bcena\b|drogi|zł|złot|cena|peníze|penge|prijs",re.I)
neg=[r for r in S if r['kind']=='negative']
hits=[]
for r in neg:
    ms=list(rx.finditer(r['text']))
    if ms:
        m=ms[0]; t=r['text']
        hits.append((r['n'],t[max(0,m.start()-40):m.start()+50].replace('\n',' '),m.group(0)))
mode=sys.argv[1] if len(sys.argv)>1 else 'count'
print('matched',len(hits),'of',len(neg))
if mode=='list':
    for h in hits: print(h[0],'['+h[2]+']',h[1])

false_hits="N78 N92 N94 N107 N112 N126 N134 N147 N159 N182 N185 N196 N213 N215 N217 N254 N256 N280 N302 N303 N323 N326 N339 N357 N380 N382 N402 N457 N505 N517 N535 N559 N577 N586 N600 N605 N708 N725 N740 N770 N774 N795 N821 N838 N891 N907 N929 N955 N987 N990 N991".split()
refund_only="N24 N54 N101 N102 N157 N230 N273 N347 N375 N470 N602 N669 N681 N684 N720".split()
ids=[h[0] for h in hits]
good=[i for i in ids if i not in false_hits and i not in refund_only]
print('genuine real-price mentions',len(good),'of',len(neg))
print('in first 125', sum(1 for i in good if int(i[1:])<=125))
if mode=='sample':
    import random
    random.seed(7)
    d={h[0]:h for h in hits}
    for i in random.sample(good,20): print(i,'['+d[i][2]+']',d[i][1])
    pr=re.compile(r"\bprice\b|\$ ?\d|\d ?\$|dollar|€|£|価格|价格|가격|цен|руб|zł|TL\b|打折",re.I)
    core=[i for i in good if any(pr.search(R['text']) for R in S if R['n']==i)]
    print('core (price, sum of money or discount word)',len(core),'first125',sum(1 for i in core if int(i[1:])<=125))
if mode=='core':
    pr=re.compile(r"\bprice[ds]?\b|overpric|\$ ?\d|\d ?\$|\bdollars?\b|€|£|価格|价格|가격|цен[аыуе]?\b|руб|zł|\bTL\b|打折|原价|原價|\bbucks?\b|on sale|\bsale\b|\beuros?\b|précio|precio|preço|\bprix\b|\bPreis\b|fiyat|\bcena\b|peníze",re.I)
    T={R['n']:R['text'] for R in S}
    core=[i for i in good if pr.search(T[i])]
    print('core',len(core),'first125',sum(1 for i in core if int(i[1:])<=125))
    for i in core:
        ms=list(pr.finditer(T[i])); m=ms[0]
        print(i, T[i][max(0,m.start()-30):m.start()+40].replace(chr(10),' '))
