exec(open("D:/Omar Games/games/061-octodad-dadliest-catch/_work/tmp/find.py", encoding="utf-8").read())
for r in revs:
    if r["language"]=="russian" and r["kind"]=="negative" and re.search(r"перв|начал|самом|мыш|рук", r["text"], re.I) and len(r["text"])<900:
        print(r["n"], r["helpful"], "|", r["text"][:260].replace("\n"," "))
