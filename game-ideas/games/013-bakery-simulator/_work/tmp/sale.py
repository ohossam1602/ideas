import json,re,sys
R=[json.loads(l) for l in open('D:/Omar Games/games/013-bakery-simulator/_work/reviews/raw.jsonl',encoding='utf-8')]
G=[d for d in R if str(d['n']).startswith('P')]
narrow=re.compile(r'\bsale|discount|\bdeal\b|cheap|bargain|on offer|\bpromo|[0-9]{2} ?% ?off|'
 r'angebot|\brabatt|reduziert|billig|g\u00fcnstig|solde|r\u00e9duction|pas cher|oferta|rebaja|descuento|barato|promo\u00e7\u00e3o|promo\u00e7ao|promocao|desconto|sconto|saldi|in saldo|offerta|'
 r'\u0441\u043a\u0438\u0434|\u0440\u0430\u0441\u043f\u0440\u043e\u0434\u0430\u0436|\u0430\u043a\u0446\u0438|\u0434\u0435\u0448[\u0435\u0451]\u0432|\u0437\u0430 \u043a\u043e\u043f\u0435\u0439|\u0445\u0430\u043b\u044f\u0432|promocj|przecen|wyprzeda|tanio|\btani[ae]\b|indirim|ucuz|'
 r'\u6253\u6298|\u6298\u6263|\u53f2\u4f4e|\u7279\u4ef7|\u7279\u50f9|\u4fc3\u9500|\u4f18\u60e0|\u512a\u60e0|\u4fbf\u5b9c|\u767d\u83dc|\u9aa8\u6298|\u30bb\u30fc\u30eb|\u5272\u5f15|\uc138\uc77c|\ud560\uc778|\uc800\ub834|\uc2f8\uac8c|\u0e25\u0e14\u0e23\u0e32\u0e04\u0e32|\u0e40\u0e0b\u0e25',re.I)
wide=re.compile(narrow.pattern+r'|[$\u20ac\u00a3\u00a5\u20bd] ?[0-9]|[0-9][0-9.,]* ?([$\u20ac\u00a3\u00a5\u20bd]|\u5143|\u5757|\u584a|\u20a9|\uc6d0|\u5186|\u0440\u0443\u0431|\bz[\u0142l]\b|\btl\b|lira|usd|eur|dollar|buck|euro|pound|reais|peso)|\bfree\b|\u0431\u0435\u0441\u043f\u043b\u0430\u0442|\u0440\u0443\u0431|\bprice|\u4ef7\u683c|\u50f9\u683c|\u4ef7\u94b1|preis|\bprix|precio|pre\u00e7o|prezzo|\u0446\u0435\u043d|cena|fiyat|\u5024\u6bb5|\uac00\uaca9|\u0e23\u0e32\u0e04\u0e32',re.I)
a=[d for d in G if narrow.search(d['text'])]
b=[d for d in G if not narrow.search(d['text']) and wide.search(d['text'])]
print('narrow',len(a),'wide-only',len(b))
if len(sys.argv)>1:
    s=int(sys.argv[1]); e=int(sys.argv[2])
    for d in b[s:e]:
        t=' '.join(d['text'].split()); m=wide.search(t); print(d['n'], t[max(0,m.start()-45):m.end()+45])
