import re
t=open('pages/steamcommunity-com-sharedfiles-filedetails-id-670115376-ff25e.txt',encoding='utf-8').read()
levels=["Athena's Wrath","Caduceus","Core Sample","Cryogenesis","Evil Science","Frostbite","Gravity Drive","House of Horror","Hydroponic Hell","Incubation Emergency","Overgrowth","Paintenance Tunnels","Penumbra","Pestilent Penitentiary","Revolutionary Robotics","Rust-Station East","Santa's Rampage","Section 8","Shadow Warrior","Splatter Station","The Vulcan Affair","Unearthly Excavation","Unrefinery","Uprinsing","Waste Disposal","Zero-G Therapy"]
lines=t.split('\n')
body_from=[i for i,l in enumerate(lines) if l.strip()=="DeathBitField"][-1]
idx=[(i,lines[i].strip()) for i in range(body_from,len(lines)) if lines[i].strip() in levels]
skip={"House of Horror","Santa's Rampage","The Vulcan Affair"}
for k,(i,name) in enumerate(idx):
    if name in skip: continue
    end=idx[k+1][0] if k+1<len(idx) else len(lines)
    locs=[]
    for l in (x.strip() for x in lines[i+1:end]):
        if l.startswith('- ') or (l and l[0]=='-' ):
            body=l.lstrip('- ').strip()
            body=re.sub(r'^\[[^\]]*\]\s*','',body)
            loc=body.rsplit(':',1)[0] if ':' in body else body
            locs.append(loc[:70])
    print(f"## {name}: "+" / ".join(locs))
