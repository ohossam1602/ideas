import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
rows=[json.loads(l) for l in open('D:/Omar Games/games/004-house-flipper/_work/reviews/raw.jsonl',encoding='utf-8')]
topic=sys.argv[1]; show=int(sys.argv[2])
P={
'lastdirt':r"last\b[^.!?\n]{0,30}(dirt|stain|spot|speck|bit|piece|smudge|cobweb|trash|percent|%)|(dirt|stain|spot|speck|cobweb|trash)[^.!?\n]{0,40}(missing|hard to (find|see|spot)|can'?t (find|see)|couldn'?t find|nowhere)|pixel.?hunt|(find|finding|search\w*|look\w*)[^.!?\n]{0,40}(last|remaining|missing)[^.!?\n]{0,30}(dirt|stain|spot|trash|%|percent)|\b9[5-9] ?%|\b1 ?%|one percent|последн[^.!?\n]{0,30}(пятн|гряз|процент|мусор)|最后[^。！？]{0,15}(污|垃圾|%|灰)|마지막[^.!?\n]{0,15}(먼지|얼룩|쓰레기|%)|letzte[^.!?\n]{0,30}(Fleck|Dreck|Schmutz|Müll|Prozent)|ostatni[^.!?\n]{0,30}(plam|brud|śmie|procent)|dernière[^.!?\n]{0,30}(tache|saleté)|última[^.!?\n]{0,30}(mancha|suciedad|basura)",
'sick':r"motion.?sick|nause|dizz|seasick|sea sick|queasy|vomit|throw up|晕|头晕|укач|тошн|멀미|kinetos|mareo|mare[ao]|enjoo|enjôo|nausé|übel|schwindel|mdło|chorob[ay] lokomoc|mide bulan|başım dön",
'lost':r"lost (all )?(my )?(progress|save|hours|game|house|everything)|(save|saves|savegame|save file|progress)[^.!?\n]{0,40}(lost|gone|delet|wip|reset|corrupt|disappear|erased)|(reset|wiped|deleted|erased|corrupted)[^.!?\n]{0,30}(save|progress|house|office|game)|存档|сохран|сейв|세이브|저장|zapis|Speicherst|sauvegard|partida guardada|save[s]? (are |is )?(gone|lost)",
'perf':r"\bfps\b|frame ?rate|framerate|lagg?(y|ing|s)?\b|stutter|optimi[sz]|performance|slideshow|卡顿|掉帧|优化|тормоз|лаг|프레임|렉|wydajn|ruckel",
'dlc':r"\bdlcs?\b",
'empty':r"lonely|empty (world|street|neighbou?rhood)|no (people|npcs?|one (else|around))|nobody (around|else|lives)|npcs?\b|neighbou?rs?\b.{0,30}(missing|none|no )",
}[topic]
pat=re.compile(P,re.I)
for kind in ('negative','positive'):
    hits=[r for r in rows if r['kind']==kind and pat.search(r['text'])]
    print(kind,len(hits),'of',sum(1 for r in rows if r['kind']==kind))
    for r in hits[:show]:
        t=' '.join(r['text'].split()); m=pat.search(t); s=m.start() if m else 0
        print(f"  {r['n']} {t[max(0,s-70):s+110]}")
