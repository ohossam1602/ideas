exec(open("D:/Omar Games/games/061-octodad-dadliest-catch/_work/tmp/find.py", encoding="utf-8").read())
for r in revs:
    if r["date"]>="2024" and re.search(r"\bhat\b|шляп|帽|tf2|team fortress", r["text"], re.I):
        t=r["text"]; m=re.search(r"\bhat\b|шляп|帽|tf2|team fortress", t, re.I); print(r["n"], r["date"], "|", t[max(0,m.start()-60):m.end()+60].replace("\n"," "))
rsearch(r"refund", 8, 60, kind="negative")
rsearch(r"0\.99|\b99 ?(cent|¢)|\$1\b|1 dollar|one dollar", 8, 50)
