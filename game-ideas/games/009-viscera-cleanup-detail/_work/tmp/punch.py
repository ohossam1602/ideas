import re
t=open('pages/steamcommunity-com-sharedfiles-filedetails-id-670115376-ff25e.txt',encoding='utf-8').read()
levels=["Athena's Wrath","Caduceus","Core Sample","Cryogenesis","Evil Science","Frostbite","Gravity Drive","House of Horror","Hydroponic Hell","Incubation Emergency","Overgrowth","Paintenance Tunnels","Penumbra","Pestilent Penitentiary","Revolutionary Robotics","Rust-Station East","Santa's Rampage","Section 8","Shadow Warrior","Splatter Station","The Vulcan Affair","Unearthly Excavation","Unrefinery","Uprinsing","Waste Disposal","Zero-G Therapy"]
# find the start of the level body (second occurrence of each heading)
lines=t.split('\n')
start=[i for i,l in enumerate(lines) if l.strip()=="DeathBitField"]
body_from=start[-1] if len(start)>1 else 0
idx=[]
j=0
for i in range(body_from,len(lines)):
    s=lines[i].strip()
    if s in levels:
        idx.append((i,s))
for k,(i,name) in enumerate(idx):
    end=idx[k+1][0] if k+1<len(idx) else len(lines)
    seg=lines[i+1:end]
    head=[l.strip() for l in seg if re.match(r'\s*(Incident Particulars|Number of|\d+ Dead|No )',l) or 'Dead Employee' in l or 'Dead Alien' in l]
    n_pid=sum(1 for l in seg if l.strip().startswith('- '))
    print(f"## {name} | listed bullets: {n_pid}")
    for h in head[:8]: print("  ",h)
