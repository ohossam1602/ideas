import os,re,io
base="D:/Omar Games/games/005-contraband-police"
names={f[:3]:f for f in os.listdir(base+"/images") if re.match(r"\d{3}-",f)}
p=base+"/04-art-and-look.md"
s=io.open(p,encoding="utf-8").read()
s=s.replace("Numbers in brackets like `017` are picture numbers in `images/`.","Names such as `017-valley-road-from-the-drivers-seat.jpg` are files in `images/` (list with sources: `images/index.md`).")
n=[0]
def rep(m):
    k=m.group(1)
    if k in names:
        n[0]+=1
        return "`"+names[k]+"`"
    return m.group(0)
s=re.sub(r"`(\d{3})`",rep,s)
s=s.replace("mossy brick, orange cloth as roof, snake flag","mossy brick, a roof of rusty corrugated sheet metal, snake flag")
io.open(p,"w",encoding="utf-8",newline="\n").write(s)
print("replaced",n[0], "names; roof fixed:", "rusty corrugated sheet metal" in s)
