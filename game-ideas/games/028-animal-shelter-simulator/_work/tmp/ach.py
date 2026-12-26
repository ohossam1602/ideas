import re,sys
base='D:/Omar Games/games/028-animal-shelter-simulator/_work/'
w=open(base+'pages/wemod-com-cheats-animal-shelter-trainers-achievements-7de6e.txt',encoding='utf-8').read().split('98 achievements')[1]
lines=[l.strip() for l in w.splitlines() if l.strip()][1:]
wm=[];buf=[]
for l in lines:
    if re.fullmatch(r'\d+%|<1%|0%',l):
        wm.append((buf[-2] if len(buf)>1 else buf[-1],buf[-1],l));buf=[]
    else: buf.append(l)
s=open(base+'steam/achievements.md',encoding='utf-8').read()
st=re.findall(r'# (.+?)\n\n(.+?)\n\n([\d.]+)%',s)
g=open(base+'pages/steamcommunity-com-sharedfiles-filedetails-id-3226227454-a9633.txt',encoding='utf-8').read()
norm=lambda t: re.sub(r'[^a-z0-9]','',t.lower())
sd={norm(a):(b,c) for a,b,c in st}
print('WEMOD',len(wm));
for a,b,c in wm:
    x=sd.get(norm(a)); print(f"{a} | {b} | wemod {c} | steam {x[1] if x else '-'}")
print('STEAM',len(st))
for a,b,c in st:
    if norm(a) not in {norm(x[0]) for x in wm}: print('only steam:',a,b,c)
