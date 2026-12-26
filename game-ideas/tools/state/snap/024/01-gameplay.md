# Slime Rancher: gameplay

Short source names stand in brackets; full addresses are in 12. "JP wiki" is wikiwiki.jp, "wiki" is slimerancher.wiki.gg. N and P numbers are player reviews. Three-digit numbers in brackets are pictures in `images/`. NB = newbucks, the money.

## 1. What you do, see and decide

You see through Beatrix's eyes. The vacpack nozzle fills the lower right of the picture. At the bottom stand four glass jars (your slots), at the lower left keys, money, a red health bar and a blue energy bar, at the upper left the day, the clock and unread mail (details in 07; picture 013-ranch-on-day-two.jpg).

Every minute asks for one of these decisions:

| Decision | What pulls each way |
|---|---|
| What do I put in my four slots? | food for the giant slime, or empty room for what I may find |
| Do I mix this slime? | two gems per meal, but one step nearer to a tarr |
| Sell now or wait? | prices move at midnight and fall when I sell much of one kind |
| Stay out or go home? | the next corner calls, hungry slimes at home break out |
| Which upgrade first? | reach (jetpack), carrying (tank), safety (high walls) or work saved (feeder, collector) |
| Where does which slime live? | neighbours in the next pen turn into tarrs when one jumps over |

## 2. The core chain

1. Feed a slime -> after a moment it drops one **plort**, a gem of its kind. Its favourite food gives two.
2. Shoot plorts into the **market** beside the house -> money at once.
3. A slime that eats a plort of another kind becomes a **largo**: about twice as tall, needs about three times the room (GameSkinny), eats both diets, drops one plort of each kind per meal, four with a favourite food (Siliconera).
4. A largo that eats a third kind becomes a **tarr** and starts eating slimes, hens and you.
5. Money buys pens, tools, land; plorts also pay for gadgets, requests and gates.

Rule 3 is the reward and rule 4 the price of the same act. Nothing else in the game is as easy to explain and as full of results.

## 3. The tool

| Action | Rule |
|---|---|
| Vac (hold) | pulls loose things in a cone towards you; small things go into slots, large ones (largos, crates, tarrs, toys) stick to the nozzle, one at a time, and turn see-through so that you can see past them (TV Tropes) |
| Shoot | fires one piece of the chosen slot; hold to fire on, and the rate climbs the longer you hold when you sell, empty a collector or fill a feeder (since 0.3.0) |
| Slots | 4; each holds one kind; 20 pieces at the start, 30, 40, 50 by upgrades, 100 at club rank 20 |
| Water | own fifth slot after buying the Water Tank (350 NB); refill at any pond or spring |
| Pulse wave | from day 4, 350 NB; pushes slimes away, 20 energy each (JP wiki); only slimes, not things |
| Jetpack | 350 NB; hold jump in the air; keeps you a little above jump height and drains energy fast; Air Drive (500 NB) saves 20 % |
| Sprint | on the ground only; Dash Boots (from day 3, 350 NB) halve the cost |
| Torch, map, radar | F, M, R on PC; the radar only shows where the house is (JP wiki) |
| Gadget mode | T; you can place, turn and take away gadgets, but not vac or shoot |

What a shot does depends on the target: a carrot into a garden post plants it, into an open mouth feeds it, into a feeder stores it, into the sea throws it away. There is no "use" menu for things. That is why the controls can be learnt in a minute.

**Physics.** Every slime, fruit and gem is a real bouncing body (Unity PhysX). Slimes squash, roll down slopes, push each other, land on your head. Stacking was not planned: hungry slimes looking for food in a tight pen climbed on each other, and the developer kept it (TV Tropes). Slimes cannot eat or drop plorts for about 3 seconds after being shot (TheGamer speedrun guide). You can stand on them, and use one as a springboard.

## 4. Your body

- 100 health and 100 energy at the start; upgrades to 250 each, 350 health with the club (JP wiki).
- **Health** comes back by itself, quickly, after a few moments without damage (TV Tropes).
- Damage comes from rock and crystal spikes, explosions, radiation, feral bites, tarrs, hot crystals, burning ground and overcharged quicksilver slimes. No source names fall damage.
- **Radiation:** near rad slimes a green meter fills to 100; after that you lose 10 health at a time (wiki). The picture splits into colours as a warning (028-radiation-splits-the-picture.jpg).
- **Slime Sea:** falling in means instant knock-out. Fresh water is safe and you can swim (TV Tropes).
- **Knock-out:** you are not dead. At least 12 hours pass and you wake up in the house at 6:00, so a knock-out after 18:00 costs the whole next day as well (TV Tropes). What was in your slots is lost, also in Casual mode (N982, P520). If you own the Docks, food from a sea accident is washed ashore there, slimes and plorts are not (TV Tropes). In Rush mode it costs 10 % of the money and a minute.
- Energy comes back only after a short wait; about five seconds, says one complaint (P769). Beatrix never needs food or sleep.

## 5. Time

One day is 24 real minutes: one second is one game minute (TV Tropes; CGMagazine).

| Clock | What happens |
|---|---|
| 0:00 | market prices change |
| 5:00 | a new gilded ginger grows in the Glass Desert; the old one is pushed out and rots after 12 hours (TV Tropes). Since version 1.3.2 the patch notes speak of two places a day |
| 6:00 | you wake after sleep or knock-out; phosphor slimes fade in the light |
| 12:00 | a new request of the day (Range Exchange); on day 7 the letter of the 7Zee club |
| 18:00 | phosphor slimes come out; more dangerous wild largos; tarrs need about twice the water |

Sleeping only moves the clock to 6:00. The ranch goes on without you, so sleeping with empty feeders makes trouble. Extractors work, crops ripen and slimes get hungry while you are in another zone; drones work only well while you are near (several players: N248, P991).

## 6. How slimes behave

### Rules for all

- **Hunger:** 4 to 5 pieces of food a day (TV Tropes); one guide keeps 11 largos fed with 24 pieces a day, a little over two each (Almar). They turn towards food, hop to it and jump at food in the air.
- **Stacking:** only pure slimes stack, largos cannot; some spawn already stacked (wiki).
- **Agitation** is a hidden value from 0 to 100 %. It grows with hunger and with tangle pollen, and sinks with food, toys (most with the favourite one) and music boxes. The face shows it, from an open laugh to a thin line to angry brows (019-tabby-slimes-and-a-pink-slime.jpg, 034-feral-largos-behind-a-skull-sign.jpg). Agitated slimes jump more, stack, steal and use their special power more often.
- **They never starve.** An unfed slime only stops giving plorts and looks for a way out (P333).
- **Fear:** slimes fear only the tarr; they break their stacks and flee, and also flee from scarecrows shaped like one.
- **Night:** some sleep with closed eyes (seen on pictures); phosphor slimes come out.
- **Voice:** "wee" (P832), "meow" from the cat kinds (P709); feral ones lose the cute voice (patch 0.3.3).
- No ageing, no illness, no breeding, no names. New slimes come only from the wild and out of burst gordos.

### What each kind does (diet, price and place are in 02)

| Slime | Special behaviour | What you do about it |
|---|---|---|
| Pink | none, eats everything | the teacher slime |
| Rock | rolls into you, spikes hurt | collector, stay outside |
| Tabby | pounces, butts your nose, steals food it does not eat | high walls |
| Phosphor | flies; it and its plorts vanish in sunlight | cave (Grotto) or solar shield |
| Rad | ring of radiation | short visits; water stops it for a while |
| Boom | cracks glow brighter, then it explodes and throws all others about | keep it fed (up to three times as long between blasts), music box, water gives 20 s |
| Honey | its plorts smell from afar and draw other slimes | far from other pens, collector |
| Puddle | dies away from water; shy, no plorts with more than 3 others near; red cheeks | pond, 4 per pond (5 with a rubber duck) |
| Crystal | grows patches of hot spikes on the floor | water breaks them and stops new ones for 20 s |
| Hunter | invisible but for the eyes; its largos are born wild | hens ready in a slot, high walls and net, make only a few at a time |
| Quantum | throws "ghosts" of itself, one every 20 s when happy, every 5 s when angry; swaps place with a ghost from 20 % agitation on, so walls do not hold it | favourite food; water stops it for 20 game minutes |
| Dervish | rides a small whirlwind; angry ones make a cyclone that sucks things up | feed well |
| Tangle | vines reach under the wall for food and plorts; pollen makes others sneeze | distance, food first |
| Mosaic | glitters and draws others by day; hot sparks sink and set fires | feed well, water |
| Fire | burns others on touch, goes out off ash, eats only ash | incinerator with ash trough; water cools it |
| Saber | exists only as wild largos, long jumps | hens; only in The Wilds |
| Gold | flees at once, fits no slot (it can only be held at the nozzle, TheGamer); each hit gives a gold plort | always keep something to throw; feeding a gilded ginger gives 5 |
| Lucky | jingles, freezes, vanishes; fed with meat it bursts into money (100 to 300 NB, rising with each hit; TheGamer) | a hen in the slot |
| Quicksilver, Glitch | only in Nimble Valley and the Slimeulation | see section 11 |

**Feral largos** have angry brows, attack on sight and stomp with their belly. Feeding one calms it; only hunter largos turn wild again when they get angry (patch 0.5.0). The Taming Bell calms all in 25 units (Almar).

**Tarr.** Black with oily rainbow streaks and a ragged white grin. It eats anything that moves; each meal makes one more. It can grab and hold you. One splash of water stops it from multiplying, more splashes burst it into coloured shards; very big ones split first. Also: into the sea, into the incinerator, or run away, since they starve after a while. Until you own the Water Tank, throwing them into the sea is the only weapon.

## 7. Building and keeping

You cannot build freely. A **plot** is a fixed square with a post; at the post you choose one of six buildings, buy its upgrades or tear it down for 100 NB (no money back, N903). The home ranch has 8 plots, all expansions together 26, with the neighbours' lands 41.

| Building (NB) | Rules | Upgrades (NB) |
|---|---|---|
| Corral 250 | square force-field pen, open at the top; also keeps food and plorts in. 10 to 12 small slimes are calm in a low pen (P95), about 30 fit when all upgrades are there (N480); guides name 7 to 15 largos | High Walls 350, Music Box 350, Air Net 425 (tears after several hits, returns), Solar Shield 425, Plort Collector 500 (2 kinds x 100, now and then or by button), Auto-Feeder 500 (one food, 6 pieces every 3, 6 or 9 hours) |
| Garden 250 | shoot one fruit or vegetable into the post; it grows for ever, a carrot bed ripens in about a day with up to 20 pieces (wiki); change the crop for 10 | Nutrient Soil 350 (full harvest), Sprinkler 500 (twice as fast; your own water does the same), Scareslime 425, later Miracle Mix 500 (no rot), Deluxe 650 (+8 to 10 per harvest) |
| Coop 250 | hens plus one roostro lay chicks; more than 12 grown birds stop breeding; birds get old by the number of broods | High Walls 320, Spring Grass 425 (eggs x 2), Vitamizer 500 (chicks grow x 2), Deluxe 650 (24 birds, old ones taken out) |
| Silo 450 | no slimes, no water; 3 kinds x 300 per side, a button turns the slot | up to 3 more sides: 500, 575, 650 (12 kinds in all) |
| Incinerator 450 | burns all it touches, also slimes and tarrs | Ash Trough 500 (home for fire slimes) |
| Pond 450 | water, puddle slimes, kills tarrs | none found |

(Prices: JP wiki, buildings page changed 2026-05-15; GameSkinny.)

**Free range:** good players skip the pens and let 20 to 30 largos of one kind hop free in a closed expansion, with drones collecting (Steam guide 2468884970).

**Good pairs** join a meat eater with a plant eater, because gardens give far more food than coops: honey + boom (mint mango), tabby + phosphor (cuberry), pink + rock (heart beet), hunter + mosaic (silver parsnip).

## 8. Selling and requests

- **Market:** a curved board shows every plort with price and arrow. Prices move at midnight. Selling much of one kind presses its price for the next days. Details in 03.
- **Range Exchange:** since 1.1.0 you pick one of two ranchers' requests, for example 5 hen hens and 2 stony hens. New offers come at 12:00 (TV Tropes); the machine counts down the time left, 25:15 at 10:44 in picture 060, that is until noon of the next day. Reward: crates with food, plorts, materials or money, which burst open in front of the machine (060-range-exchange-machine.jpg).

## 9. Exploring

The world is eight zones around the ranch (one of them a computer copy), joined by gates, caves, bridges and teleporters. Borders are the sea and high walls, not invisible walls: "I thought I was being clever by platforming my way over a wall. Turned out the developers were one step ahead of me" (P53).

| Thing | Rule |
|---|---|
| **Gordo slime** (16 fixed) | a house-high slime that never moves. Feed it 50 pieces of its diet (pink 30; favourites count double). It swells with each piece, then bursts into 7 to 11 slimes and 2 or 3 crates, and leaves a slime key (11 of them) or uncovers a teleporter (5). Never comes back. Feeding it once marks it on the map |
| **Slime gate** | stone door, opened for good with one key; 8 gates on the way through the world and 3 vaults after the end. More gates than you need at first: a wrong choice can send you the long way (N612, N718). After the last mail a key can be bought for 25,000 NB |
| **Plort statues** | the gate of the Ruins wants 6 plorts of different kinds although you have 4 slots; four fountains in the Desert want 3 each |
| **Teleporters** | one-way ones send you home, two-way ones join fixed places, own ones are built in pairs |
| **Treasure pods** | round locked chests in green, blue and purple; need Treasure Cracker I, II, III (4,500, 9,000, 25,000 NB and a number of built gadgets) |
| **Map nodes** | one hologram per zone shows its map; the map marks your teleporters, extractors and the gordos you have fed, and only counts pods and keys |
| **Oases** | in the Desert: fill a fountain, carry its glowing water for 30 seconds, wake one of 14 dead buds; it becomes a green, storm-proof place with slimes and food |
| **Firestorm** | red sky, burning rocks and pillars of flame in the Desert; fire slimes fall out of it |

## 10. Slime Science

After buying the Lab (10,000 NB, TheGamer) plorts and materials go one way into the **refinery**. You buy plans, build gadgets in the **fabricator** and place them on fixed build sites in the world and on the ranch.

- **Extractors** (drill, pump, apiary) work 12 game hours a turn (22 before patch 1.0.1), "dance" when full and break after a few turns; a higher tier runs more turns (TheGamer). At most 6 of each kind can stand in the whole world (N914). Then you walk there and pick up the results.
- **Warp tech:** a pair of teleporters costs 25 plorts of its colour plus materials, a warp depot 20. Picking up one end destroys both (N914).
- **Drones** (since 1.3.0): choose target, source, destination, such as "plorts, collectors, market". They stay in one expansion, two stations per expansion, cannot use warp depots (TV Tropes), and stop after about a day until you splash them with water. Advanced drones do two jobs.
- **Gordo snare:** put bait in and sleep; next morning a gordo sits there, of a kind that eats the bait or a pink one. One use only.
- **Utilities:** med station, water turrets, spring and dash pads, slime baits, taming bell and more; what each does and costs stands in 02, section 7.

## 11. The three side games (each opens after a favour for a neighbour)

| Place | Rules | Pressure |
|---|---|---|
| **The Wilds** (Ogden) | search islands for kookadoba fruit; shoot spiny balls into "crackers" for about 5 each; arrival at one of 4 random places, 2 or 3 exits open after a while; no map | packs of feral saber largos |
| **Nimble Valley** (Mochi) | race vacpack with 100 charge; shoot sparks at silver slimes, their plorts fly to you; light rings add time; three power-ups: thunderclap, static clinger, slooow field (086-nimble-valley-race.jpg) | a clock of about a minute that you keep alive |
| **Slimeulation** (Viktor) | a computer copy of the Range with mistakes; find slimes with a flat face, trees or rocks that do not belong, spray them, vac the glitch slimes; carry them to the exit as bug reports | after some time tarrs hunt you; each bite costs 3 or 4 glitch slimes |

They are good because each turns the same two buttons into another game (search, race, spot the mistake). They are weak because their prizes come after the player needs them (N914, P821).

## 12. Modes, difficulty, winning, losing

| Mode | Rules |
|---|---|
| Adventure | all rules above |
| Casual (since 1.1.0) | no tarr, largos do not eat a further plort, ferals do not stomp. Everything else is the same. Loved by parents: children of 6 and 8 panicked at tarrs (P215) |
| Rush (since 1.2.0) | earn as much as you can before the clock ends, with all vacpack upgrades and fixed prices. Runs from day 1 to noon of day 3; each finished noon request gives 6 gilded gingers and 12 more real minutes (half a game day), up to noon of day 5; a knock-out costs 10 % of the money and one minute (gameplay.tips, 2018). Selling 25 of a kind gives a bonus star. Marks at 10,000, 35,000 and 75,000 NB |

- The mode cannot be changed later in the same save (TheGamer; N847 lost ten hours of will to go on).
- **Win:** none forced. The story ends when the last note in the Desert and Casey's last mail are read; then credits, then play goes on. Rush ends with a score.
- **Lose:** impossible. The worst case is an eaten ranch and an empty pack.
- Difficulty falls over time: money makes every danger smaller (P394: "Early: see tarr, run ... Late: make tarr; not enough to do", translated).
- **Multiplayer:** none in any version. It is the most frequent wish of happy players (about 143 of 996, own count).

## 13. The first 15 minutes, step by step

(from TheGamer, Almar, Kinglink, BlueStacks and pictures 009, 010, 012, 013, 014)

1. Title picture with Beatrix, live slimes hop beside her. New Game: choose the mode. A short text tells that Beatrix slept one year on the way here (P379).
2. You stand in front of a yellow dome house. 100 health, 100 energy, 250 NB, eight plots with one corral already built (TheGamer), the market machine beside the house, the upgrade machine beside the steps.
3. About five short text screens (Kinglink), "like 15 seconds long" (Popovich): vac, shoot, put slimes into the corral, collect and sell plorts. The exact wording was not found.
4. You walk through the gate into orange cliffs. Pink slimes hop and squeak. Vac: four fly in at once, plop, plop. The corner of the screen says "New Slimepedia Entry".
5. Carrots and pogofruits stand on the way; hens run about. You can fill all four slots in the first quarter of an hour (PC Gamer).
6. Back home: shoot the slimes into the corral, shoot carrots after them, mouths open, pink gems pop out. Vac them, shoot them into the market: ten NB each.
7. A hologram "H" stands by the path: Hobson's first note, "The name's Hobson Twillgers: rancher, explorer, and the former owner of this here ranch" (read on the screen: 010-first-hobson-note-and-slimepedia-card.jpg).
8. First purchase: a second corral or a garden (250 NB each, JP wiki).
9. Rock and tabby slimes in the next valley: new diets, 22 NB per plort (JP wiki).
10. A plort of the neighbour rolls into the pen: the first largo is born, mostly by accident.
11. Over a wooden bridge sits the pink gordo. The player who feeds it out of curiosity gets the burst, a key and the question what it opens.
12. Dusk at 18:00: huge moon, blue-violet land, glowing phosphor slimes. Three kinds in one place now: the first tarr is likely tonight (017-tarrs-on-the-ranch-first-night.jpg shows one on day 1 at 23:36).

## 14. How the game teaches

- **By objects, not lessons:** carrot next to slime, giant slime next to a fruit tree, gate with a key-shaped hole.
- **Slimepedia:** every new thing makes a card with a joke; the full entry has "Slimeology", "Rancher Risks" and "Plortonomics" (what earth people do with the plort). Diet is also shown when you aim at a slime.
- **Radio-like letters** from other ranchers explain the big systems when they open.
- **Loading tips.**
- **What it does not teach** (complaints): how pods open, what the Lab is good for, which gate to open first, how drones need water, that pens need high walls. Such things were "never explained" (N336), and that is behind most guide searches (Kinglink, CGMagazine).

## 15. What creates feelings

**Tension**
- A black shape with a white grin among your pens at night while the tarr music plays, hard on the nerves on your own ranch (P220), and the water slot is empty.
- Jetpack over the sea with the blue bar at its end.
- A jingle or a sparkle behind a rock: lucky or gold slime, it will be gone in a moment, and there are only carrots in your slots.
- "That feeling I left the oven on" (N187): are they hungry at home?

**Laughter**
- "Watched a phosphor slime pick up a pink slime, carry it out over the vast expanse of ocean, and dive bomb them both into the water" (P31).
- "Do not put 300 pink slimes into one corral. They will get hungry They will break out They will steal all your crops." (P852)
- A tabby butts you with its nose. A boom slime blows up and is dizzy itself.
- The happiest face in the world on something you have just shot from a cannon. "THEY ARE ALWAYS HAPPY" (P235).

**Satisfaction**
- The sound chain: "from the 'ah' noises the slimes make to the sound of carrots being pulled out of the ground, is perfect" (P265).
- The gordo that grows with every carrot until it bursts into stars, slimes and boxes.
- Selling: the shots get faster and the number runs.
- Each upgrade can be seen: higher walls, a net, a feeder; "almost every upgrade has a asthetic associated with it" (P19).
- Landing on a ledge you should not have reached and finding a pod there.

**Calm**
- Nothing waits for you with a sword. "The game can be played at your own pace" (P184).

## 16. Small tricks players found

Feed gordos before building a big ranch; throw surplus food to them. One caught slime is enough: its plorts turn others into largos. Shoot a slime under your feet and jump off it. Hoard plorts in a silo and sell on a high day. The Moss Blanket gate can be flown over with the jetpack, but without one you may be shut in there (N84). Deliberately make a tarr to be rid of feral largos (TV Tropes).
