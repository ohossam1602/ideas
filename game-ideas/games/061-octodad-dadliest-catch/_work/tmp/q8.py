exec(open("D:/Omar Games/games/061-octodad-dadliest-catch/_work/tmp/find.py", encoding="utf-8").read())
def full(n):
    for r in revs:
        if r["n"] == n:
            print("=====", n, r["kind"], r["date"], r["language"], "helpful", r["helpful"], "len", len(r["text"]))
            print(r["text"][:2600].replace("\n", " "))
for n in ["P862", "P238"]:
    full(n)
