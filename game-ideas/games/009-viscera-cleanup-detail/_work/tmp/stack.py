import re
t=open('pages/steamcommunity-com-sharedfiles-filedetails-id-670115376-ff25e.txt',encoding='utf-8').read()
levels=["Athena's Wrath","Caduceus","Core Sample","Cryogenesis","Evil Science","Frostbite","Gravity Drive","House of Horror","Hydroponic Hell","Incubation Emergency","Overgrowth","Paintenance Tunnels","Penumbra","Pestilent Penitentiary","Revolutionary Robotics","Rust-Station East","Santa's Rampage","Section 8","Shadow Warrior","Splatter Station","The Vulcan Affair","Unearthly Excavation","Unrefinery","Uprinsing","Waste Disposal","Zero-G Therapy"]
lines=t.split('\n')
body_from=[i for i,l in enumerate(lines) if l.strip()=="DeathBitField"][-1]
idx=[(i,lines[i].strip()) for i in range(body_from,len(lines)) if lines[i].strip() in levels]
for k,(i,name) in enumerate(idx):
    end=idx[k+1][0] if k+1<len(idx) else len(lines)
    seg=' | '.join(x.strip() for x in lines[i+1:end])
    hits=sorted(set(m.lower().strip() for m in re.findall(r'[\w\- ]{0,14}[- ]stacking(?: \w+)?|[\w\-]{0,12}stacking zone|stacking area[s]?',seg,flags=re.I)))
    if hits: print(name,':',hits[:6])
