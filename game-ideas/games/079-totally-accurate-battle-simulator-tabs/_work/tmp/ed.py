import re,sys
def ed(p,R):
    t=open(p).read()
    for a,b in R:
        if t.count(a)!=1: print(p,t.count(a),'x',a[:70])
        t=t.replace(a,b)
    open(p,'w').write(t)
ed('02-content.md',[
('| Protector | large shield, 80 gold |','| Protector | shield in front (guess from the name), 80 gold |'),
('| Halfling * | very small and cheap (50 gold), hangs on legs | news 2019-04-24; P49 |','| Halfling * | very small, 50 gold, flies face-first into the enemy and holds up big ones | news 2019-04-24; P43, P49 |'),
('| Hay Baler * | rolls a bale as moving cover; flying things push him back but do no harm |','| Hay Baler * | a bale of hay with arms and legs (P43); flying things push him back but do no harm |'),
('| Wheelbarrow * | two run with a barrow that carries a burning dragon head and push enemies away | news 2019-12-09, P43 |','| Wheelbarrow * | races about with a barrow and pushes enemies away; its dragon sets them on fire, P51 also saw tomatoes thrown | news 2019-12-09; P43, P51 |'),
('| Longship * | a crew carries a ship into the enemy; good for blocking a road | P49;','| Longship * | a crew carries the ship and flings it at the enemy; good for blocking a road | P43, P49;'),
('| Minotaur | always charges, headbutts close by | news 2019-11-06, 2020-11-11 |','| Minotaur | always charges, head down; headbutts close by | news 2019-11-06, 2020-11-11; P552 |'),
('| Dragon | a cloth dragon carried by several people that breathes fire |','| Dragon | a long dragon carried by several people that breathes fire |'),
('| Monkey King * | the boss, makes copies of himself; about 2,000 gold (N252) | news 2021-02-12, 2021-02-24 |','| Monkey King * | thrusts forward and makes copies of himself; 2,000 gold (N252); N146 and P123 find him too weak for that | P552; news 2021-02-24 |'),
('| Candlehead * | carries fire on the head | news 2019-11-01 |','| Candlehead * | fire on the head (guess from the name) | news 2019-11-01 |'),
('| Vampire * | turns into a bat, bites and drinks life;','| Vampire * | becomes a quick bat, bites;'),
('| Quickdraw * | very quick revolver |','| Quickdraw * | quick shooter |'),
('| Lasso * | catches and drags |','| Lasso * | throws a lasso that also hurts |'),
('| Miner | digs with a pick, has an explosion |','| Miner | makes an explosion |'),
('| Gatling Gun | quick firing gun on wheels |','| Gatling Gun | gun that fires quicker and quicker |'),
('| Blackbeard | giant pirate |','| Blackbeard | pirate with special eyes |'),
('| Banshee | a wailing woman (what it does: not found) |','| Banshee | what it does: not found |'),
('| The Introduction | first steps; includes','| The Introduction | very simple levels that teach the game (P466), units limited; after it all are open (N611); includes'),
('| The Adventure | includes','| The Adventure | funny levels without hard strategy (P466); includes'),
('| The Challenge | all groups allowed, for many too easy (N558) |','| The Challenge | much more thinking needed (P466); all groups allowed, for N558 too easy |'),
('There are more than 100 levels (N558)','In a campaign of one group you get this group in the middle and learn its strong and weak sides (P466). Nothing joins the levels; they are "just a sequence of challenges with goofy names and goofier battles" (P43).\n\nThere are more than 100 levels (N558)'),
('The free alpha of 2016 had units','The closed alpha of 2016 went to people who had ordered the makers\' game Clustertruck before its release; the open one came in November 2016, and P799 sees the Legacy group as a memory of it. That alpha had units'),
])
ed('01-gameplay.md',[
('| Balloons lift |','| Terrain counts | roads, pits, stairs and walls lead or stop the bodies; every few levels the ground is the riddle | P552, P46 |\n| Balloons lift |'),
('hang on walls and trees (N386)','hang on walls, stairs and trees (N386, P46)'),
])
ed('03-progression-and-economy.md',[
('All normal units are free to use in the sandbox from the first minute, and even in The Challenge','Only The Introduction limits the units; after it all normal ones are open (P17, N611, N682), and even in The Challenge'),
])
ed('09-what-players-disliked.md',[])
t=open('09-what-players-disliked.md').read()
i=t.index('### 11. '); t=t[:i]+t[i:].replace('30 of 1,000','32 of 1,000',1); open('09-what-players-disliked.md','w').write(t)
