import re,pathlib
t=pathlib.Path("/home/user/gmwork/games/036-amnesia-the-dark-descent/_work/pages/cyberly-org-game-cheats-pc-walkthroughs-amnesia-the-dark-descent-html-910e8.txt").read_text("utf-8")
t=t[t.index("RAINY HALL [am01]"):t.index("GOOD ENDING")]
heads=["RAINY HALL [am01]","OLD ARCHIVES [am02]","ENTRANCE HALL [am03]","LABORATORY [am04]","ENTRANCE HALL\n\nThe wine","ARCHIVES [am05]","ENTRANCE HALL\n\nOh boy","WINE CELLAR [am06]","ENTRANCE HALL\n\nWe've","LABORATORY\n\nHead on","ENTRANCE HALL\n\nAt long","REFINERY [am07]","CELLAR ARCHIVES [am08]","ARCHIVE TUNNELS [am09]","BACK HALL [am10]","STUDY [am11]","BACK HALL\n\nGo to","GUEST ROOM [am12]","BACK HALL\n\nThere's","STORAGE [am13]","BACK HALL\n\nWalk","MACHINE ROOM [am14]","PRISON - SOUTHERN BLOCK [am15]","PRISON - NOTHERN BLOCK [am16]","ENTRANCE TO CISTERN [am17]","CONTROL ROOM [am18]","CISTERN [am19]","MORGUE [am20]","SEWER [am21]","NAVE [am22]","CHOIR - ENTRANCE [am23]","NAVE\n\nGo back to the main","TRANSCEPT [am24]","NAVE [am26]","CHANCEL\n\nUp the","CELLS [am27]","NAVE [am28]","CHANCEL [am29]","INNER SANCTUM [am30]","ORB CHAMBER [am31]"]
pos=[]
for h in heads:
    i=t.find(h); pos.append((i,h.split("\n")[0]))
    if i<0: print("MISSING",h)
pos.sort()
W={"two":2,"three":3,"a couple":2}
tot=[0]*4
for k,(i,h) in enumerate(pos):
    s=t[i+len(h):pos[k+1][0] if k+1<len(pos) else None]
    T=0;ctx=[]
    s1=re.sub(r"\s+"," ",s)
    for m in re.finditer(r"TIN(?:D)?ERBOX(ES)?",s1):
        pre=s1[max(0,m.start()-45):m.start()]
        n=1
        if m.group(1):
            q=re.search(r"(two|three|four)\s+(?:\w+\s+)?$",pre,re.I); n={"two":2,"three":3,"four":4}[q.group(1).lower()] if q else 0
        T+=n; ctx.append((n,s1[max(0,m.start()-30):m.end()]))
    # lower-case ones
    low=[s1[max(0,m.start()-40):m.end()+10] for m in re.finditer(r"(?:Grab|grab|get|take) (?:the|a) tinderbox",s1)]
    O=len(re.findall(r"JARS? OF OIL",s1))
    B=len(re.findall(r"barrel",s1))
    L=len(re.findall(r"LAUDANUM",s1))
    print(f"{h:34s} T{T} oil{O} laud{L}", [c for n,c in ctx if n!=1], low)
    tot[0]+=T;tot[1]+=O;tot[2]+=L
print(tot)
