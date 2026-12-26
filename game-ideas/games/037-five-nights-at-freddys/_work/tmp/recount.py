import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
rows=[json.loads(l) for l in open("D:/Omar Games/games/037-five-nights-at-freddys/_work/reviews/raw.jsonl",encoding="utf-8")]
neg=[r for r in rows if r["n"].startswith("N")]
theme=sys.argv[1]
P={
"over":r"overr?rated|over-rated|over rated|overhyp|over-hyp|over hyp|\bhype|переоцен|перехайп|хайп|раздут|superestim|sobrevalorad|sobreestim|superval|hypad|abart|överskatt|ylimainost|przereklamow|przecenion|überbewert|surcot|surestim|sopravval|过誉|過大評価|과대|거품|ylihyp|túlérték|abartı",
"foxy":r"foxy|фокси|福克斯|폭시|フォクシー|foksi|foxi",
"camp":r"camp|won'?t leave|never leave|stay(s|ed|ing)? (at|outside|by|in front|there|for)|stand(s|ing)? (at|outside|by|in front|there|in the)|stood|refus(e|es|ing) to leave|doesn'?t leave|not leav|wouldn'?t leave|не уход|стоит у|стоят у|kapıda|no se va|não sai|nao sai|geht nicht weg|nie odchod|离开|走ない|離れ|안 가|안가",
"short":r"too short|very short|short game|so short|\bshort\b|minimum content|little content|no content|lack of content|not enough content|lacks content|nothing (to do|else)|not much to do|little to do|replay|2 hours|two hours|an hour|1 hour|one hour|korot|корот|мало контент|нет контент|нечего делать|на час|за час|corto|curto|kısa|krótk|kurz|court|corta|短|짧|内容少|内容",
"price":r"\$ ?\d|\d ?\$|\d ?€|€ ?\d|worth (the|it|your|buying|\$|5|five|the money|a )|not worth|money|price|refund|overpric|dollar|bucks|euro|деньг|денег|руб|цен|dinero|dinheiro|preço|precio|para(ya|m|sın|nı)|pieni|geld|preis|argent|prix|soldi|钱|錢|돈|가격|値段|金",
}
rx=re.compile(P[theme],re.I)
m=[r for r in neg if rx.search(r["text"])]
print(theme,"matches",len(m),"of",len(neg))
for r in m:
    t=r["text"].replace("\n"," ")
    outs=[]
    for k in list(rx.finditer(t))[:2]:
        s=max(0,k.start()-70); e=min(len(t),k.end()+80)
        outs.append(t[s:e])
    print(r["n"],r["language"][:3],"|"," || ".join(outs))
