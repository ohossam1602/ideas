import re
t=open('pages/steamcommunity-com-sharedfiles-filedetails-id-670115376-ff25e.txt',encoding='utf-8').read()
levels=["Athena's Wrath","Caduceus","Core Sample","Cryogenesis","Evil Science","Frostbite","Gravity Drive","House of Horror","Hydroponic Hell","Incubation Emergency","Overgrowth","Paintenance Tunnels","Penumbra","Pestilent Penitentiary","Revolutionary Robotics","Rust-Station East","Santa's Rampage","Section 8","Shadow Warrior","Splatter Station","The Vulcan Affair","Unearthly Excavation","Unrefinery","Uprinsing","Waste Disposal","Zero-G Therapy"]
lines=t.split('\n')
body_from=[i for i,l in enumerate(lines) if l.strip()=="DeathBitField"][-1]
idx=[(i,lines[i].strip()) for i in range(body_from,len(lines)) if lines[i].strip() in levels]
rows={}
for k,(i,name) in enumerate(idx):
    end=idx[k+1][0] if k+1<len(idx) else len(lines)
    seg=[l.strip() for l in lines[i+1:end]]
    def g(p):
        for l in seg:
            m=re.match(p,l)
            if m: return m.group(1)
        return None
    types=g(r'Incident Particulars:\s*(.+)')
    a=g(r'Number of Dead Aliens:\s*(\d+)'); c=g(r'Number of Shell Casings:\s*(\d+)'); h=g(r'Number of Bullet Holes:\s*(\d+)')
    d=None
    for l in seg:
        m=re.match(r'(\d+)\s+(Dead \w+|PIDs)',l)
        if m: d=m.group(1); break
    if name=="The Vulcan Affair" and d is None: d="0"
    types=types.replace('Homocide','Homicide').replace('Environmenal','Environmental')
    rows[name]=(d,a,c,h,types)
order=["Section 8","Splatter Station","Rust-Station East","Zero-G Therapy","Evil Science","Caduceus","Waste Disposal","Cryogenesis","Unearthly Excavation","Athena's Wrath","Hydroponic Hell","Paintenance Tunnels","Unrefinery","Gravity Drive","Revolutionary Robotics","Overgrowth","Frostbite","Incubation Emergency","Uprinsing","Core Sample","Penumbra","Pestilent Penitentiary","Santa's Rampage","Shadow Warrior","House of Horror","The Vulcan Affair"]
out=["## Dead, casings and holes per level","","What the report form at the clocking machine counts, from a Steam guide (670115376, \"Punchomatic Cheat Sheet\", complete as of v1.14, last change 2024-09-14; called G2). These are the true numbers the game checks a report against. Blood spots are not counted by the form.","","| Level | Dead (name chips) | Dead aliens | Casings | Bullet holes | Kinds of incident to tick |","|---|---|---|---|---|---|"]
tot=[0,0,0,0]
for n in order:
    d,a,c,h,ty=rows[n]
    dd=d
    if n=="Santa's Rampage": dd=d+" elves"
    if n=="Shadow Warrior": dd=d+" warriors"
    if n=="Pestilent Penitentiary": dd=d+" prisoners"
    if n=="The Vulcan Affair": dd="0 (no chips)"
    out.append(f"| {n} | {dd} | {a} | {c} | {h} | {ty} |")
    for j,v in enumerate((d,a,c,h)): tot[j]+=int(v)
out.append(f"| **All 26** | **{tot[0]}** | **{tot[1]}** | **{tot[2]}** | **{tot[3]}** | |")
open('tmp/numbers.md','w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n')
print(len(order), tot)
print('\n'.join(out[6:10]))
