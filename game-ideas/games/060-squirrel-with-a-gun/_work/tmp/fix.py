import os,sys
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')
E={}
def rep(f,old,new): E.setdefault(f,[]).append((old,new))

f='10-similar-games.md'
rep(f,"| Goat Simulator | 2014 | Animal chaos | 90 % of 30,370 | 62 | 6.59 |","| Goat Simulator | 2014 | Animal chaos | 90 % of 30,370 | 62 | 9.99 |")

f='02-content.md'
rep(f,"four Varmint bunkers | See section 6 |","four Varmint bunkers | See sections 3 and 6 |")
rep(f,"above it dozens of floating platforms held by nothing. New: diving, height.","above it dozens of floating platforms held by nothing. New: diving, height. The giant buttons on the road to the last boss stand in Wet Streets (see Agency Tower).")
rep(f,"New: several giant buttons spread over the zone; pressing all opens the door to the quadcopter. A door by the pool carries a row of round lamps (`096`), probably this one with one lamp per button (guess). The zone card asks for 4 golden acorns, 2 wedges, 6 pieces of clothing and 1 filter (`101`).",
"""A door by the pool carries a row of round lamps (`096`), perhaps the quadcopter door with one lamp per button (guess). The zone card asks for 4 golden acorns, 2 wedges, 6 pieces of clothing and 1 filter (`101`).

**The road to the last boss.** All the giant buttons have to be pressed to open the door to the quadcopter. The one guide that says where puts them in Wet Streets, the area reached by boat from Tough Streets (PC Invasion, reprinted by Prima Games). No guide gives their number; a player counts about five: "you need to press (5?) buttons to open up the boss fight" (N457). There is also a helium puzzle: "If you miss something like how to start the helium puzzle, you're going to have a hard time" (N457). How it starts and works was not found (saved guides, reviews, patch notes, web searches on 2026-12-25). Unloading the area, for example by going into "the house in the hill", "RESETS the ENTIRE Tower level, balloons and all" (N166); the balloons are probably part of the helium puzzle (guess).""")
rep(f,"(both by rocket). Pictures `083` to `085`, `100`.\n",
"""(both by rocket). Pictures `083` to `085`, `100`.

### Big Tree (Ratatoskr update, December 2024)
The town thrown into a cyclone round the Golden Acorn Tree; the patch notes call it a "Super Platforming Challenge". Part of the post game (P169). Layout: a long climb over debris in the sky: torn house walls and roofs with green umbrellas as steps (`087-big-tree-broken-houses.jpg`), the flipped yellow house and the Spicy House, inflatables with a springboard, a water slide into a giant block of water, a rainbow bridge, lava frozen in high splashes (`088-big-tree-burning-trees.jpg`), hamster wheels (patch note, March 2025) and cacti to climb (P223). Goal: reach the top and beat Ratatoskr on a mirror floor (`090`, `091`). New: climbing is the main task, a rainbow car waits for the bridge (Steam news, June 2025), agents attack on the way, checkpoints are far apart (N279, P216).

| Golden Acorn | Needs | How (Steam guide 3528028890) |
|---|---|---|
| Inside O' The Flipped Yellow House | any gun | Outside the flipped yellow house, jump on the umbrella on the left and follow the path |
| Under The Spicy House | any gun | Outside the Spicy House, jump on the umbrella on the left and follow the path |
| Shotgun Door Drop | shotgun | At the house you reach, shoot the floor |
| All Six Shots | revolver | At the western end, reach a table with the revolver: six perfect shots |
| Diving Board Detour | nothing | On a springboard in the middle of the inflatables |
| Dive Into The Big Water Block | nothing | After a water slide you are inside a big block of water; reach the bottom without falling |
| Gold Agent Sniper | sniper rifle | Kill all the agents |
| Joggers On The Rainbow Bridge | car | Run over all the joggers on the rainbow bridge |
| Bifröst Bullseye | any gun | On top of the rainbow bridge, look down, jump and take it with the help of a gun |

### Relativity Bunker (Gravity Gun update, April 2025)
You get in through an "entry pod" and receive the new gun there (Steam news); where the pod stands in town was not found. Layout, pieced together from the guide's notes: a side room near the spot where you take the gun, a lava room behind the first door, a lesson in the repulsion force with platforms, and before the last door a place where agents are thrown at targets, with a bridge; metal sheets hang on a wall. Goal: a course "to master the new movement tricks introduced with the weapon" (GameGrin). New: a gun that pulls, holds and throws, and pushes the hero off surfaces. No picture of it in our set.

| Golden Acorn | Needs | How (Steam guide 3528028890) |
|---|---|---|
| Demon Core-ner | gravity gun | With the gun taken, go back and into the room at the side |
| Hanging High In The Lava Room | gravity gun | Behind the first door; the acorn is on top, use the umbrella and the gravity gun |
| Behind The Frosty Glass | gravity gun | In the repulsion lesson, get onto the platform with the gun's help |
| Bottom Bunk-Bridge | gravity gun | Before the last door, where agents are thrown at targets, go under the bridge |
| Sheet Metal Wrecker | gravity gun | Destroy the metal sheets on the wall "with everything you have" |

Also there: the Radioactive fur (in the side room, pull a big screwdriver out of a metal sphere with the gravity gun; guide). Fault: agents' bodies can pass through the metal sheets, so the fifth acorn cannot be had (pinned fault thread on Steam; N573).
""")
rep(f,"**Big Tree**: climb through a storm of broken houses, 9 GA: Inside O' The Flipped Yellow House, Under The Spicy House, Shotgun Door Drop, All Six Shots, Diving Board Detour, Dive Into The Big Water Block, Gold Agent Sniper, Joggers On The Rainbow Bridge (car), Bifröst Bullseye. Boss. Outfits:",
"**Big Tree** (section 3): climb through a storm of broken houses, 9 GA, boss. Outfits:")
rep(f,"**Relativity Bunker**, 5 GA: Demon Core-ner, Hanging High In The Lava Room, Behind The Frosty Glass, Bottom Bunk-Bridge, Sheet Metal Wrecker. Radioactive fur",
"**Relativity Bunker** (section 3): 5 GA. Radioactive fur")
rep(f,"After it, one gravity-gun spawner in each district |",
"""After it, gravity-gun dispensers in the town: the patch note says "3 gravity gun dispensers will become available in each of the the 3 neighborhood regions", which reads as three in each |""")
rep(f,"the fifteenth filter; exact prices of every gun. Searched: Steam guides and forum, press on the update, patch notes.",
"the fifteenth filter; exact prices of every gun; the number of giant buttons and the workings of the helium puzzle; where the Relativity Bunker's entry pod stands. Searched: Steam guides and forum, press on the updates, patch notes, reviews, and for the last two points the web.")

f='01-gameplay.md'
rep(f,"One key slows time, tints the edges of the screen orange and purple (`049-slow-time-grenade-blast.jpg`) and pushes back people and things close by;","One key slows time and pushes back people and things close by;")
rep(f,"If you are hit in slow time, you also tumble in slow time (N76).","If you are hit in slow time, you also tumble in slow time (N76). The screen probably turns orange and purple at the edges meanwhile (guess from one uncaptioned picture, `049-slow-time-grenade-blast.jpg`; no source names a tint).")
rep(f,"- **Reset:** dying, changing zone or loading restores windows, doors, agents, balloons and people. What you bought or collected stays.",
"""- **Reset:** dying, changing zone or loading restores windows, doors, agents and people, and at the Tower its balloons too (N166; probably those of the helium puzzle, guess). What you bought or collected stays.
- **The road to the last boss:** giant buttons in Wet Streets, reached by boat, open the door to the quadcopter (PC Invasion guide); their number is not given (a player counts "(5?)", N457). A helium puzzle also waits in that last zone (N457); how it works was not found. See `02`, Agency Tower.""")
rep(f,"(red-light-green-light, giant stone squirrel, rat cage). Looked in","(red-light-green-light, giant stone squirrel, rat cage); the number of giant buttons before the last boss and the rules of the helium puzzle. Looked in")

f='04-art-and-look.md'
rep(f,"| Slow time | Violet and orange rim, smoke trail stays in the air |","| Slow time (guess: read from one uncaptioned picture; no source names a tint) | Violet and orange rim, smoke trail hanging in the air |")

f='images/index.md'
rep(f,"Slow time: the picture turns purple and orange, agents fly through a shower of sparks, the squirrel holds a grenade launcher in tall grass. | A colour change of the whole picture tells the player that a special state is on. |",
"The picture is tinted purple and orange, probably slow time (guess, as is the file name; no source names a tint); agents fly through a shower of sparks, the squirrel holds a grenade launcher in tall grass. | If the tint is slow time (guess): one colour change of the whole picture tells the player that a special state is on. |")
rep(f,"white toilet from which acorns jump. |","white toilet with two acorns jumping out; in front the squirrel with a black gun, beside it the arc of bullets and three yellow reload wheels. |")

f='05-story-and-characters.md'
rep(f,"64 furs, clothes and accessories change it","more than 70 furs, clothes and accessories change it")
rep(f,"| Lure him over his own mines |","| Kill him, the only one inside the fence; a Bomb Suit spares you the mines (Steam guide) |")
rep(f,"(P676, P780, P840)","(P676, P780, P841)")

f='07-controls-and-interface.md'
rep(f,"no source we read mentions mouse or motion control.",
"""no source we read mentions mouse or motion control.

**PS5 and Switch 2 buttons: not found**, except reload on Circle (PlayStation, GamingTrend). Looked in the guides, store pages, PCGamingWiki, reviews and patch notes; a web search on 2026-12-25 gave no layout, and gofdb.com does not allow reading.""")
rep(f,"Players find the mouse better for shooting and the pad better for moving (P73).","One player finds the mouse better for shooting and the pad better for moving (P73).")
rep(f,"a new camera angle for every line. Funny and personal.","a new camera angle for every line; at least one costume also changes the title text (N457). Funny and personal.")
rep(f,"no overview of 64 pieces.","no overview of the more than 70 pieces.")
rep(f,"| Release | The first automatic save did not work; the publisher admitted the fault in answers to reviews. Players quit after an hour and lost everything (N122) |",
"""| Release | The first automatic save point did not trigger; the publisher admitted it in answers to reviews (N7, N13). Progress was lost in the first hour: "Lost my progress. Not worth repeating tutorial again." (N17, 0.6 h); another player lost all to a crash and took a refund (N51, 0.8 h) |""")

f='06-sound-and-music.md'
rep(f,"(about 71 of 1,544 reviews name it as good)","(about 95 of 1,544 reviews praise it, about 80 positive and 14 negative ones; own count by word search and reading, 2026-12-25)")
rep(f,"(P746; he dislikes the rest)","""(P746, a joke review that curses the game and says "Go play it.")""")
rep(f,"| The boss music makes the difference even for critics of the game (N428, N449, N522, N550, N563) |",
"""| Even critics of the game praise the music in general: "badass music, well chosen" (N428), "Very good music" (N449), also N522, N550, N563; N292 praises the two boss tracks (translated) |""")
rep(f,"""| My two-year-old "allways cheers" (P780) |""","""| "All the reviews about the absolutely fire sound track are completely accurate." (P780) |""")
rep(f,"About ten reviews complain, nearly all about too few or repeating tracks, not about quality.",
"About a dozen reviews complain, and a few praising ones add a reservation: mostly too few or repeating tracks (N26, N196, N268, N524, P134, P627, P769), sometimes the sound itself (N96, N384, P638, P709), once the fight track stopping and restarting (P69).")

f='08-what-players-liked.md'
rep(f,"about 66, plus 5 in negative reviews.","about 80, plus 14 in negative reviews and two more with mild praise.")
rep(f,"64 furs, clothes and accessories; some change","more than 70 furs, clothes and accessories; some change")

f='00-overview.md'
rep(f,"Humble Choice (February 2026), PlayStation Plus","Humble Choice (February 2026; reviews of that month say so, such as N451, N457 and P601), PlayStation Plus")
rep(f,"it vanished from the catalogue for a while at the end of July, probably a store fault, PlayStation LifeStyle)","at the end of July it vanished from the catalogue, probably a store fault; a return was expected, but we found no report of one; PlayStation LifeStyle, 31 July 2026)")

f='11-how-ours-could-be-better.md'
rep(f,"### 2. You always see where you land (answers 09-1, 09-10)","### 2. You always see where you land (answers 09-1)")

f='12-sources.md'
rep(f,"## Refused or missing, and what is lacking because of it\n","## Refused or missing, and what is lacking because of it\n\nRepair of 2026-12-25: web searches for the helium puzzle, the entrance of the Relativity Bunker and the PS5 and Switch 2 buttons gave nothing usable; speedrun.com (guide 5fo7r) refused again.\n\n")
rep(f,"| https://vgmdb.net/album/142492 | refused | Track list and lengths |","| https://vgmdb.net/album/142492 | refused | Track list and lengths |\n| https://gofdb.com/game/squirrel-with-a-gun-nswitch2 | robots.txt | Switch 2 options and buttons |")

bad=0; todo={}
for f,lst in E.items():
    p=os.path.join(base,f)
    raw=open(p,'rb').read(); bom=raw.startswith(b'\xef\xbb\xbf'); s=raw.decode('utf-8-sig')
    crlf='\r\n' in s; s=s.replace('\r\n','\n')
    for old,new in lst:
        n=s.count(old)
        if n!=1: print('NOT UNIQUE',f,n,old[:70]); bad+=1; continue
        s=s.replace(old,new)
    if crlf: s=s.replace('\n','\r\n')
    todo[p]=(('﻿' if bom else '')+s).encode('utf-8')
if bad: sys.exit('nothing written: %d problems'%bad)
for p,b in todo.items(): open(p,'wb').write(b)
print('written',len(todo),'files,',sum(len(v) for v in E.values()),'changes')
