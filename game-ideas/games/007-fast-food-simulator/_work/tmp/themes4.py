import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
P="D:/Omar Games/games/007-fast-food-simulator/_work/reviews/raw.jsonl"
rows=[json.loads(l) for l in open(P,encoding="utf-8")]
rows=[r for r in rows if r.get("n")]
T={
"hands":r"one (item|thing|box|crate|tray|product)|(one|1) at a time|too many clicks|\bclick|carry|clunky|trolley|\bcart\b|dolly|hand ?truck|推车|推車|一个一个|一個一個|一次只能|하나씩|카트|구루마|einzeln|sackkarre|wagen|un par un|un à un|chariot|diable|uno (a|por) uno|carrit|um por um|carrinho|по одно|тележк|tek tek|araba|一個ずつ|1個ずつ|台車",
"screens":r"(order|kitchen|display|computer) ?(screen|monitor|display|list|board)|\bscreens?\b|monitors?\b|屏幕|显示屏|顯示器|螢幕|订单屏|모니터|화면|bildschirm|monitor|écran|pantalla|tela\b|экран|монитор|ekran|モニター|画面",
"tutorial":r"tutorial|explain|explanation|instruction|教程|教學|教学|튜토리얼|설명|anleitung|erklär|tuto|expliqu|explica|обучен|туториал|объясн|öğretic|açıkla|チュートリアル|説明",
"lifeless/assets":r"asset|soulless|lifeless|empty world|generic|ugly|没有灵魂|沒有靈魂|素材|leblos|sans âme|sin alma|sem alma|без душ|ruhsuz",
"voices/sounds":r"voice|sound|noise|\bloud\b|声音|聲音|音效|목소리|소리|stimm|geräusch|\bton\b|voix|\bson\b|bruit|voz|voces|sonido|som\b|звук|голос|ses(i|ler)\b|声\b|音声",
"save":r"\bsav(e|es|ed|ing)\b|存档|存檔|저장|speicher|sauvegard|guard(ar|ado|a)|salv(ar|o|a)\b|сохран|kaydet|kayıt|セーブ",
"menu control":r"(turn|switch|disable|toggle).{0,30}(off|item|menu|drive)|menu|菜单|菜單|메뉴|speisekarte|menü\b|carte|carta|cardápio|меню|メニュー",
"customer variety":r"(variety|different|more) .{0,20}(customer|npc|character|guest)|same (customer|npc|face)s?",
"rush/patience":r"patien|impatient|patience|耐心|인내|geduld|paciencia|paciência|терпен|sabır|sabır",
}
for k,p in T.items():
    rx=re.compile(p,re.I|re.S)
    n=[r for r in rows if r["n"][0]=="N" and rx.search(r["text"])]; q=[r for r in rows if r["n"][0]=="P" and rx.search(r["text"])]
    print(f"{k:22s} N {len(n):4d}  P {len(q):4d}",[(r['n'],r['helpful']) for r in sorted(n,key=lambda r:-r['helpful'])[:6]])
