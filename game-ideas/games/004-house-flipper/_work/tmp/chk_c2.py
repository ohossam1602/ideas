import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
rows=[json.loads(l) for l in open('D:/Omar Games/games/004-house-flipper/_work/reviews/raw.jsonl',encoding='utf-8')]
P={
'sick':r"motion.?sick|nause|dizz|seasick|sea sick|queasy|vomit|throw(ing)? up|sick to (my|the) stomach|(makes?|made|making|getting?|got|feel(ing)?|gives? me)[^.!?\n]{0,15}\bsick\b|headache|晕|恶心|想吐|укач|тошн|голов[а-я]* (бол|круж)|멀미|어지|kinetos|mareo|mare[ao]|enjo[oa]|tontura|nausé|mal au coeur|übel|schwindel|schlecht wird|mdło|nudno|choroba lokom|mide bulan|başım dön|baş dönme|酔",
'lost':r"\b(lost|lose|losing|loses|reset\w*|wip\w+|delet\w+|corrupt\w*|erase\w*|disappear\w*|gone)\b[^.!?\n]{0,60}\b(save\w*|progress|house\w*|office|game|hours|work|everything|file\w*)\b|\b(save\w*|progress|house\w*|office|file\w*)\b[^.!?\n]{0,60}\b(lost|reset\w*|wip\w+|delet\w+|corrupt\w*|erase\w*|disappear\w*|gone)\b|存档|回档|坏档|丢档|сохран\w*|сейв|прогресс\w*[^.!?\n]{0,30}(пропа|слет|сброс|удал)|(пропа|слет|сброс|удал)\w*[^.!?\n]{0,30}прогресс|세이브|저장|초기화|zapis|Speicherst|Spielstand|sauvegard|partida|guardad|salvament|kayıt|kaydı|セーブ",
}
for k,p in P.items():
    pat=re.compile(p,re.I)
    for kind in ('negative','positive'):
        hits=[r['n'] for r in rows if r['kind']==kind and pat.search(r['text'])]
        print(k,kind,len(hits))
