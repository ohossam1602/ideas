import json,re
rows=[json.loads(l) for l in open('_work/reviews/raw.jsonl',encoding='utf-8')]
neg=[r for r in rows if r['kind']=='negative']
pos=[r for r in rows if r['kind']=='positive' and len((r['text'] or ''))>=3]
full=r'\bbugs?\b|buggy|glitch|crash|freez|fehler|absturz|plant(e|é)|błęd|баг|вылет|bug|闪退|卡死|崩|バグ|버그|hata|donma|dond|çök'
strict=r'\bbug|buggy|glitch|crash|freez|fehler|absturz|błęd|баг|вылет|闪退|卡死|崩|バグ|버그|hata|donma|çök'
F=re.compile(full,re.I);S=re.compile(strict,re.I)
for n,rs in (('bad',neg),('good',pos)):
    print(n,'full',sum(1 for r in rs if F.search(r['text'] or '')),'without planted/donde',sum(1 for r in rs if S.search(r['text'] or '')))
for name,pat in [('price good',r'worth|cheap|price|preis|prix|precio|preço|cena|цен[аеу]|价|價|値段|가격|fiyat|sale|angebot|ár[aá] '),('save',r'\bsav(e|es|ed|ing)\b|autosave|speicher|sauvegard|guard(ar|ado)|partida|zapis|сохран|存档|存檔|セーブ|저장|kayıt|kaydet|save'),('real',r'real (life|aquarium|tank)|in real|irl|own (an )?aquarium|afford|echtes aquarium|vraie vie|vida real|настоящ|现实|現実|현실|gerçek'),('developer',r'\bdevs?\b|developer|entwickler|développeur|desarroll|desenvolv|разраб|开发|開発|개발|geliştirici|dewelop|twórc')]:
    p=re.compile(pat,re.I)
    hit=[r for r in pos if p.search(r['text'] or '')]
    print(name,len(hit))
    for r in hit[:6]:
        m=p.search(r['text']); print('    P'+str(r['n']).lstrip('PN'),r['text'][max(0,m.start()-70):m.end()+70].replace(chr(10),' '))
