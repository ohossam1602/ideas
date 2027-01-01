import re
F='/home/user/gmwork/games/088-sons-of-the-forest/02-content.md'
t=open(F,encoding='utf-8').read()
def sec(start,end,new):
    global t
    a=t.index(start); b=t.index(end,a+1)
    t=t[:a]+new.strip('\n')+'\n\n'+t[b:]
def rep(o,n):
    global t
    assert t.count(o)==1,(t.count(o),o[:80])
    t=t.replace(o,n)

# ---- top: the two marks
rep("carry °, because the English name may differ.\n", """carry °, because the English name may differ.

**How old is each statement? Two marks, learned once.** Most guides among the reviews were written in Early Access (EA, 23 February 2023 to 21 February 2024), and the makers moved things afterwards. P216 (December 2023): "They did spread the inventory items around the map a little better than they were for early release". P694 (October 2025) warns that updates change where clothes, blueprints and weapon parts lie, so that old guides are often wrong. So every table of places, items and story steps has a column **As of**:

| Mark | What it means |
|---|---|
| **EA 2023-07** | state of Early Access. The newest source that tells it is from that month; nothing later confirms it, so it may lie elsewhere today |
| **1.0+ 2025-10** | state of the finished game. A source of that month, written after version 1.0 came out on 22 February 2024, tells it or tells it again |

"(News)" behind a mark means that the makers said it themselves. A row with two marks says which part each belongs to. The column "Since" in later tables is another thing: the day something came into the game.
""")

# ---- 1
sec("## 1. The island","## 2. The way through the game","""
## 1. The island ("Site 2")

Private island of the billionaire Edward Puffton. About four times as large as the one of the first game (P162, P255, P267; P77 and P377 say five to six times). The only figure is N28's, in a joking tone: "over 9 square kilometres". You reach it by helicopter and can leave it only the same way.

| Region | What it is like | What is there | As of | Source |
|---|---|---|---|---|
| West shore | pebble beaches, orange seaweed, turtles, dead whales, sharks in the water | one of the three starts; orange rubber boat with the pistol; at the shore a body with a radio and pistol rounds, and one with the pistol rail; the cave with the rebreather | 1.0+ 2026-10; rail and place of the cave: EA 2023-07 | P34, P100, P301, P694, P955, 002-sea-turtles-on-the-shore.jpg, 003-dead-orcas-with-stun-gun.jpg |
| West and north-west woods | dense fir wood, ferns, ivy, streams, many cannibal villages | one of the starts; about three quarters of the action lies in this quarter (N393, P79) | 1.0+ 2024-08 | N393, P301 |
| Snow mountain in the middle | always snow, ice caves, an ice lake, hot springs, Solafite that draws lightning, small radar dishes, carts with snow ploughs | one of the starts; above it a small cave with supplies (P34); down the big river a small cave with tape and rope, and across the water a cave with a 3D printer and a sleeping bag (P694); hang gliders; long sled runs | 1.0+ 2025-10; cave above the start: EA 2023-02 | P34, P255, P694, News 2023-06-23, 2024-02-22, P447 |
| Golf courses | grass, ducks, a lake | round maintenance bunker C; five of the nine golf carts that P447 lists | 1.0+ 2024-11 | P447, News 2023-04-20 |
| East side | emptier; reworked with streams, waterfalls, lakes, villages and rope bridges | late bunkers, the door of the last cave, the landing place of the finale | finale: 1.0+ 2026-09; the rework: EA 2023-06 (News) | News 2023-06-23, N393, P932 |
| Cove with beached sailing boats | wrecks with beds and clothes | pyjamas lie on a sailing boat (News 2023-10-19) | EA 2023-10 (News) | News 2023-05-11 |
| Ponds and lakes | 79 ponds and 34 lakes were added on 11 May 2023 | building ground, fish | EA 2023-05 (News) | News 2023-05-11 |
| Helicopter pads | two small landing places (P447), bases of the man Jianyu whose helicopters take off | golf carts | 1.0+ 2024-11 | P447, News 2024-02-22 |
| Sea | waves, whales, sharks | rafts since January 2025 | 1.0+ 2025-01 (News) | News 2025-01-15 |

**How densely the vehicles lie:** P447 (November 2024) gives the places of 9 golf carts, 7 Knight V and 13 hang gliders; P528 (March 2025) came upon three carts in the first hours.

**Biomes:** players count forest, shore and mountain, hardly more (P255, P334, P362). Swamps, for example, are missed (P255).

**Water:** streams and lakes are for drinking, the sea is not (P100, EA 2023-07). Since June 2023 there is dirty water, see 01-gameplay.md, section 5.

**Good building places named by players:** the plain below the waterfall where the mountain start comes down (P34, EA 2023-02); an island in a lake, safe until winter (P630, P651); the shore, one step from water that cannibals cannot enter (P928); the mountain, free of cannibals but not of mutants, without water and with little wood (P300, P428); on water on posts (N504, P685). All but the first are from 2024 to 2026.

### Marks on the GPS

| Mark | Meaning | As of | Source |
|---|---|---|---|
| Purple, three "!" | trackers of your three lost teammates: one on a boat at sea, one hanging at a cliff, one under the earth | 1.0+ 2026-09 | P34, P100, N59, N710, P918 |
| Green points | hatches, bunkers, graves, supplies; the story places | EA 2023-07 | P34, P79, P100 |
| White arch | cave | EA 2023-03 | P34, P79 |
| Question and digging marks | small places added with 1.0 | 1.0+ 2024-02 | P255, P174 |
| Companion marks | Kelvin, Virginia, once they carry a locator | 1.0+ 2025-01 | P100, P490, News 2023-04-21 |
| Own marks | by placing GPS locators, made by hand or printed | 1.0+ 2024-12 | News 2023-07-20, N445 |

The screen shows less than a quarter of the island and only two zoom steps (N284, P69). Bunkers are not shown before you find a hint (News 2023-04-20). Below ground the GPS is no help: see 07-controls-and-interface.md, section 4.
""")

# ---- 2
sec("## 2. The way through the game","## 3. Endings","""
## 2. The way through the game

The order that works, with what each step gives. Steps 1 to 5 can be done in other orders; from step 6 on each place opens the next one. **Mind the column "As of":** steps 2, 3, 4, 8, 9, 10 and 11 rest in part or wholly on P34 (February 2023) and P100 (July 2023).

| Step | Place | You find | It opens | As of |
|---|---|---|---|---|
| 1 | Crash site | Kelvin, emergency pack, GPS, tactical axe, knife | | 1.0+ 2024-04 (P267, P301) |
| 2 | Purple mark at the cliff: hanging teammate | flashlight, once you cut the rope (N86); modern axe in a camp at the crossing close by (P34, P100) | caves with light | flashlight: 1.0+ 2025-10 (P694); axe: EA 2023-07 |
| 3 | Purple mark at sea: orange boat, sharks round it | pistol; its rail on a body at the shore (P100) | | pistol: 1.0+ 2026-10 (P694, P955); rail: EA 2023-07 |
| 4 | Cave on the shore | rebreather, for diving (P100, N27) | flooded caves | place: EA 2023-07; see the note below |
| 5 | Second cave ("cave B, the rope gun cave", News 2023-10-19) | rope gun; the cross is in the same cave (P100) | ravines and shafts | rope gun: 1.0+ 2024-11 (P281, P447); cross: EA 2023-07 |
| 6 | Third cave, needs rope gun and rebreather (N79, P536, P918) | the only shovel | everything that is buried | 1.0+ 2026-09 |
| 7 | Third purple mark: a grave | shotgun (P100) | | 1.0+ 2026-10 (P918, P955) |
| 8 | A dug-up hatch near a green point, not far from the cliff | a key card, first of three (P100) | the food bunker | EA 2023-07 |
| 9 | Food bunker, the "underground supermarket" | crossbow; the dining hall with the changed Pufftons and a fight (since 9 March 2023) | next place on the GPS | crossbow: EA 2023-07; scene in the hall: 1.0+ 2024-02 (News) |
| 10 | Entertainment, residential and luxury bunkers, hatches between them | further key cards; on the way the compound bow (middle), later guitar, gold mask in a morgue, revolver, chainsaw (P100) | each place leads to the next | EA 2023-07 |
| 11 | Cave D, "the gold armor/rifle cave" (News 2023-10-19) | golden armour, rifle; in 2023 also katana and golf putter at the same place (P100, N86) | the last door | armour in a cave of its own: 1.0+ 2025-03 (P447, P536); rifle: EA 2023-10 (News); katana, putter: EA 2023-07 |
| 12 | Gold room in a bunker | scene with the cube (see 05) | | 1.0+ 2024-02 (News) |
| 13 | End of a cave or bunker (which one: not found), then **all the way out again** | the recipe of the plating station. Outside you build it, lay in the armour with Solafite and hold out against a swarm (N906; N318, N444, P295, P972) | the last door | 1.0+ 2026-11; needed since 1.0 |
| 14 | Metal door with a hand print, bronze for P64 and N86, golden for N691; in the east (N393) | opens only for the wearer of the armour | hell cave | 1.0+ 2025-10 |
| 15 | Hell cave | long way with lava behind Timmy, who runs ahead (N403); big demon as boss (since 23 March 2023) | the cube | 1.0+ 2024-09 |
| 16 | The cube | a look at a golden city in another world | | 1.0+ 2026-09 (P932) |
| 17 | Landing place on the east coast | fight with the changed Jianyu (since 23 June 2023) | the choice | 1.0+ 2026-09 (P932) |
| 18 | Helicopter or backpack | endings, section 3 | | 1.0+ 2026-06 |

**Step 13 is the knot of the story.** N906 (August 2026) calls it the worst part: you get the recipe "at the end of the cave/bunker and then have to walk all the way out make the upgrade station and then fight a swarm". Nobody tells you beforehand; N318 had "zero indication that a horde of enemies would spawn".

**Steps 4 to 6 are told in two ways.**

| Who | When | What they say |
|---|---|---|
| N27, P100 | February and July 2023 | the rebreather lies free in a cave at the shore beside the start; you can have it in the first hours |
| N79 | March 2023 | rebreather and rope gun lie in two separate places, and the shovel needs both |
| P694 | October 2025 | the rebreather cave is the one most go into first |
| P918 | September 2026 | a chain: the shovel cave needs the rebreather, and the rebreather cave needs the rope gun |

P918 stands alone with the last link; whether something was changed or they came by another entrance is not known.

What is not certain: in which bunker each of the three key cards lies, which one comes first and in what order the others follow, since the sources contradict or skip it. Proven are their names: **Maintenance, Guest, VIP** (P87, P891), their colours yellow, red and purple (P100), that each opens another area (N28), and that one more guest card was placed in the morgue of the residential bunker on 9 March 2023 (News). Guides with the places exist (pcgamer.com, gamesradar.com and others, title only, see 12). A player who finds a bunker before its card must come back (P295, N79).
""")

# ---- 3
rep("""| Ending | How | What you see | Source |
|---|---|---|---|
""","""All of it is the state of 1.0+ (sources of 2024 to 2026) unless a row says EA.

| Ending | How | What you see | Source |
|---|---|---|---|
""")
rep("""flight home with Timmy and his father. Then: Kelvin in a hospital, in pyjamas, building with blocks like a child; the hero with a printed book | N403, N875, P302, P846, N507 |""","""flight home with Timmy and his father. Then a row of short pictures: Kelvin in a hospital ward for brain injuries, in pyjamas, building with blocks like a child; **Virginia on an operating table, about to have her extra limbs removed**; the hero with a printed book. **Not for ours**: see below the table | N318, N403, N875, P302, P846, N507 |""")
rep("| the game counts the days you lived | News 2023-05-11 |","| the game counts the days you lived | EA 2023-05 (News) |")
rep("""- The choice is shown badly: on the screen only a small line says that you can take the backpack, so some gave up the flight without wanting it (N350, N351, P167, P508). Once chosen it is final (P508).""","""- **The ending "repairs" the odd one.** Virginia is loved because she is as she is, and the last picture of her is the table on which her third arm and leg are to go (P846, June 2026). N318 is angry: "You don't just cut the back off Quasimodo and throw him in plastic surgery!", and asks why she could not stay the same. **Not for ours.** Clean replacement: the strange friend stays exactly as they are and is seen in a place that needs just that, for example three hands at a boat-builder's bench.
- **The choice is not understood, for two reasons.** On the screen only a small line says that you can take the backpack, so some gave up the flight without wanting it (N350, N351, P167, P508). And the eye is led to the wrong thing: N403's group of four (September 2024) saw the backpack fly up and the glowing artefact appear in its place, the only eye-catching thing in the tumult, touched it, and had chosen to stay. Once chosen it is final (P508).""")

# ---- 4
sec("## 4. Caves","**What caves look like and do:**","""
## 4. Caves

About seven on the map in February 2023 of which three mattered: rebreather, rope gun, shovel (N59, N61); N393 counts four caves and four bunkers for the story in 2024; 14 small caves and cellars came with 1.0 (News). The makers use letters.

| Cave | Place and look | Holds | Changes | As of |
|---|---|---|---|---|
| Cave A | shore; flooded passages | rebreather (guess, from P100 and the order of letters) | extension with the first "?" object on 14 September 2023; hanging cross and roots on 29 September 2023 | EA 2023-09 (News) |
| Cave B | rope gun cave; crowded with mutants (P281) | rope gun, cross | extension 19 October 2023; planks to break; a Sluggy blocks a way | 1.0+ 2024-11 (P447); cross: EA 2023-07 |
| Cave C | deep, several entrances | shovel (guess, from P536 and the order) | Sluggy; entrances reworked 14 September 2023 | EA 2023-09 (News); a shovel cave as such: 1.0+ 2026-09 |
| Cave D | gold armour and rifle; cannibal camps inside | golden armour, rifle | new on 23 March 2023; fully reworked on 19 October 2023; P279 calls the armour cave the only one worth remembering | armour: 1.0+ 2025-03 (P536); rifle: EA 2023-10 (News) |
| Cave F | not described | not found | hanging cross 29 September 2023 | EA 2023-09 (News) |
| Pick axe cave | small | pick axe | 29 September 2023 | EA 2023-09 (News) |
| Small cave | small | another "?" object | 9 November 2023 | EA 2023-11 (News) |
| Three ice caves | snow mountain, slides of ice | Solafite, supplies | extended 9 November 2023 | EA 2023-11 (News) |
| Hell cave | a long way with lava (News 2023-06-23), skeletons half turned to gold, something like an old ship or machine (N875, N250) | the cube | boss 23 March 2023, door needs more since 1.0, Timmy walks with you since 1.0 | 1.0+ 2026-07 (N875) |
| Cave after the end | not described | last artefact piece (guess) | 22 February 2024 | 1.0+ 2024-02 (News) |
| 14 mini caves and cellars, tunnels half dug by excavators | all over the map | supplies, blueprints | 22 February 2024 | 1.0+ 2024-02 (News) |

**One cave or two?** P100 and N86 (2023) found katana and golden armour in the same cave. P447 (November 2024) uses a "golden armour cave" and a "katana cave" (both translated) as landmarks. Whether these are two places today is not clear from the reviews.

""")

# ---- 5
sec("## 5. Bunkers and hatches","## 6. Other places","""
## 5. Bunkers and hatches

| Place | Look and layout | Holds | As of | Source |
|---|---|---|---|---|
| Three small hatches | look exactly alike inside | one each: an axe, a bow, a pistol (by P100's list perhaps firefighter axe and compound bow, guess) | EA 2023-02 | N59 |
| Maintenance bunkers A, B, C | layout not described. Known only as landmarks: A has a hang glider on the slope to its east; B has a cannibal village beside it with a cart and a Knight V; C lies among the golf courses | what they hold: not found | 1.0+ 2024-11 | P447 |
| Food and dining | supermarket in the earth, flooded way, banquet hall with rotten food and a countdown clock | crossbow; fight with Mr. and Mrs. Puffton and Puffies; film since 14 September 2023 | EA 2023-09 (News); hall reworked: 1.0+ 2024-02 (News) | News 2023-03-09, 2023-05-11, 2023-05-26, 2023-09-14, P100 |
| Entertainment | bar, night club, gym, spa, cinema with the Holosprings welcome film (31 August 2023) | guitar on a bar table (N430 fetched a guitar from a cave in November 2024), action camera on a dead soldier | rooms: 1.0+ 2026-02 (P295, N792); guitar, camera: EA 2023-07 | P295, P100, News 2023-07-20, 2023-08-31 |
| Residential | flats, technical flat with a cooking pot, sprinklers, surveillance room, morgue with dead cultists | gold mask, guest card, pot; a helicopter flies over when you leave | EA 2023-08 (News) | News 2023-03-23, 2023-04-06, 2023-05-11, 2023-08-31 |
| Luxury | books, vases, a bathroom blown up, many dead | opened by another way since the number pad was removed on 23 March 2023; the shotgun that lay there was taken out the same day | EA 2023-05 (News) | News 2023-03-23, 2023-05-26 |
| Security rooms | screens, files | notes | EA 2023-04 (News) | News 2023-04-20 |
| A dug-out laboratory late in the story | layout not described | second pistol; about twenty changed people that the cross can burn (February 2023) | EA 2023-07 | P100, P69 |

**Where 3D printers stand:** in a cave across the river from the small supply cave below the mountain start, with a sleeping bag and goods that come back without end (P694, 1.0+ 2025-10); in some bunkers (P656, 1.0+ 2025-09; N815, N237); in "the second cave I went into" (N27, EA 2023-02); in caves in the wilds (N88, EA 2023-04). The ink in the room comes back when you load (P34, EA 2023-02).

Late in the game one bunker holds crossbow, shotgun, pistol, explosives and plenty of rounds together (N973, 1.0+ 2026-11); which one is not said.

Bunkers are safe to sleep in once cleared (P57, P960) and beautiful, but nearly empty of enemies (P295).
""")

# ---- 6
sec("## 6. Other places","## 7. Key objects and tools","""
## 6. Other places

| Place | What | As of |
|---|---|---|
| Cannibal villages, small to large, with huts, two-storey huts, lookout towers, troughs, statues, smoke | food, bones, armour, prisoners | 1.0+ 2024-11 (P447); towers came 9 March, double huts 23 March 2023, smoke with 1.0 |
| Camps with dead people and soldiers, red and orange tents (P447) | food, tape, rope, clothes; tents serve as beds (P301) | 1.0+ 2024-11; from the start on |
| Fishing huts | planks to break, hanging skeletons | EA 2023 (News) |
| Graves | one holds the shotgun; only with the shovel (P100) | 1.0+ 2026-10 (P955) |
| Boarded cave mouths | opening them raises the loot elsewhere, claims P201 | EA 2023-11 |
| Overgrown old helicopters | story, cases: 004-overgrown-helicopter-with-skull-club.jpg | store picture, still there in December 2026 |
| Jianyu's camps | notes, his helicopters | 1.0+ 2024-02 (News) |
| Dying soldiers with red flares | point to places; die as you come | 1.0+ 2025-05 (N584) |
| Dead soldiers and workers with a locator | point to places | 1.0+ 2024-02 (News) |
| Statue places of the mud cannibals | they pray there | EA 2023-11 (News) |
""")

# ---- 7
sec("## 7. Key objects and tools","## 8. Weapons","""
## 7. Key objects and tools

Places from P100 are those of July 2023; the marks say what was told again later.

| Object | What for | Where | As of | Source |
|---|---|---|---|---|
| GPS tracker | map, marks | start | 1.0+ 2024-02 | P267 |
| Lighter, plasma lighter | weak light, fire | start; the plasma one is printed (P891) | 1.0+ 2026-09 | N920 |
| Flashlight | light, needs batteries | hanging teammate | 1.0+ 2025-10 | P34, P694 |
| Flare | thrown to light a cave. P694 throws one before fighting with the bow, which needs both hands; P565 agrees. Little light for N882; "flares blind you more than they help you" (N920) | not found | 1.0+ 2026-09 | P694, P565, P270, N882, N920; News 2025-01-15 (sound when thrown); list P87, P891 |
| Rebreather | dive; air canisters | cave at the shore | EA 2023-07; see section 2 | P100 |
| Rope gun | zip lines for you, logs, stones; reading of distance since 1.0 | cave B | 1.0+ 2024-11 | P100, P447, News |
| Shovel | dig graves and hatches; only one on the island | third cave | 1.0+ 2026-09 | P100, P536, P918 |
| Key cards: maintenance, guest, VIP | doors | see section 2 | EA 2023-07 | P87, P100 |
| 3D printer, resin | see section 13 | caves and bunkers, see section 5 | 1.0+ 2026-04 | P694, P656, N815 |
| Binoculars | see far; came 9 March 2023 | not found | EA 2023-03 (News) | News |
| Night vision goggles | came 6 April 2023, brighter since 20 April; make bow and crossbow useful in caves (P565); some call them weak (P742) | not found | EA 2023-04 (News); use: 1.0+ 2025-12 | News |
| Action camera | plays found-footage films | on a dead soldier in the entertainment bunker | EA 2023-07 (News) | News 2023-04-20, 2023-07-20 |
| Walkie-talkie | talk in co-op | start | 1.0+ 2024-02 (News) | News 2024-02-22 |
| Radio | music, can be carried, placed, given to Kelvin | camps, beach | 1.0+ 2025-10 (P694) | News 2023-07-20, 2023-08-17 |
| Pick axe | mine Solafite | its own cave | EA 2023-09 (News) | News 2023-09-29 |
| Repair tool, loot pouch, torch | repair walls; open for random goods; light and weapon | start, camps | EA 2023-04 | P87, News |
| Can opener | open tins; players searched for hours (P414, P423, N674, P569) | not found | 1.0+ 2025-10 | as named |
| Cooking pot | soups | technical flat, camps | EA 2023-05 (News) | News 2023-05-11 |
| Flask | holds only two drinks (P661) | printed | 1.0+ 2025-09 (P656) | P100 |
| GPS locators | mark places, companions | made or printed | EA 2023-07 (News) | News 2023-07-20 |
| Golf ball, putter | play on the course; also hits heads | with the katana | EA 2023-07 | P100, News 2023-09-29 |
| Guitar | play (since 11 May 2023), hit | bar (P100); a cave (N430) | bar: EA 2023-07; cave: 1.0+ 2024-11 | P100, N430 |

For binoculars, goggles and can opener guides with the place exist (title only, see 12). The red flares of dying soldiers (section 6) are another thing than the flare in the bag.
""")

# ---- 8 + 9
sec("## 8. Weapons","Add-ons: silencer","""
## 8. Weapons

Three bars show speed, damage and block (N332). None wears out (P668). As in section 7, places that carry an EA mark are those of 2023.

### Hand weapons

| Weapon | Character | Where | As of | Source |
|---|---|---|---|---|
| Combat knife | weak, skins animals | start | 1.0+ 2024-04 | P301 |
| Tactical axe | first tool and weapon | start | 1.0+ 2024-02 | P267 |
| Modern axe | fells much faster | camp at the crossing near the cliff | EA 2023-07 | P34, P100 |
| Firefighter axe | strong, slow, good block | a green point of the story | place: EA 2023-07; character: 1.0+ 2026-10 | P100, P955 |
| Machete | fast; good damage at the start for P312, weak for P955 | easy to find early (P312); P955 met it only after the pistol | 1.0+ 2026-10 | P312, P955 |
| Crafted spear | throw or stab; stab damage cut from 15 to 10 on 29 September 2023 | made | EA 2023-09 (News) | News |
| Crafted club (skull on a stick) | good to block early | made | 1.0+ 2026-10 | P955; 004-overgrown-helicopter-with-skull-club.jpg |
| Katana | best of all for P955; with gold it ends all difficulty (P912) | late; in 2023 beside the golden armour (P100, N86) | late: 1.0+ 2026-10; place: EA 2023-07 | P912, P955 |
| Chainsaw | trees and people | late | place: EA 2023-07; use: 1.0+ 2025-03 | P100, P529 |
| Guitar, putter | jokes that work | late | EA 2023-07 | P100 |
| Stun baton | stops an enemy | body in the water | place: EA 2023-07; use: 1.0+ 2024-05 (P313) | P100 |
| Torch | burns and staggers everybody early on; balanced on 13 March 2024 | made | 1.0+ 2024-03 (News) | P86, N258, News |
| Cross | burns demons; useless on others | cave B | place: EA 2023-07; use: 1.0+ 2024-09 (P406) | P69, P100, P406 |
| Head, arm, leg, skull | scare or hit. **Not for ours**: use a mask or horn | from the dead | EA 2023-07 | P100, 007-severed-head-scares-two.jpg |

### Far weapons

| Weapon | Character | Where | As of | Source |
|---|---|---|---|---|
| Crafted bow | quiet, kills common cannibals with a head hit | stick, tape, rope | 1.0+ 2025-10 | P608, P694 |
| Compound bow | stronger; weak with plain arrows but best with explosive ones | middle of the story | place: EA 2023-07; character: 1.0+ 2026-10 | P100, P955 |
| Crossbow | very strong, slow to load | food bunker, early in the story (P100). N691 (2025) found it only an hour before the end | place: EA 2023-07; character: 1.0+ 2026-10 | P100, P955, P648 |
| Slingshot | small animals, jokes | one of three bodies outside a cave | EA 2023-07 | P100 |
| Pistol | silencer, rail, light, laser | boat at sea; again in a late laboratory | boat: 1.0+ 2026-10 (P694, P955); laboratory: EA 2023-07 | P100 |
| Revolver | stronger, no add-ons, cannot be given to Virginia | late | place: EA 2023-07; character: 1.0+ 2026-10 | P100, P955 |
| Shotgun | slugs or buckshot; best against mutants; damage halved on 9 March 2023; rail moved to the side on 11 May 2023 | grave, shovel needed | 1.0+ 2026-10 (P918, P955) | P100, News |
| Rifle | scope; added 23 June 2023; praised by few, "trash" for P955 (translated) | cave D | place: EA 2023-10 (News) | News |
| Stun gun | for friends to finish the stunned one (P313) | cave | place: EA 2023-07; use: 1.0+ 2024-05 | P100; 003-dead-orcas-with-stun-gun.jpg |

""")
sec("## 9. Armour","## 10. Clothes","""
## 9. Armour

Numbers for how much each kind takes: not found. What stands under "Effect" is what players felt.

| Armour | Made from | Effect | As of | Source |
|---|---|---|---|---|
| Leaf | leaves | hides, hardly protects | 1.0+ 2025-04 | P571 |
| Deer hide | hides, cloth | not described. Later players say that hides serve only as decoration (N384, N445, P634), so whether it is still made is open | EA 2023-07 | P34, P87, P98 |
| Bone | bones, tape, rope | good first armour; the bones come from burnt cannibals | 1.0+ 2025-10 (P694) | P34 |
| Creepy | skin of mutants; since 19 October 2023 no more from common Puffies (N190); five pieces from a big demon (P447); the swarms at the plating station bring some too (N815) | disputed. In Early Access weakened far too much: a light punch breaks a piece (N155, October 2023), a finger mutant takes two at a blow (N143, August 2023). Armour health was raised for all kinds on 6 December 2023 (News). Later "the only one you'll be using" (N442, December 2024) | 1.0+ 2026-04 | as named |
| Tech | printed mesh, circuit boards, tape, battery (guess on the exact list) | how strong: not found; does not warm (P277) | 1.0+ 2024-03 | P68, P100, P277 |
| Golden or "Ancient" | found as a whole in cave D | does not break (P312), works against demons (70 % since 23 March 2023, News), opens the last door. P100 says it did not stop common blows in July 2023 | 1.0+ 2024-05 | News, P312 |
| A new kind, 13 March 2024 | not named in the news (guess: gilded) | | 1.0+ 2024-03 (News) | News |

It can be hung on racks.
""")

# ---- lines on the lists
rep("Found in cases, tents and bodies; each has warmth or comfort (P565). Kelvin and Virginia can wear their own sets (P21, P24, P490).\n","Found in cases, tents and bodies; each has warmth or comfort (P565). Kelvin and Virginia can wear their own sets (P21, P24, P490). **As of:** the names stand in command lists of EA 2023-04 and 2023-07 (P87, P98); P891 pasted the same old list in July 2026. Where a piece lies is best taken as unknown: updates move clothes (P694).\n")
rep("## 11. Food, plants, medicine\n","## 11. Food, plants, medicine\n\n**As of:** hunted meat, plants and mixes 1.0+ 2024-11 (P447); names of found food EA 2023-07 (P87, P98).\n")
rep("## 12. Materials\n","## 12. Materials\n\n**As of:** names EA 2023-07 (P87, P98); that rope and tape run short 1.0+ 2025-10 (P694).\n")
rep("## 13. What the 3D printer makes\n","## 13. What the 3D printer makes\n\n**As of:** flask, arrows, sled 1.0+ 2025-09 (P656); the rest EA 2023-07 (P98, P100, News).\n")
rep("## 14. Buildings\n","## 14. Buildings\n\n**As of:** put together from the makers' posts up to January 2025 and from players; nobody says that a building was taken out again. Dates stand where the source gives one.\n")
rep("Names in the table come from the news and the command list (P447).\n","Names in the table come from the news and the command list P447 (1.0+ 2024-11), so all named kinds are in the finished game; \"Since\" is the day they came.\n")
rep("## 16. Mutants\n","## 16. Mutants\n\nP447 (1.0+ 2024-11) lists all but Spotty, Holey and Legsy, which the makers name for 1.0; \"Since\" is the day they came.\n")
rep("| Demon | not described; the big one is red (N792) |","| Demon | human in shape and made of flesh (P974, translated); the big one is red (N792) |")
rep("| one only (N327, N708, P561) | not found |","| one only (N327, N708, P561) | not found; met in June 2024 (N327) |")
rep("| Found-footage films | first on 20 April 2023, two more on 11 May, one on 20 July 2023; total not found | News |","| Found-footage films | at least four: the first on 20 April 2023, two more on 11 May, one on 20 July 2023; one is called \"Sahara confidential\" (News 2024-02-22); total not found | News |")
rep("**Gumshoe** (all notes, 0.8 %).","**Gumshoe** (all notes, 0.8 %). N693 got the first of them with the very first film and found several more later, so its share says little.")
rep("Full recipe list; exact place of each key card; names of about six traps; number of blueprints and films; 29 achievements;","Full recipe list; exact place and order of each key card; where binoculars, night vision goggles, can opener and flares lie; whether the places marked EA still hold; what the maintenance bunkers hold; names of about six traps; number of blueprints and films; 29 achievements;")
open(F,'w',encoding='utf-8').write(t)
print('ok',len(t.split()))
