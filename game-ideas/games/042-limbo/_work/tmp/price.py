import json,re,sys,io
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
L=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
rx=re.compile(r'too short|very short|so short|is short\b|short (game|and)|overpriced|not worth|over ?price|price|expensive|worth (the|your) money|\$ ?\d|\d ?\$|€|refund|дорог|коротк|цен[аыеу]\b|стоит своих|太短|很短|价格|贵|不值|zu kurz|sehr kurz|teuer|preis|muy corto|demasiado corto|muito curto|curto demais|precio|preço|caro\b|trop court|très court|cher\b|prix|çok kısa|kısa(?!ca)|pahalı|fiyat|krótk|drog[ia]|cena|짧|비싸|가격|短い|短すぎ|値段',re.I)
for k in ('negative','positive'):
    for a,b in [(2011,2015),(2016,2020),(2021,2026)]:
        S=[r for r in L if r['kind']==k and r['text'].strip() and a<=int(r['date'][:4])<=b]
        H=[r for r in S if rx.search(r['text'])]
        print(k,a,b,len(S),len(H),f'{100*len(H)/len(S):.0f}%')
if len(sys.argv)>1:
    a,b=int(sys.argv[1]),int(sys.argv[2])
    for r in L:
        if r['kind']=='negative' and r['text'].strip() and a<=int(r['date'][:4])<=b:
            t=' '.join(r['text'].split()); m=rx.search(t)
            if m: print(r['n'],t[max(0,m.start()-45):m.end()+45])
