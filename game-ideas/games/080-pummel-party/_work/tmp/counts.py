import json,re,sys
L=[json.loads(l) for l in open('/home/claude/gmwork/games/080-pummel-party/_work/reviews/raw.jsonl')]
T={
'disconnect':r"disconnect|reconnect|rejoin|re-?join|timed? ?out|time out|掉线|断线|閃退|闪退|重连|重連|連線|联机.{0,14}(差|烂|垃圾|不行|问题|圾|辣鸡)|无响应|连不上|进不来|进不去|désync|verbindungsab|rausgeflogen|fliegt|aus dem spiel gefl|se cae|reconect|desconect|переподключ|дисконнект|вернуться обратно|не могут подключ|bağlan|koptu|connection (issue|error|problem)|connect(ivity|ion) issue|can'?t connect|couldn'?t connect|could not connect|konnte.{0,20}verbind",
'bug':r"\bbugs?\b|buggy|bugged|glitch|\bbugué|\bbuggt|verbuggt|bugget|buglu|buglar|баг[иов]|\bбаг\b|bugea|bugead|bugado|버그|バグ|บัค|забагован|zabugowan|zabugovan|bугує",
'controls':r"control|steuerung|操作|手感|управлен|jank|clunk|clonky|kontrol|조작|操控|manett",
'slow':r"\bslow|too long|takes? (so |way )?(too )?long|drag(s|ged) on|waiting (for|time|game)|太长|太长|时间过长|漫长|太慢|很慢|拖沓|又臭又长|太久|太耗时间|долго|ewig|zu lange|muito tempo de espera|downtime|lent[oa]|오래 걸|egregiously long|dauert|过长|很长|longas",
'noplayers':r"no (one|body) plays|dead (game|community)|community is dead|lobbies are dead|no players|few (public )?(lobbies|servers)|find(ing)? (a |an |any )?(online )?(game|lobb|match)|踢|kicked|public lobb|没人|房间.{0,8}(少|踢)|нет.{0,12}(игроков|лобби)|серверов 0|nao tem (ninguem|jogadores)|não tem play|sem jogadores|salas|lobi bul|oda bul",
'comeback':r"catch up|come ?back|snowball|滚雪球|翻盘|翻盤|rubber ?band|if you'?re (doing )?bad|losing players|behind|落后|弱者|逆転|역전|отстающ|quem está perdendo|leading player|winner.{0,40}item|richest",
'luck':r"\brng\b|luck|random(ness)?\b|运气|脸黑|看脸|удач|рандом|лаки|glück|zufall|suerte|azar|sorte\b|şans|chance\b|hasard|운빨|운게|運ゲ|пофорт",
'repet':r"repetiti|repeat|same (mini|game|thing)|get(s|ting)? (old|boring|stale)|重复|腻|膩|надоед|приеда|повтор|redondan|enjoa|monoton|sıkıl|sıkıcı|bored",
'whois':r"colou?r ?blind|daltoni|who is who|who'?s who|see (your|my|the) (own )?(character|player)|which character|where (you|i) am|track of your|找不到自己|找自己|看不到人物|IDs over|names? (over|above)|tell (who|where)|find.{0,12}(yourself|your character)|标示|指示器|игрока.{0,20}сливается|구분|farbenblind|unterscheid|diferenc",
'sound':r"\bsounds?\b|sound ?effect|music|soundtrack|audio|\bton\b|音效|音乐|musik|звук|музык|sonido|som\b|música|müzik|bruitage|음악",
'random_maps':r"random(ized|isation|ization|ly)? (map|generat|layout)|same (map|maze|path|pattern|layout|circuit)|every (circuit|map)|memori[sz]e|auswendig|zufall zu gener|never change|patterns|aleatoriedad|aprende los",
'friends_need':r"need friends|(if|when) you (don'?t )?have (no )?(any )?friends|no friends|without friends|没有?朋友|нет друзей|si no ten[eé]s amigos|não tem amigos|keine freunde|arkadaşınız yok",
'friendship':r"friendship|friends? (any ?more|left)|lost? (my |all |your )?.{0,10}friends|lose.{0,20}friends|友尽|友盡|友情|绝交|потеря[лт].{0,15}друз|друзей не|без друзей|потерянных друзей|amistad|amizade|freundschaft|arkadaşlık|dostlu|우정|przyjaź|friends? hate|hate (my|your) friends|destroy",
'mariop':r"mario.{0,3}part|m[@*a]\S{0,4}o p\S{0,3}y|马里奥派对|马趴|马派|マリオパ|マリパ|마리오|марио|mario",
'workshop':r"workshop|创意工坊|\bmods?\b|мастерск|workchop|atölye|мод(ы|ов|ами)\b|modding|worshop|community maps|воркшоп|模组|custom (map|game|mini)",
'customize':r"customi[sz]|settings|rule ?set|disable|turn (off|on)|personali|configur|настро|einstell|自定义|设置|ayarla|deselect|toggle",
'bots':r"\bbots?\b|\bais?\b|bot jack|机器人|人机|电脑|\bки\b|\bии\b|\bki\b|\bia\b|ботами|боты|yapay zek|인공|\bcpu\b",
'laugh':r"laugh|lach|笑|смея|риса|risa|ржа|kahkaha|rire|hilari|funny|gülm|лол|웃",
'minig_good':r"(mini-?games?|minispiele|minijuegos|mini-?jeux).{0,40}(fun|great|good|awesome|blast|amazing|diverse|vari|toll|lustig|divertid|diversos|géniaux|gut)|(fun|great|good|variety of|diverse|unique).{0,20}mini-?games|小游戏.{0,14}(多|好玩|有意思|有趣)|много.{0,20}мини-?игр|разнообраз.{0,20}мини",
'price':r"price|worth (the|it|\$)|overpriced|expensive|\bsale\b|preis|цен[аыу]|скидк|precio|promoç|价格|打折|indirim|fiyat|teuer",
'nausea':r"dizzy|nause|headache|kopfschmerz|3d ?晕|晕|motion sick|мутит|укач",
'abandon':r"abandon|no updates?|not (been )?updat|no longer updated|update this game|devs? (don'?t|dont|can'?t).{0,20}(care|bother|fix)|забросил|不更新|没更新|neglect|gave up on|given up|бросил",
'targeted':r"target|team(ing|ed|s)? (up|on|against)|gang up|focus|针对|針對|focuse|teamen|bull(y|ied)|скоопер|abuse",
'end_awards':r"award|end of (the )?game|bonus (star|goblet)|pummel award|结算|награжд|в конце|am ende.{0,60}(pokal|belohn|award)|end game|at the end",
}
if __name__=='__main__':
    for k,p in T.items():
        R=re.compile(p,re.I);n=[r['n'] for r in L if R.search(r['text'])]
        print(k,'N',sum(x[0]=='N' for x in n),'P',sum(x[0]=='P' for x in n))
