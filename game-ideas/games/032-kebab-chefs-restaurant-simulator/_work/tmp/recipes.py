import re,glob
f=glob.glob(r"D:/Omar Games/games/032-kebab-chefs-restaurant-simulator/_work/pages/steamcommunity-com-sharedfiles-filedetails-id-3214202473*.txt")[0]
L=[x.strip() for x in open(f,encoding="utf-8") if x.strip()]
i=L.index("Guide Index"); 
names=[]
j=i+2
while L[j]!="Comments": names.append(L[j]); j+=1
print(len(names))
body=L[j+1:]
pos=[]
k=0
for n in names:
    while k<len(body) and body[k]!=n: k+=1
    pos.append(k); k+=1
pos.append(len(body))
keys=[("Stand Mixer|Mixing Stand|Mix using|Mix with","mixer"),("Grinder|Grind","mincer"),("Deep Fryer|deep fryer","fryer"),("Oven|oven","oven"),("[Gg]rill","grill"),("skewer|Skewer","skewer"),("[Ff]ridge","fridge"),("Cookpot|Boil","pot"),("[Pp]an\\b","pan"),("Springform","springform"),("Egg Cooker|Egg Boiler|egg cooker","eggcooker"),("Doner Cooker|Döner|Doner Knife","doner"),("Serve Hot","HOT"),("Serve Co","COLD"),("Baking Tray|Dessert Tray|Tray","tray")]
for a,n in enumerate(names):
    seg=body[pos[a]+1:pos[a+1]]
    if "Steps:" in seg:
        s=seg.index("Steps:"); ing=[x for x in seg[:s] if x!="Ingredients:"]; st=" ".join(seg[s+1:])
    else: ing=seg[:12]; st=" ".join(seg)
    t=[v for p,v in keys if re.search(p,st)]
    nmix=len(re.findall(r"Mixing [Bb]owl and Mix|Mix with|Mix using|Mix Using",st))
    print(f"{n}: "+"; ".join(x.lstrip('- ') for x in ing)+"  || "+",".join(t)+f" mix{nmix}")
