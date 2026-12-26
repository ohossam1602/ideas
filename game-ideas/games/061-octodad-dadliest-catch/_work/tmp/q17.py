exec(open("D:/Omar Games/games/061-octodad-dadliest-catch/_work/tmp/find.py", encoding="utf-8").read())
for n in ["N67","P556","P431"]:
    for r in revs:
        if r["n"]==n:
            t=r["text"]; i=t.lower().find("mac")
            print(n, "|", t[max(0,i-300):i+420].replace("\n"," "))
rsearch(r"roof[^.]{0,100}hour|hour[^.]{0,100}roof|крыш[^.]{0,80}час|屋顶|屋頂", 6, 90)
