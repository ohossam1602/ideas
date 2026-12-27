import json,re,sys
r=[json.loads(l) for l in open('/home/claude/gmwork/games/103-firewatch/_work/reviews/raw.jsonl')]
P={
'atmosphere':r'atmosph|атмосф|氛围|氣氛|气氛|atmosf|ambian|ambient|雰囲気|immers|погруж|代入|sumerg|imers|klimat',
'tension':r'tension|tense|suspens|suspense|саспенс|напряж|紧张|懸疑|悬疑|paranoi|паранои|creepy|scary|scared|spann|tensión|suspenso|gerilim|惊悚|恐怖',
'themes (escape, lonely, guilt)':r'escap|run(ning)? away|ran away|lonel|solitud|solid[aã]o|soledad|einsam|fuir|fuite|huir|fug[ai]|одиноч|сбежа|убежа|побег|бегств|逃避|逃离|孤独|孤獨|guilt|вин[аы]\b|kaç(ış|mak)|yalnız|samotn|uciecz|flee|flucht',
'opening':r'prolog|opening|intro\b|introduc|beginning|first (5|10|15|ten|five|few) minutes|пролог|вступлен|предыстор|начал[оае]|开头|开场|序章|開頭|anfang|début|comienzo|principio|początk',
'map, compass':r'\bmap|compass|карт[аыуе]\b|картой|компас|地图|地圖|指南针|指南針|mapa|brújula|bússola|boussole|\bcarte\b|\bkarte\b|kompass|harita|pusula|迷路|навига|navigat',
'humour':r'humou?r|funny|hilarious|joke|witty|\bpun(s)?\b|banter|юмор|шут|幽默|笑话|搞笑|humor|drôle|lustig|witzig|divertid|gracios',
'additions (tour, free roam)':r'free.?roam|audio.?tour|commentary|自由行|自由漫步|原声之旅|свободн\w+ (прогул|режим|игр|блужд)|комментари\w+ разраб|modo libre|modo livre|开发者评论|comentarios de los desarrolladores',
'flirting':r'flirt|флирт|调情|暧昧|曖昧|撩|出轨|affair\b|cheat(ing|s)? on|infidel|渣男',
'length, price':r'\bshort|too long|length|price|\$ ?\d|\d ?\$|€|expensive|full price|refund|corto|curto|court|kurz|krótk|корот|цен[аыу]\b|дорог|рублей|скидк|流程短|太短|短小|价格|打折|原价|退款|kısa|precio|preço|prix|preis',
'ending':r'\bend(ing|ings|ed|s)?\b|финал|концовк|结局|結局|结尾|\bfin(al|ale)?\b|ende\b|zakończ|climax',
'animals missing word':r'wildlife|animals|животн|动物|動物|animales|animais|animaux|\btiere\b|zwierz',
'back and forth':r'back.?and.?forth|backtrack|来回|跑来跑去|туда.?сюда|туда.?обратно|hin und her|回头路|ida y vuelta|折返',
'walking simulator':r'walking.?sim|симулятор\w* ?ходьб|ходилк|бродилк|步行模拟|走路模拟|步行模擬|simulador de camin|simulador de andar|yürüme sim|simulateur de marche|laufsim',
'photos':r'photo|camera|фото|照片|相机|相機|foto|拍照',
}
def c(p,k): return sum(1 for x in r if x['kind'][0]==k and re.search(p,x['text'],re.I))
if len(sys.argv)<2:
    for k,p in P.items(): print(k,'bad',c(p,'n'),'good',c(p,'p'))
