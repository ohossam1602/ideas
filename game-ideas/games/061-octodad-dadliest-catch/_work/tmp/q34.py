exec(open("D:/Omar Games/games/061-octodad-dadliest-catch/_work/tmp/find.py", encoding="utf-8").read())
psearch(r"Esparza[^.]{0,200}(cutscene|animat)|(cutscene|animat)[^.]{0,200}Esparza|cutscene[^.]{0,200}(late|saved|added)", "pages/*.txt", 4, 160)
psearch(r"(animator|cutscene)[^.]{0,120}(late|towards the end|saved)", "pages/*.txt", 4, 160)
rsearch(r"(low|graphics settings?|detail)[^.]{0,100}(grass|mow)", 3, 100)
