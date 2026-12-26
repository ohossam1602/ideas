exec(open("D:/Omar Games/games/061-octodad-dadliest-catch/_work/tmp/find.py", encoding="utf-8").read())
for n in ["N101", "N376", "N325", "N345"]:
    for r in revs:
        if r["n"]==n:
            print(n, r["language"], r["helpful"], r["date"], "|", r["text"][:700].replace("\n"," "))
