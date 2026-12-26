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
by("*", r"bow ?tie[^.]{0,80}neck|neck[^.]{0,60}(bow ?tie|tie)|шею|шее|галстук[- ]бабочк|脖子|領結|领结|gravata[^.]{0,40}pesco|corbata[^.]{0,40}cuello", 6)
by("schinese", r"学生|毕业|大学", 4)
by("tchinese", r"學生|畢業|大學", 4)
by("russian", r"перв\w{0,4} (зада|уров)\w*.{0,80}(не (мог|смог|получ))|не (мог|смог)\w* (пройти )?перв|руки? не (двига|слуша)|щупальц\w+ не (двига|слуша)", 6)
by("*", r"horrible[^.]{0,40}(graphic|scenery|environment)|graphics (are )?horrible", 4)
r509=[r for r in revs if r["n"]=="N509"][0]
print("N509", r509["helpful"], "|", r509["text"][:1500].replace("\n"," "))
