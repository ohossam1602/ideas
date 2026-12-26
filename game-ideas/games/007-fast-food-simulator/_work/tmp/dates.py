# every "(review, Month Year)" in the manual: print with context, to check against raw.jsonl by hand
import re,glob
for p in sorted(glob.glob("D:/Omar Games/games/007-fast-food-simulator/0*.md"))+sorted(glob.glob("D:/Omar Games/games/007-fast-food-simulator/1*.md")):
    t=open(p,encoding="utf-8").read()
    for m in re.finditer(r"\(([^()]*?(?:review|text|player)[^()]*?(?:20\d\d)[^()]*?)\)",t):
        s=t[max(0,m.start()-110):m.start()].replace("\n"," ")
        print(p[-30:-3],"|",s,"|",m.group(1))
