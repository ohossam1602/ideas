import json,sys,pathlib
from PIL import Image
fd=pathlib.Path(r"D:/Omar Games/games/060-squirrel-with-a-gun")
c=json.load(open(fd/"_work"/"cand.json",encoding="utf-8"))
for p in sorted((fd/"images").glob("*.jpg")):
    w,h=Image.open(p).size
    if max(w,h)<1280: print("small",p.name,w,h)
want="c144 c148 c125 c120 c142 c151 c155 c129 c154 c130 c152 c138 c147 c150 c126 c149 c140 c145 c133 c169".split()
by={x["id"]:x for x in c}
for i in want:
    x=by.get(i,{})
    f=fd/"_work"/"cand"/(i+".jpg")
    s=Image.open(f).size if f.exists() else None
    print(i,s,x.get("kept"),x.get("page","")[:110],"|",(x.get("title","") or "")[:60])
