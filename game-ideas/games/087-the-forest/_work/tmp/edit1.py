import sys,os
R='/home/claude/gmwork/games/087-the-forest/'
def ed(f,pairs):
    p=R+f; s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        n=s.count(a)
        if n!=1: print('NOT DONE',n,f,'|',a[:90]); continue
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8',newline='\n').write(s)

ed('01-gameplay.md',[
# table of plain rules
("## The body\n","""## The plain rules in one table

What everybody who has played takes for granted. Details stand in the sections named.

| Question | Rule | Source |
|---|---|---|
| How does a game begin? | plane crash (Space skips it), always the same map, but another landing place each time | P1, P95, P630, N955; news, 2014-07-26 |
| What saves? | only you, by hand, at a shelter, hut or bed you built, or on the yacht; no sleep is needed for it; there is no automatic saving; not behind the laboratory door | P298, P326, N973; news, 2014-08-27, 2016-12-15 |
| What does sleep do? | skips part of the night, safely; refills energy; see "Time" | N357, N965, P8 |
| What wears out? | armour, fires, torches, batteries, fuel, buildings under attack; never a weapon or tool; see "What is used up and what lasts" | see there |
| How much can be carried? | a fixed number of each thing, whatever else is in the bag; no general chest at home; see 02, "Storing" | N540, N545, N773 |
| Where does food come from? | suitcases and crates, hunting, berries, own beds of plants; see "The body" and 02, "Gardens and cages" | P477, P436 |
| Can the difficulty be changed? | not in the menus once the game has begun; the typed console can do it | P722, P493 |
| What is lost at death? | alone: the time since the last save. Together: backpack until fetched, map, body values; see the table above | P345, N973 |
| How do others join? | by invitation, public list or own server, before the game is loaded; see "Playing together" | N905, N736 |
| When is it over? | when one of two endings is chosen; the second lets you play on. With the typed permanent death or the third fall in hard survival it is over at once | N458, P282; news, 2016-06-09 |

## The body
"""),
("| First knock-out by enemies, alone | cannibals drag you off; you wake hanging upside down in a cave, the one with the map and the compass | P345, P254, P596 |",
 "| First knock-out by enemies, alone | cannibals drag you off; you wake hanging upside down in a cave, the one with the map and the compass; nothing is lost, you walk out \"with all your stuff\" | P345, P254, P596, N679 |"),
("| Co-op, further loss | the map turns white again, strength and athleticism fall back to the start | N973, N722, N905 |",
 "| Co-op, further loss | the map turns white again, strength and athleticism fall back to the start; weapons lose their upgrades (told in 2016 and 2024); whoever falls again at the plane may do so in front of waiting enemies | N973, N722, N905, N751; N152, N778; N682, N793 |"),
("since May 2017 it climbs back slowly instead of at once (news, 2017-05-18) |","since May 2017 it climbs back slowly instead of at once, in hard mode slower still (news, 2017-05-18) |"),
("Food rules in short: raw meat spoils; meat over a fire must be eaten from the fire and cannot be carried cooked (N540, N812); meat hung on a drying rack can be carried and keeps (news, 2016-08-18).",
 "Food rules in short: raw meat spoils and turns green in the bag (P254); meat over a fire must be eaten from the fire and cannot be carried cooked (N540, N812), and it burns if left too long, which lowers its value (N605); meat hung on a drying rack can be carried and keeps (news, 2016-08-18), but nothing shows when it is ready, and it looks like raw meat (N540, N837, N793). To eat, drink or cook, the key is held, not tapped (news, 2015-07-29)."),
(" Gardens: picking herbs and berries sometimes gives a seed (P254, P282); R chooses the kind (news, 2017-03-23); the plant grows with time, so waiting before the harvest pays (news, 2015-10-23); mushrooms grow only in gardens built in caves (news, 2017-09-08). Cannibals trample beds on the ground, so players put them high (P674, N306). Accounts of the yield differ: P436 gets seeds back and hardly needs other food, N682 got none back.",
 " Food can also be grown: see \"Gardens and cages\" in 02."),
("| unboiled pond water hurts (P253, P477);","| unboiled pond water hurts (P253, P477; in 2016 it only made the hero groan, N175); a pot held out in the rain fills with clean water (news, 2015-03-17; P640); since November 2017 boiled water can go into the waterskin (news, 2017-11-18);"),
("| 1 | one or two thin scouts, sometimes minutes after waking | N138, N49 |",
 "| 1 | as long as there is only a tent and a fire: one cannibal a night, two or three at most (N138); with bad luck the first attack comes within two minutes of waking (N49, 2014) | N138, N49 |"),
("## Caves\n","""## What is used up and what lasts

| Thing | Rule | Source |
|---|---|---|
| Axes, clubs, katana, bows and all tools | never wear out, never need mending | N527, N536, P326 |
| Spears, arrows | can be picked up again; arrows vanish if the animal is skinned first; a fire or poison arrow comes back as a plain one | P282, P627 |
| Armour | each hit eats a piece; it is remade, not mended | N965, N536, N303 |
| Torch | burns out; each lighting needs new cloth | N502, P282 |
| Lighter | goes out by itself, but never runs empty | N502, N465 |
| Flashlight, chainsaw | batteries, fuel | P282, P253 |
| Fires | leaf fire and bonfire burn out, the stone pit does not; see 02, "Buildings" | P627 |
| Leaf shelter | good for one day only | P345 |
| Buildings | stand for ever unless something hits them | news, 2015-06-04 |

**Mending** concerns buildings alone. Since version 0.53 it takes the repair hammer (recipe in 02): walk up and strike the damaged piece until it is whole (news, 2017-01-19). The strokes cost nothing (P326), but logs that were knocked off must be brought again (news, 2015-07-29).

## Caves
"""),
(" Weapons and tools, on the other hand, never wear out (N527, N536, P326).",""),
("Sleep skips the night, and the sleeper is safe: enemies near by do not attack and are gone in the morning (N357, N965). But it only works when the hero is tired enough, the hour of waking cannot be chosen (N965), and there is a waiting time after each sleep, which drifts away from the real night (N302, N629, N533). In co-op all must lie down at once (news, 2016-01-21). Saving is a separate act at any shelter or bed.",
"""

**Sleep** is the most important rule of all, and the game does not explain it:

1. **Who sleeps is safe.** Enemies near by do not attack and are gone in the morning (N357, 2018; N965, 2026). In the early versions sleepers did wake to a siege (P37, 2014; P119, 2015). So "defend your base at night", as the store text has it, hardly ever happens: one lies down instead (N357).
2. **It is not always allowed.** The hero must be tired enough (N965), and after each sleep a waiting time runs, whose length is shown nowhere (N837). One player reckons it at a day and a half, so that only every second night can be skipped (N933); on the first day it ends when the first night is nearly half over (N1000). It drifts away from the real night (N302, N629, N533).
3. **It lasts a fixed time.** The hour of waking cannot be chosen (N965); who lies down early wakes in the middle of the night (N955, N837).
4. **It is hardly needed.** Energy also comes back with food; one player found no harm in never sleeping (N813).
5. **In co-op all must lie down at once** (news, 2016-01-21).

**Saving** is a separate act at the same shelter or bed; since August 2014 one can save without sleeping (news, 2014-08-27)."""),
("| Peaceful | no enemies above ground, but they are in the caves (P456), and the last fight cannot be avoided (N965); bones lie in three places only (P254), and armour is hard to come by (N965) |",
 "| Peaceful | no enemies above ground, but they are in the caves (P456, P493; N965 speaks of the boss as the only enemy). The mode is not peaceful to the end: the last fight cannot be avoided (N965). Bones lie in three places only (P254), so armour is hard to come by (N965) |"),
("| Hard | more and tougher enemies,","| Hard | more and tougher enemies that hit harder, big mutants more often and in groups, slower healing,"),
("(news, 2016-11 and 2017-02) |","(news, 2016-11-03, 2016-11-14, 2017-01-19, 2017-02-01, 2017-05-18) |"),
("(news, 2017-10-20; P282) |","(news, 2017-10-20; P282); fewer birds and turtles, and dried meat makes thirsty (news, 2017-11-18) |"),
("The setting is chosen at the start of a game and cannot be changed later (P722).",
 "The setting is chosen on the title screen at the start of a game and cannot be changed later (P722); a player who tried to go on in peaceful mode was still attacked (N686). Only the typed console changes it in a running game: `setdifficultymode peaceful`, `normal`, `hard` or `hardsurvival` (P493)."),
("- Up to 8 by invitation, open lobby or own server (P298, N599). Each starts in an own seat of the plane.",
"""- Up to 8 by invitation, open lobby or own server (P298, N599). Each starts in an own seat of the plane and sees the crash from there (news, 2016-09-08); a guest therefore may miss what the errand is (N604), and in later scenes stands beside the host who plays them (P934).
- **Joining:** the host opens a room, for invited friends only, with a password or on the public list (P139, P195, N611). Two players say that nobody can be invited or join once the game runs (N736, N905). Who drops out mostly cannot come back: the host has to save, go back to the menu and invite everybody again (N412). Playing alone in a closed room is possible, too (P277)."""),
("or use shelves (P253; news, 2015-12-22).","or use shelves (P253; news, 2015-12-22). Weapons can go over the tray since January 2017 (news, 2017-01-19). Some things pass only one at a time (N793, N751), some not at all (P253, N778).\n- **Hurting each other** is possible; one option makes it stronger (news, 2019-01-23), but the plain damage cannot be switched off by N837, while P674 says it can."),
("- **Saving:** the host's file holds the world; every other player must save as well or loses the own bag and stats (N784, N840, N973). Without the host nobody can go on (N110).",
 "- **Saving:** the host's file holds the world; every other player must save as well or loses the own bag and stats (N784, N840, N973), and by one account only after the host has done so (N889). The two files are apart: if the host goes back to an older one, the guest keeps what the guest has (N604). Without the host nobody can go on (N110)."),
("cannibals killed players during the scene with the photo (N892);","cannibals came up during the scene with the photo and killed two friends as soon as it was over (N892);"),
])

ed('02-content.md',[
("modern arrows lie in yellow crates (P627, P640)","modern arrows, stronger, lie in caves and yellow crates (news, 2017-12-15; P627, P640)"),
("There is no general chest: each store takes only its own kind, many things such as circuit boards or lizard skins can be put nowhere (N545, N560, N752, N773), a cupboard holds 12 things (N837), and what lay on it is lost when it is smashed (N752).",
 "There is no general chest, see \"Storing\" below."),
("| Upgraded spear | weak spear, 2 cloth, 3 bones | P282, P253 |","| Upgraded spear | weak spear, 2 cloth, 3 bones | P282, P253 |\n| Incendiary spear | parts not found | news, 2016-03-08 |"),
("| Machete | bushes, small trees | not found where |","| Machete | bushes, also trees, though \"not the best tool for that job\" (news, 2017-07-20); one player calls it useless (P644) | not found where |"),
("| Cannibals' clubs | can be picked up and used | from the dead (news, 2014-10-08) |","| Cannibals' clubs | can be picked up and used; slow, block very well; for one player the strongest weapon of all (N367; N536 praises block and damage); cannot be upgraded (P254) | from the dead (news, 2014-10-08) |"),
("Which number belongs to which cave is not found.","Which number belongs to which cave is not found; the makers only tell that the bodies of some lawyers lie in the depths of Cave 6 (news, 2016-04-28)."),
("Sources: news 2014-06 to 2018-12, P282, P253, P627, P640. Sizes and amounts of most buildings are not found.",
"""Sources: news 2014-06 to 2018-12, P282, P253, P627, P640. Sizes and amounts of most buildings are not found.

### Storing

**There is no chest that takes everything**, neither to build nor to find. Each store takes only its own kind. Twelve of the 1,000 negative reviews complain of this (list S01 in 12), and it is a main reason why a base seems useless (09-3).

| Store | Takes | How much | Source |
|---|---|---|---|
| Log holder, stone holder | logs; stones | a second form of each, chosen with R, takes double; plain number not found | news, 2016-08-18 |
| Log sled | logs, also up to three bodies | 12 logs | news, 2018-01-19; P596; P145 |
| Stick holder | sticks | 20 | news, 2014-08-08 |
| Bone basket, arrow basket | bones; arrows | not found | news, 2015-12-22, 2015-11-24 |
| Snack or medicine cupboard | food, drink, booze, medicine; both kinds in either since November 2016 | 12 things | N837, N545, N752; news, 2016-11-03 |
| Drying rack | meat, fish, arms and legs | not found | news, 2014-10-08, 2015-05-01 |
| Skin rack | skins of lizard, deer and rabbit | not found | news, 2016-08-04 |
| Armour dummy | armour of any kind | one suit (guess, from the word mannequin) | news, 2016-08-18 |
| Weapon rack, weapon holder, bomb shelf | weapons; explosives | not found | news, 2015-02-11, 2017-09-22 |

- **Nowhere to put:** circuit boards (N752), rope, small stones, plants (N545), clothes (P371). N560 (2021) says so of lizard skins too, but the skin rack above takes them.
- **Nothing can be laid down.** A thing that is too much stays where it was found, and what is in the bag stays in the bag until it is used, eaten or stored (N463, N464, N560, N964).
- **When a store is smashed** the goods of a cupboard are gone with it (N752); a weapon rack drops its weapons (news, 2017-06-08). One player says that cannibals go for the cupboards first (N752).
- What the bag itself holds stands in 03, "Raw materials".

### Gardens and cages

| Step | Rule | Source |
|---|---|---|
| Seeds | come by chance when herbs and berries are picked. The chance is disputed: N682 cut well over 100 marigolds without one, and got one from four aloes | P254, P282, N682 |
| Bed | wall planter, or a custom garden of any size: the bigger, the more places | news, 2017-07-06 |
| Choosing | R changes the kind of seed | news, 2016-03-08, 2017-03-23 |
| Growing | in small steps with time; "leaving plants for awhile before harvesting is a good idea". Hours or days: not found | news, 2015-10-23 |
| What grows | N773 counts three kinds, the makers name herbs, berries and, only in beds built in caves, mushrooms; there is an award for all kinds | N773; news, 2017-09-08; achievement "Green Thumb" |
| Danger | cannibals trample beds on the ground; players put them on a platform or a rock | P674, N306 |
| Yield | disputed: P436 got seeds back and hardly needed other food; N682 got none back; N773 calls it nearly useless | as named |
| Cage | a rabbit caught alive goes in; rabbits breed since February 2017, slowly, one in some hours | P253; news, 2017-02-01; N773 |

Best advice of players: blueberries, because they feed and quench and do not spoil in the pouch (P596)."""),
])

ed('03-progression-and-economy.md',[
("| Cloth | suitcases, villages | not found |","| Cloth | suitcases, villages | about 100 (N560) |"),
("## Rewards\n","""**The limits are fixed.** Each thing has its own number, and an empty bag does not make room for more of another (N540, N752, N773). Named besides the table: rope 3 and booze 5 (N545), medicine 5 (N540), four pieces of each meat (P477). Bags sewn from skins raise single numbers: sticks +10, stones +5, arrows +20 (P282). At home there is no general chest (02, "Storing"), so wealth cannot be heaped up.

**What costs nothing.** Weapons and tools never wear out (N527, N536, P326). A good axe is a gain for ever and nothing drives the player back to the forge; only armour, arrows, light and food are a running cost. N536 draws the conclusion that making simple weapons is pointless.

## Rewards
"""),
])
