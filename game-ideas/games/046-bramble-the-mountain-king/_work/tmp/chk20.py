import json,re
P=r"D:/Omar Games/games/046-bramble-the-mountain-king/_work/reviews/raw.jsonl"
rows=[json.loads(l) for l in open(P,encoding="utf-8")]
pos=[r for r in rows if str(r.get('n','')).startswith('P')]; neg=[r for r in rows if str(r.get('n','')).startswith('N')]
pats={"narrator_only": r"narrator|narratrice|narradora|narrador|рассказчиц|рассказчик|旁白|erzählerin|erzähler",
"voice": r"voice",
'storybook':r"story ?book|books? (that|you) (find|read)|storybooks|книжк|绘本|故事书|cuentos",
'slow_walk':r"slow|медленн|慢|lent[oa]|langsam|wolno|느리"}
for k,p in pats.items():
    rx=re.compile(p,re.I)
    print(k,"pos",sum(1 for r in pos if rx.search(r['text'])),"neg",sum(1 for r in neg if rx.search(r['text'])))
