exec(open("D:/Omar Games/games/061-octodad-dadliest-catch/_work/tmp/find.py", encoding="utf-8").read())
def by(lang, pat, limit=4, width=110):
    c=0
    for r in revs:
        if r["language"]==lang or lang=="*":
            m=re.search(pat, r["text"], re.I)
            if m:
                c+=1
                if c<=limit:
                    t=r["text"]; print(r["n"], r["language"], r["helpful"], "|", t[max(0,m.start()-width):m.end()+width].replace("\n"," "))
    print("  --", lang, pat, c)
by("german", r"Ohrwurm")
by("koreana", r"용서")
by("russian", r"общество|паник")
by("russian", r"(ложь|лжи|обман)")
by("russian", r"тени|камер\w+.{0,60}(конечн|щупал|расстоян)")
by("russian", r"галстук\w*.{0,80}(шее|шею|горл)|догадаться")
by("russian", r"перв\w+ (задан|уровн)\w*.{0,100}(рук|щупал)|рук\w+ не (работа|слуша|реагир)")
by("french", r"multijoueur|en ligne|online")
by("french", r"subit|on rit")
by("schinese", r"手机|手機")
by("schinese", r"贴图|画面|建模|画风.{0,20}(差|丑)")
by("*", r"student (project|level)|学生作业|大学生作业|学生水平")
