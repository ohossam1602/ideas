import json,sys,re
sys.stdout.reconfigure(encoding="utf-8")
R=[json.loads(l) for l in open("D:/Omar Games/games/017-hotel-renovator/_work/reviews/raw.jsonl",encoding="utf-8")]
pos=[d for d in R if d["n"].startswith("P")]; neg=[d for d in R if d["n"].startswith("N")]
tests={
"save lost / no manual save":r"save (file|game|data)|lost (my )?(save|progress)|saves?\b.{0,30}(lost|gone|delet|corrupt)|manual save|speicherstand|sauvegarde|сохранен|存档|저장|セーブ",
"star rating":r"star rating|stars? (rating|system)|rating system|sterne|étoiles|gwiazd|звезд|звёзд|星级|星評|별점|星が|評価システム",
"EULA / data":r"eula|third[- ]party|personal (data|info)|privacy",
"flashing / flashes":r"flash|strobe|photosensiti|epilep",
"controls / UI complaints":r"controls?\b|interface|\bUI\b|clunky|steuerung|commandes|sterowan|управлен|操作|조작|操作性",
"money useless / too easy":r"millions? (of )?(dollars|money)|nothing to (spend|buy)|money (is )?(useless|meaningless|pointless)|too much money|bez sensu|некуда тратить|деньги.{0,30}некуда|钱.{0,10}没|お金.{0,20}使い",
"interruption / forced events":r"interrupt|forced|annoying events|random events|quests? (keep|pop)|störend|unterbroch|przerywa|отвлека|打断|打扰|방해|邪魔",
"spider webs / cleaning":r"spider|cobweb|web\b|spinnweb|паутин|蜘蛛|거미줄|クモの巣",
"lobby bomb / redo lobby":r"lobby.{0,80}(bomb|explo|destroy|again|redo)|(bomb|explo|redo).{0,80}lobby|炸.{0,20}大堂|大堂.{0,20}炸|лобби.{0,60}(взорв|заново)",
}
for k,rx in tests.items():
    r=re.compile(rx,re.I)
    a=sum(1 for d in pos if r.search(d["text"] or "")); b=sum(1 for d in neg if r.search(d["text"] or ""))
    print(f"{k:36s} pos {a:5d} neg {b:5d}")
