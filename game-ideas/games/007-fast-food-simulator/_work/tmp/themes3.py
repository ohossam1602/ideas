import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
P="D:/Omar Games/games/007-fast-food-simulator/_work/reviews/raw.jsonl"
rows=[json.loads(l) for l in open(P,encoding="utf-8")]
rows=[r for r in rows if r.get("n")]
T={
"burger building":r"(mak|build|assembl|flip|craft|cook|prepar|wrap)\w*\W+(\w+\W+){0,4}(burger|patt)|做汉堡|做漢堡|햄버거 (만|조)|burger (zubereiten|machen|bauen|braten|belegen)|(faire|prépar\w+|monter) (\w+ ){0,2}(burger|hamburger)|(hacer|preparar|montar|fazer) (\w+ ){0,2}(hamburg|burger)|(делать|готовить|собирать|жарить) (\w+ )?(бургер|котлет)|バーガー(を|作|の)|hamburger yap|burger yap",
"pranks/physics":r"lock(ed|ing)? .{0,30}(freezer|fridge|cold|walk)|freezer|throw(ing|s)?\b|jump|tower|stack(ed|ing)?|prank|steal|hide|hid(ing|den)|sabotag|扔|丢|냉동|던지|werfe|geworfen|lancer|jeter|congel|tirar|jogar .{0,15}(lixo|chão)|кида|морозил|запер|投げ|冷凍庫",
"jokes in world":r"ice cream machine.{0,60}(work|broke|broken|isn)|fart|toilet|restroom|bathroom|poop|\bpee\b|cheer|reaction|excited when|scream(s|ing)?\b.{0,40}(customer|order)|厕所|廁所|放屁|화장실|방귀|pups|furz|klo\b|toilette|pet(e|er|s)\b|pedo|baño|banheiro|peid|туалет|перд|トイレ|おなら|tuvalet|osur",
"progress praise":r"(each|every|new) (level|item|unlock|ingredient)|unlock(ing|ed|s)? .{0,40}(new|fun|excit|exciting|item|ingredient)|new (item|product|food)s?|neue (sachen|produkte|zutaten)|nouve(au|aux|lle|lles) (produit|ingr|élé|truc)|nuev[oa]s? (cosas|ingred|product|elem)|nov[oa]s? (itens|coisas|ingred|produt)|新(的)?(食材|菜|内容|內容|东西|東西|商品)|새로운|новы\w+ (ингр|продукт|вещ|блюд)|新しい",
"devs praise":r"dev(eloper)?s?\b.{0,60}(listen|great|good|love|thank|amazing|awesome|active|work|back|care|respon|fix)|(thank|love|great|props|kudos).{0,40}dev|開發|开发者.{0,20}(好|加油|感谢)|개발자|entwickler.{0,40}(gut|dank|lob|super|weiter)|développeur|desarrollador|desenvolvedor|разработчик|geliştirici|開発",
"easy praise":r"easy mode|on easy|easy difficulty|\"easy\"|简单(模式|难度)|簡單(模式|難度)|쉬움|이지|einfach(er|en)? (modus|schwierigk)|(mode|en) facile|modo (fácil|facil)|л[её]гк(ом|ий|ая) (режим|уровен|слож)|kolay mod|難易度.{0,6}(簡単|イージー)|簡単モード",
"day short / one more":r"one more (day|shift|round)|just one more|another (day|shift)|再(来|玩)一天|하루만 더|noch (einen|ein) tag|encore un(e)? jour|un día más|mais um dia|ещё один день|еще один день|あと(もう)?(1|一)日|bir gün daha",
}
for k,p in T.items():
    rx=re.compile(p,re.I|re.S)
    for kind in "PN":
        s=[r for r in rows if r["n"][0]==kind and rx.search(r["text"])]
        print(f"{k:24s} {kind} {len(s):4d}",end="  ")
    print()
if len(sys.argv)>1:
    rx=re.compile(T[sys.argv[1]],re.I|re.S)
    for r in rows:
        if r["n"][0]=="P":
            m=rx.search(r["text"])
            if m:
                t=r["text"].replace("\n"," "); s=max(0,m.start()-70); print(r["n"],r["helpful"],"|",t[s:m.end()+70])
