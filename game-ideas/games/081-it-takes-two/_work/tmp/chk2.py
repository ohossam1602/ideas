import json,re
rows=[]
for l in open('/home/user/gmwork/games/081-it-takes-two/_work/reviews/raw.jsonl',encoding='utf-8'):
    r=json.loads(l); rows.append((r['n'],re.sub(r'\s+',' ',r['text'])))
P={
'elephant':r"elephant|cutie|大象|小象|象女王|(?<![对印想抽形气景现意迹象棋])象(?![棋征])(?=.{0,6}(公主|玩偶|关|死|的|那|被|啊|呜))|слон|elefan|éléphant|코끼리|ゾウ|象さん|\bfil(i|in|e|in|ler|ciğ\w*)?\b|słoni|słoń|słonik|小可爱|heffalump|voi\b",
'hakim_book':r"hakim|хаким|哈金|하킴|ハキム|\bbook\b|книг|那本书|这本书|livro|libro|livre|buch|kitap|kitab|책",
'friendpass':r"friend'?s?.{0,2} ?pass|好友通行证|朋友通行证|friendpass|friends pass|пасс|passe? (de )?(amigo|ami)|pase de|프렌즈? ?패스|フレンズ?パス",
'flash':r"epilep|эпилеп|癫痫|光敏|migraine|мигрен|motion sick|晕3d|3d眩|kaleidosc|калейдоск|万花筒|flashing|strobe|photosens|мигающ|укачив|mareo|nausea|спайдер|arachno|арахно|蜘蛛|spider|пауко",
'pixardisney':r"pixar|disney|пиксар|дисне|皮克斯|迪士尼|픽사|디즈니|ピクサー|ディズニー",
'laugh':r"laugh|funny|fun(ny)? moment|hilarious|humou?r|смеш|юмор|смея|笑|搞笑|幽默|divertid|risad|witzig|lustig|humor|웃|재밌|komik|gülm|drôle|rire",
'music':r"music|sound|музык|саунд|звук|音乐|配乐|bgm|música|musik|musique|음악|音楽|müzik|muzyk|ost\b",
'ban':r"\bban(ned|ning|s)?\b|забан|\bбан\b|封号|被封|封禁|banear|banid|gesperrt|банят",
'size':r"\d\d ?(gb|гб|gig|г\b|g\b)",
}
for k,p in P.items():
    rx=re.compile(p,re.I)
    n=[a for a,t in rows if str(a)[:1]=='N' and rx.search(t)]; q=[a for a,t in rows if str(a)[:1]=='P' and rx.search(t)]
    print(k,'neg',len(n),'pos',len(q))
    if k in('flash','ban','size'): print('  N',' '.join(n)); 
    if k in('flash',): print('  P',' '.join(q))
