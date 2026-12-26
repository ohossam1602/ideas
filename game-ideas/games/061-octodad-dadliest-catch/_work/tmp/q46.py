exec(open("D:/Omar Games/games/061-octodad-dadliest-catch/_work/tmp/find.py", encoding="utf-8").read())
for r in revs:
    if r["n"]=="N21":
        t=r["text"]; i=t.find("office"); print("N21", t[max(0,i-300):i+500].replace("\n"," "))
rsearch(r"(school|driv(e|ing)|car)\b[^.]{0,80}(level|octodad|sequel|more|see|want)|(level|octodad|sequel|more|see|want)[^.]{0,80}\b(school|driving|drive a)\b", 10, 90)
