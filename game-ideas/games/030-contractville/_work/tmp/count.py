import json,re,sys,collections
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in open(sys.argv[1],encoding='utf-8') if l.strip()]
rows=[r for r in rows if re.match(r'[NP]\d+$',r.get('n',''))]
tk=collections.Counter(r['kind'] for r in rows)
print(tk)
for k in ('negative','positive'):
    print(k,collections.Counter(r['language'] for r in rows if r['kind']==k).most_common(24))
K={
'coop':r'co-?op|multi-?player|multijoueur|multijugador|friend|together|\bwife|husband|partner|\bmate(s)?\b|brother|girlfriend|boyfriend|\bzusammen|freund|kumpel|\bpaar|друз|друг(ом|ами|у)\b|кооп|мультиплеер|вдво[её]м|жен(ой|а)\b|муж(ем)?\b|товарищ|подруг|朋友|好友|联机|聯機|一起|多人|基友|老婆|老公|双人|フレンド|友達|友人|マルチ|協力|協⼒|みんなで|一緒|친구|멀티|같이|협동|arkada[sş]|beraber|birlikte|amig[oa]s?\b|juntos|cooperativ|acompañad|copain|\bamis?\b|à deux|a deux|ensemble|coopé|znajom|kumpl|razem|przyjaci|wsp[oó]ln|kamar[aá]d|p[rř][aá]tel|spolu|bar[aá]t|egy[uü]tt|vrienden|samen|vänner|venner|ystäv',
'variety':r'variety|so much to do|lots? to do|many things|so many|different (things|jobs|tasks|types)|all in one|abwechsl|vielf[aä]lt|vielseit|viel zu tun|viele(n)? (m[oö]glich|aufgab)|разнообраз|много (чего|всего|дел|раз)|разные|разных|变化|多样|多樣|丰富|豐富|很多|各种|各種|いろいろ|色々|様々|やること|やれること|다양|çeşit|bir ?çok|bir s[uü]r[uü]|vari(edad|ed|ado|ada|été|é)|muchas cosas|muitas coisas|plein de|beaucoup de|r[oó][zż]norod|du[zż]o rzeczy|wiele|spoust',
'relax':r'relax|calm|chill|cozy|cosy|sooth|peace|unwind|zen\b|addict|hours? (fl|go|pass|just)|time (fl|pass|just|goes|went)|lose track|lost track|entspann|abschalt|s[uü]cht|zeit verg|расслаб|успок|медит|затягив|затягива|залип|время лет|放松|放鬆|解压|解壓|治愈|上头|上頭|沉迷|时间过|リラックス|のんびり|ハマ|はま|時間が|힐링|중독|시간 가|rahatla|dinlen|bağıml[iı]|zaman[iı]n nas|saatler|relaj|adictiv|vici|relaxant|d[eé]tend|addictif|relaksu|odpr[eę][zż]|wci[aą]g|relaxa[cč]|n[aá]vykov',
'build':r'build|\bbuilt\b|from scratch|from the ground|foundation|\bbauen\b|\bbau\b|gebaut|hausbau|строи|постро|стройк|с нуля|фундамент|建造|盖房|蓋房|建房|造房|从零|搭建|建築|建て|家を|基礎|건축|건설|짓|inşa|ev yap|constru|b[aâ]ti|budow|zbudow|stav[eě]|[eé]p[ií]t',
'hf':r'flipper|houseflip|флип+ер|房产达人|房產達人|ハウスフリッ|フリッパ|하우스 ?플리|\bHF ?[12]?\b',
'devs':r'\bdevs?\b|developer|update|patch|entwickler|разраб|обновл|патч|开发|開發|更新|制作组|製作組|開発|アップデート|개발|업데이트|geliştirici|g[uü]ncelle|yapımc|desarroll|actuali|desenvolv|atualiza|d[eé]velopp|mise(s)? [aà] jour|tw[oó]rc|dewelop|aktualiz|v[yý]voj[aá]',
'price':r'price|\$|£|€|worth (it|the|every)|cheap|money'+r'|on sale|\bsale\b|preis|geld wert|euro\b|цен[аеуы]\b|дешев|деш[её]в|рубл|скидк|денег|价格|價格|便宜|打折|值得|元\b|块钱|値段|価格|セール|円\b|安い|가격|세일|할인|fiyat|indirim|paras[iı]n|precio|oferta|barat|pre[cç]o|promo|prix|cen[aeyę]\b|promocj|przecen|\bcena\b|slev',
'openworld':r'open ?world|open map|driv(e|ing)|\bcars?\b|vehicle|offene (welt|map)|\bauto|fahr|открыт(ый|ом|ого|ая) мир|машин|ездит|кататься|开放世界|開放世界|开车|開車|车|車|オープンワールド|運転|오픈 ?월드|운전|차를|a[cç][iı]k d[uü]nya|araba|ara[cç]|s[uü]rme|mundo abierto|mundo aberto|conduc|coche|carro|dirig|monde ouvert|voiture|conduire|otwart(y|ym) [sś]wia|samoch|jazd|je[zź]dz|otev[rř]en',
'furnish':r'furni|decorat|customi[sz]|interior|colou?r|m[oö]bel|einricht|dekor|gestalt|мебел|декор|интерьер|дизайн|кастом|家具|装修|裝修|装饰|裝飾|内装|インテリア|가구|인테리어|꾸미|mobilya|dekoras|decora|mueble|m[oó]ve(is|l)|d[eé]cor|meuble|am[eé]nag|mebl|wystr[oó]|urz[aą]dz|n[aá]bytk|zaři[zž]',
'humour':r'laugh|funny|hilarious|\bfun ?ny|\blol\b|\blmao|giggl|joke|silly|slap|chaos|lach|lustig|witzig|смеш|смея|ржа|угар|прикол|весел|笑|搞笑|好笑|沙雕|面白|웃|재밌|komik|e[gğ]len|g[uü]ld|risa|divert|gracios|risad|engra[cç]|dr[oô]le|rigol|marrant|[sś]miesz|zabawn|vtip',
'recycle':r'recycl|trash|garbage|rubbish|demoli|sledge|destroy|smash|\bclean|m[uü]ll|abri[sß]|aufr[aä]um|putz|мусор|ломать|снос|сносит|убира|уборк|переработ|垃圾|拆|回收|清洁|清理|打扫|ゴミ|リサイクル|解体|掃除|쓰레기|재활용|철거|청소|[cç][oö]p|geri d[oö]n|y[iı]k(ma|ı)|temizl|basura|recicl|demol|limp|lixo|d[eé]chet|poubelle|recyclage|d[eé]mol|nettoy|[sś]mieci|recykl|wyburz|burzen|sprz[aą]t|odpad|úklid|uklí',
'progress':r'progress|from (rags|nothing|the bottom)|start(ed|ing)? (small|out|from|as a|with a)|work (your|my) way|company|business|empire|employ|\bfirma|unternehmen|firmen|aufbau|компани|бизнес|прогресс|развит|公司|发展|發展|會社|会社|성장|회사|şirket|geli[sş]|empresa|progres|entreprise|firm[eęay]\b|rozw[oó]j|post[eę]p',
}
want=sys.argv[2] if len(sys.argv)>2 else ''
for k,p in K.items():
    rx=re.compile(p,re.I)
    c=collections.Counter(r['kind'] for r in rows if rx.search(r['text']))
    print(f"{k:12s} neg {c['negative']:4d} pos {c['positive']:4d}")
