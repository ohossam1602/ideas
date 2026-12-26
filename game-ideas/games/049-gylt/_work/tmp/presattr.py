import re,glob,os
def norm(s): return ' '.join(re.sub(r'[^\w]+',' ',s.lower().replace('’',"'").replace("'",''),flags=re.U).split())
pages={os.path.basename(p):norm(open(p,encoding='utf-8',errors='replace').read()) for p in glob.glob('_work/pages/*.txt')}
def key(name):
    n=re.sub(r'[^a-z0-9]','',name.lower())
    return n
fk={k:re.sub(r'[^a-z0-9]','',k.split('-com-')[0] if '-com-' in k else k) for k in pages}
names=['GameSkinny','Xataka','Game Rant','GameLuster','GamingTrend','Games Asylum','WayTooManyGames','But Why Tho','GameBlast','Common Sense Media','Wccftech','God is a Geek',"Tom's Guide",'SideQuesting','GamingBolt','Film Stories','Revogamers','COGconnected','VGChartz','NextN','Noisy Pixel','Hardcore Gamer','GameSpew','Generacion Xbox','GamesRadar','PowerPyx','Eurogamer','Metacritic','PC Gamer','DeVuego','GamesIndustry','PlayStation LifeStyle','Wikipedia','Push Square','Nintendo Life','IGN','Shacknews','Destructoid','Vandal','Dualshockers','Chalgyr','PSU','PS4Blog','TheSixthAxis','Press Start','Gameranx','KeenGamer','Twinfinite','Pure Xbox','Xbox Achievements','MonsterVine','GameGrin','Softpedia','9to5Google','Inverse','AnaitGames','NaviGames']
tot=0
for f in sorted(glob.glob('*.md')):
    for n,line in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'"([^"]{4,300}?)"([^"|;]{0,60}?)\(([^()]*)\)',line):
            q,mid,ref=m.group(1),m.group(2),m.group(3)
            hit=[x for x in names if x.lower() in ref.lower()]
            if not hit: continue
            parts=[norm(x) for x in re.split(r'\.\.\.|…',q) if norm(x)]
            found=[k for k,v in pages.items() if all((' '+p+' ') in (' '+v+' ') for p in parts)]
            ok=False
            for x in hit:
                xx=re.sub(r'[^a-z0-9]','',x.lower())
                for k in found:
                    if xx[:7] in re.sub(r'[^a-z0-9]','',k.lower()): ok=True
            tot+=1
            if not ok and 'translated' not in ref.lower():
                print(f[:2],n,'|',q[:80],'| ref:',ref[:50],'| found in:',[k[:25] for k in found][:3])
print('checked',tot)

print('--- reversed form')
tot=0
for f in sorted(glob.glob('*.md')):
    for n,line in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'\(([^()"]{2,60}?)[:,]\s*"([^"]{4,300}?)"',line):
            ref,q=m.group(1),m.group(2)
            parts=[norm(x) for x in re.split(r'\.\.\.|…',q) if norm(x)]
            found=[k for k,v in pages.items() if all((' '+p+' ') in (' '+v+' ') for p in parts)]
            tot+=1
            print(f[:2],n,'|',ref[:40],'|',q[:70],'| found:',[k[:22] for k in found][:2])
print('checked',tot)
for f in sorted(glob.glob('*.md')):
    for n,line in enumerate(open(f,encoding='utf-8'),1):
        for m in re.finditer(r'\b([A-Z][A-Za-z\' ]{2,30}?)\s+(?:says|said|writes|wrote|calls it|called it|finds|hears|praises|sees)\b[^"|]{0,40}"([^"]{4,200}?)"',line):
            who,q=m.group(1),m.group(2)
            parts=[norm(x) for x in re.split(r'\.\.\.|…',q) if norm(x)]
            found=[k for k,v in pages.items() if all((' '+p+' ') in (' '+v+' ') for p in parts)]
            print('said',f[:2],n,'|',who[-30:],'|',q[:60],'| found:',[k[:22] for k in found][:3])
