import re,json
W=json.load(open('tmp/ach.json',encoding='utf-8'))
t=open('steam/achievements.md',encoding='utf-8').read()
S={}
for b in re.split(r'\n# ',t):
    ls=[l.strip() for l in b.split('\n') if l.strip()]
    p=[l for l in ls if re.match(r'^\d+\.\d%$',l)]
    if ls and p: S[ls[0]]=p[0]
# share: Steam figure if the public page shows it, else WeMod (marked w)
def share(name,i):
    return S[name] if name in S else W[i][2]+' w'
idx={}
for i,(n,d,p) in enumerate(W): idx.setdefault(n,[]).append(i)
def s(n,k=0): return share(n,idx[n][k])
levels=[("The Mops Of Wrath","Athena's Wrath"),("Operation Brownwash","Waste Disposal"),("Anti-Virus","Caduceus"),("Surgical Sweeper","Evil Science"),("Cold Storage","Frostbite"),("Refined","Unrefinery"),("Deep-Sea Dry-cleaning","Paintenance Tunnels"),("Brushed Steel","Revolutionary Robotics"),("Swept Under The Carpet","Uprinsing"),("Pine Fresh","Hydroponic Hell"),("Ice-Cold Cleana","Cryogenesis"),("Louis and Clean","Gravity Drive"),("Bushwhacked","Overgrowth"),("Biomassive Breakdown","Incubation Emergency"),("Crystal Clear","Core Sample"),("Pest Control","Pestilent Penitentiary"),("Sandblasted","Unearthly Excavation"),("Bleach and Clear","Penumbra"),("Cleanliness is Godliness","Santa's Workshop"),("Sanitary Supremacy","Shadow Warrior temple"),("House of Honor","House of Horror"),("Lair Care","The Vulcan Affair")]
groups=[
("Score and career (6)",[("Spring Fresh","any level done adequately"),("You're Fired!","be fired"),("Employee of the Month","over 100% once"),("Employee of the Year","12 such awards"),("One Mop To Rule Them All","all big official levels"),("Ubermensch","speed run with 25% of the par time left")]),
("Long counts (14)",[("Bloody Hell!","mop up 10,000 splats"),("Blaze of Glory","burn 2,000 things"),("Top Brass","pick up 800 casings"),("Taking Out the Trash","pick up 1,000 pieces of trash"),("Pedestrian","leave 20,000 footprints"),("Blood Soaked","spill 100 dirty buckets"),("Need a Hand?","35 hands out of the bucket machine"),("Bins? Limbs!","75 surprises from the bin machine"),("First Aid","50 medkits put back"),("The Nose Knows","two hours with the sniffer"),("Chew on This!","100 things into sand traps"),("Disintegrator","500 things fried with the welder"),("Not Quite a Lumberjack","200 things into the wood chipper"),("We're Gonna Need a Bigger Tank","500 things to the sharks")]),
("Accidents and pranks (11)",[("Big Banger Burnout","burn the radio"),("Who's for Dinner?","get eaten"),("Thunder Candle","blow yourself up"),("Janicide","blow up a colleague"),("Pass The Torch","take a lit flare from a colleague"),("Lost in Space and Time","be swallowed by a crack in space-time"),("Blood in the Water","swim with the sharks"),("Death From Above","stand under the orbital beam"),("Double-Oh Dumbass","start the death ray"),("Locked In","lock a colleague in a cell"),("Bloody Incompetent","leave Santa's place worse than before")]),
("Side tasks (12)",[("Clean Freak","clean your own office"),("Tower of Babel","stack ten stools"),("Bring the Thunder","take the special radio from the mine into another level"),("Plague Bearer","carry a goo jar to another level and infect something"),("Master of the Beats","switch off the radio while it plays loud (solo)"),("Back From Whence It Came","destroy the horror-house radio"),("The Day the Funk Died","burn the Santa radio"),("Teeth for Tunes","feed the Vulcan radio to a shark"),("Orbital Bang-bardment","hit a radio with the beam"),("Cat-astrophe","hit the villain's cat picture with the beam"),("Christmas Crisis Corrected","clean Santa's place without breaking Christmas things"),("Sanitized Earth","clean it and destroy every Christmas thing")]),
("Collections for the office (20)",[("Identity Theft","bring home 30 name chips"),("Head Hunter","one head of each of the 5 species",1),("Eggregious","3 painted eggs"),("Keep It Secret, Keep It Safe","all 13 hidden collectibles"),("Bob's Legacy","find Bob"),('"Red Keycard"',"open Bob's secret store"),("The Shimmering","the axe"),("Harroween","white mask and butcher knife"),("Bad Dreams on Helm Street","clawed glove"),("Thursday the 12th","mask and machete"),("Never Put It On","the ring"),("Wicked Unliving","chainsaw, shotgun, cursed hand, evil book"),("St. Nick's Boomstick","Santa's shotgun"),("The Red Nose Knows","the reindeer nose"),("Rooks Kept","figurines of the makers' chess game"),("Ballistic Weaponry","toys of the makers' old weapon mod"),("Head Hunter","7 elf heads",0),("Santa Hats Must Die!","burn 50 Santa hats"),("Mr. Two Million Dollars","22 bundles of money"),("Audacious Oddities","10 collectibles of the Vulcan lair")])]
out=[]
out.append("## Achievements\n")
out.append("All 85. Share of owners: Steam's public page for the 26 it shows (read 2026-12-25); the rest marked \"w\" from WeMod, which rounds and runs a few points off Steam (read the same day).\n")
out.append("**Clean one level (22):** "+"; ".join(f"{n} = {l} ({s(n)})" for n,l in levels)+".\n")
tot=len(levels)
for title,items in groups:
    out.append(f"\n**{title}**\n")
    out.append("| Achievement | What it needs | Share |\n|---|---|---|")
    for it in items:
        n,d=it[0],it[1]
        k=0
        if n=="Head Hunter":
            # the two achievements of this name: 0 = elf heads (first in list), 1 = species
            k=it[2]
        out.append(f"| {n} | {d} | {s(n,k)} |")
    tot+=len(items)
out.append("\nThree things to learn: the most common achievement is an act of protest (burn the radio); among the level achievements the share falls from one in five to about one in a hundred; hardly anybody cleans them all.\n")
open('tmp/ach-section.md','w',encoding='utf-8').write("\n".join(out))
print(tot)
