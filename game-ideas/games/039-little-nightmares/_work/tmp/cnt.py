import json,sys,re
sys.stdout.reconfigure(encoding="utf-8")
rows=[json.loads(l) for l in open(sys.argv[1],encoding="utf-8")]
en=[r for r in rows if r["language"]=="english"]
pos=[r for r in en if r["n"].startswith("P")]; neg=[r for r in en if r["n"].startswith("N")]
P={
"chase/escape":r"\bchas(e|ed|es|ing)\b|escap|run(ning)? (away|for)",
"hide/stealth":r"\bhid(e|ing|den)\b|stealth|sneak",
"hug/nome":r"\bhug|\bnomes?\b|gnome",
"detail":r"\bdetail",
"friend/watch together":r"\bfriends?\b|girlfriend|boyfriend|wife|husband|sister|brother|\bkids?\b|daughter|\bson\b|together",
"film/movie/animation":r"\bfilms?\b|\bmovies?\b|animat|stop.?motion|burton|laika|coraline",
"child fear":r"childhood|as a (kid|child)|child'?s|children'?s|kid'?s",
"jump scare":r"jump ?scare|jumpscare|screamer",
"tiny/small":r"\btiny\b|\bsmall\b|\blittle girl\b|vulnerab|helpless|powerless|defen[cs]eless",
"hunger/eat":r"hung(er|ry)|\beat(s|ing|en)?\b|\bate\b",
"ending/twist":r"\bending\b|\bend\b|twist|final",
"no text/words":r"no (dialog|text|words|speech|talking)|without (a |any |saying a |using )?(single )?(word|dialog|text)|wordless|show.{0,6}tell",
"theory/interpret":r"theor|interpret|lore|figure out the story|make up your",
"physics/touch":r"physics|interact",
"replay":r"replay|second (time|run|playthrough)|play(ed)? (it )?again|achievement|100%",
"easy/controls ok":r"easy to|simple controls|intuitive|smooth",
"dlc":r"\bdlcs?\b|expansion|secrets of the maw|depths|hideaway|residence",
"limbo/inside":r"\blimbo\b|\binside\b(?=[^a-z]*(by|and|or|,|\.|playdead))|playdead",
"puzzle":r"puzzl",
"short ok":r"short (but|and) sweet|short but|sweet and short|worth (every|it)|perfect length|just the right",
"free/giveaway":r"for free|free game|got it free|giveaway",
"youtube":r"youtube|let'?s play|stream",
"camera/composition":r"\bshots?\b|screenshot|wallpaper|cinemat|every frame",
"disgust":r"grotesque|disgust|gross|revolt",
"light":r"\blight(ing|er|s)?\b|lantern|shadow",
}
for k,p in P.items():
    a=[r for r in pos if re.search(p,r["text"],re.I)]; b=[r for r in neg if re.search(p,r["text"],re.I)]
    print(f"{k:26s} pos {len(a):3d} = {100*len(a)/len(pos):3.0f}%   neg {len(b):3d} = {100*len(b)/len(neg):3.0f}%")
print(len(pos),len(neg))
