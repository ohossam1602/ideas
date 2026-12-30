import json,re,sys
B='/home/user/gmwork/games/081-it-takes-two/_work/reviews/raw.jsonl'
rows=[r for r in (json.loads(l) for l in open(B,encoding='utf-8')) if r.get('n')]
P={
'hakim':r"hakim|хаким|хакім|哈金|ハキム|하킴|\bbooks?\b|книг|книж|破书|这本书|那本书|破書|的书\b|\blibro\b|\blivro\b|\bbuch\b|kitap|kitab|\blivre\b|książ|本のキャラ|喋る本|烂书|神书|魔法书|恋爱书",
'friendpass':r"friend.?s?.? ?pass|好友通行|フレンドパス|フレンズパス|pase de amigo|passe (de|para) amigo|freundes-?pass|версі. для друга|верси. для друга|френд ?пас|для друзей|pass'?i",
'laugh':r"laugh|funny|humou?r|hilari|смешн|юмор|гумор|хохот|搞笑|好笑|哈哈|大笑|幽默|risas?\b|risada|engraçad|gracios|divertid|lustig|witzig|\brire\b|rigol|drôle|gülme|kahkaha|komik|śmie|웃|유머|笑い|笑え|smiyat|сміш",
'music':r"music|soundtrack|\bOST\b|музык|музик|саундтр|音乐|音樂|配乐|配樂|BGM|\bsound|música|trilha sonora|banda sonora|musique|bande.son|musik|müzik|音楽|サウンド|음악|사운드|muzyk|звук",
}
for k,p in P.items():
    r=re.compile(p,re.I)
    for K in 'NP':
        L=[x for x in rows if x['n'][0]==K and r.search(x['text'])]
        print(k,K,len(L))
        if k=='hakim' and len(sys.argv)>1 and K==sys.argv[1]:
            for x in L:
                t=re.sub(r'\s+',' ',x['text']); m=r.search(t); print('  ',x['n'],t[max(0,m.start()-50):m.end()+60])
