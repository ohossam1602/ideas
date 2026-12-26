import re
t=open('pages/steamcommunity-com-sharedfiles-filedetails-id-670115376-ff25e.txt',encoding='utf-8').read()
levels=["Athena's Wrath","Caduceus","Core Sample","Cryogenesis","Evil Science","Frostbite","Gravity Drive","House of Horror","Hydroponic Hell","Incubation Emergency","Overgrowth","Paintenance Tunnels","Penumbra","Pestilent Penitentiary","Revolutionary Robotics","Rust-Station East","Santa's Rampage","Section 8","Shadow Warrior","Splatter Station","The Vulcan Affair","Unearthly Excavation","Unrefinery","Uprinsing","Waste Disposal","Zero-G Therapy"]
lines=t.split('\n')
start=[i for i,l in enumerate(lines) if l.strip()=="DeathBitField"]
body_from=start[-1]
idx=[(i,lines[i].strip()) for i in range(body_from,len(lines)) if lines[i].strip() in levels]
for k,(i,name) in enumerate(idx):
    end=idx[k+1][0] if k+1<len(idx) else len(lines)
    seg=[l.strip() for l in lines[i+1:end]]
    names=[]
    for l in seg:
        for m in re.findall(r'\[([^\]]{3,40})\]',l): names.append(m)
    extra=[l for l in seg if ('"' in l or '“' in l) ]
    if name in ("House of Horror","The Vulcan Affair"):
        extra=[l for l in seg[:14]]+extra
    print(f"## {name}: {'; '.join(names[:40])}")
    for e in extra[:5]: print("   >",e[:170])
