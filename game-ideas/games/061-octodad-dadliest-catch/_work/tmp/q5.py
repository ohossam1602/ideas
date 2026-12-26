exec(open("D:/Omar Games/games/061-octodad-dadliest-catch/_work/tmp/find.py", encoding="utf-8").read())
rsearch(r"кнопк", 12, 70, kind="negative")
for r in revs:
    if r["helpful"] == 90:
        m = re.search(r"water|swim|ocean|sea|free", r["text"], re.I)
        print(r["n"], r["date"], "helpful90 |", (r["text"][max(0,m.start()-200):m.end()+200] if m else r["text"][:200]).replace("\n"," "))
