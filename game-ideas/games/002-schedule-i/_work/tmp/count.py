# per complaint: negative reviews containing fitting words (main languages; passing mentions included)
# and the median hours those writers had played when writing
import json,io,re,sys,statistics
sys.stdout.reconfigure(encoding='utf-8')
rows=[json.loads(l) for l in io.open('D:/Omar Games/games/002-schedule-i/_work/reviews/raw.jsonl',encoding='utf-8')]
neg=[r for r in rows if r['kind']=='negative']
pats={
 'repetitive': r'repetiti|\bbor(ing|ed)\b|\bsame (thing|stuff|shit)|over and over|gets? old\b|\bstale\b|monoton|tedious|\bgrind|langweil|eintöni|aburr|repetitiv|ennuy|répétiti|\bchat[oa]\b|enjoativ|repeti|скучн|однообраз|надоед|sıkıc|sıkıl|tekrar|\bnud(a|n\w*)\b|powtarz|单调|无聊|重复|無聊|重複',
 'co-op': r'co-?op\b|multiplayer|multi player|with (my )?friends?|friends? (cannot|can\'t|couldn)|spawning player|syncing|\bhost(s|ing|ed)?\b|\bjoin(ing|ed)?\b|desync|\bkoop\b|mitspiel|multijugador|cooperativ|multijoueur|кооп|мультиплеер|联机|連線',
 'saves': r'\bsav(e|es|ed|ing)\b|save ?file|corrupt|progress (gone|lost|deleted|wiped|reset)|(lost|wiped) (all )?(my |our )?progress|spielstand|partida|sauvegarde|сохранени|kayıt|存档|存檔',
 'nothing left': r'end ?game|late ?game|nothing (else )?(to|left to) (do|buy)|no(thing)? (real )?(content|goal|purpose|point)|lack(s|ing)? (of )?content|not enough content|shallow|no reason to',
 'updates': r'\bupdates?\b',
 'crashes/fps': r'crash|\bfps\b|\blag(s|ging|gy)?\b|stutter|freez|performance|optimi[sz]|memory leak|frame ?rate|abstürz|se cierra|вылет|çök|闪退|卡顿',
 'workers': r'\bworkers?\b|employee|automat|\bhandlers?\b|botanist|chemist|\bpackers?\b|\bcleaners?\b|clipboard|mitarbeiter|empleado|работник|员工|員工',
 'police': r'police|\bcops?\b|no challenge|zero challenge|too easy|no difficulty|\bno risk|no consequence|polizei|polic[ií]a|полиц|\bpolis\b|警察',
 'rival family': r'cartel|benzie|influence|ambush|robb(ed|ing) (my )?dealer|картел|kartel',
 'price': r'\$ ?\d|\d ?\$|\d ?€|€ ?\d|\bprice|overpriced|not worth|money back|refund|too expensive|\bteuer|\bcaro\b|дорог|pahalı|价格|价钱',
 'language': r'\blanguages?\b|translat|localiz|traduc|idioma|sprache|übersetz|на русском|перевод|türkçe|中文|汉化|漢化',
}
print('negative reviews:',len(neg),'median hours',statistics.median(r['hours_then'] for r in neg))
for k,p in pats.items():
    rx=re.compile(p,re.I)
    hit=[r for r in neg if rx.search(r['text'])]
    print(k,len(hit),'median hours',round(statistics.median(r['hours_then'] for r in hit),1))
