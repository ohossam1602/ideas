exec(open("D:/Omar Games/games/061-octodad-dadliest-catch/_work/tmp/find.py", encoding="utf-8").read())
rsearch(r"grass|lawn|mow\b|mower|трав|газон|草|Rasen\b|\bGras\b|pelouse|herbe|césped|pasto|grama\b|잔디|芝|trawni|çimen", 30, 110)
print("== easy")
rsearch(r"easy (mode|difficulty|setting)[^.]{0,160}(chef|still|only|except|catch|caught|fail|lose)|(chef|caught|fail)[^.]{0,120}easy (mode|difficulty)", 8, 130)
