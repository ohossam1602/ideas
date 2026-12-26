exec(open('tmp/kwc.py',encoding='utf-8').read())
def count(label,pat):
    p=re.compile(pat,re.I)
    for kind in ('negative','positive'):
        h=[r['n'] for r in rows if r['kind']==kind and p.search(r['text'])]
        print(label,kind,len(h),h)
count('break', r'\bbreak|\bbroke|broken|kaputt|geht[^.]{0,30}(kaputt|defekt)|reparier|repair|слома|ломает|ломают|чинить|почин|casse\b|cassé|rompe|rompen|quebra|zepsu|psuje|napraw|故障|坏|维修|修理|壊れ|修理|고장')
count('price', r'\$|€|£|\bprice|dollar|euro|expensive|teuer|preis|wert\b|дорог|цен[аыу]|стоит|cher\b|prix|caro\b|precio|preço|cena|drog|贵|价|値段|価格|가격|pahalı|fiyat')
