# The Long Dark: Gameplay

**How to read this file.** The rules are those of Survival Mode in December 2026 (version 2.61), as far as the studio's change lists and the wikis tell; older states are named with their date. Many numbers were measured by players before the last changes, and the text says where a later change touches them. Story mode's own rules stand in section 17. Section 19 answers the first questions of a designer.

**Short names of the sources:** *news* = the studio's posts on Steam, with date; *jp* = the Japanese player wiki wikiwiki.jp/tld-jp; *namu* = the Korean wiki en.namu.wiki; *blox* = the tables of bloxodes.com; *N…/P…* = our numbers of player reviews. All pages were read on 29 December 2026 and stand with full address in 12-sources.md. The studio itself hardly publishes numbers, so most figures below were measured or dug out by players. Where two sources differ, both are given.

**The five levels** are named all through this file: Pilgrim (easiest), Voyageur, Stalker, Interloper, Misery (hardest).

## 1. The game in one paragraph

You are one person in the Canadian north after a geomagnetic storm has switched off all electricity. You see through that person's eyes. You own a little clothing and perhaps a few matches. There is nobody to talk to. You walk from house to house, take what is left, make fire, melt snow, hunt, sleep and walk on. Nothing is won. The run goes on until you die, and then its save is gone. All suspense comes from one question asked again and again: *do I have enough warmth, strength, light and load left to reach the next roof?*

## 2. Goal, winning, losing

- **Survival Mode has no end and no victory.** The game counts the days. Aims are set by the player or taken from what the game offers: a skill book, a mapped region, a feat (03), one of the tales or the trader's requests (02), an achievement.
- **You lose** when Condition, the one health bar, reaches 0 %. The usual roads there: cold, bleeding, a fall, a predator, thin ice, poisoned food, thirst.
- **Death deletes the run** (*permadeath*). Since 24 June 2024 there is **Cheat Death**: on every level but Misery one can come back up to three times and pays with lasting harm (section 16).
- **Challenges** (02) do have an end: a task, a place, sometimes a number of days.

## 3. Time

| Fact | Value | Source |
|---|---|---|
| Speed of the clock while you walk, look, shoot | 12 times real time: one game hour is about 5 real minutes, one day about 2 real hours | jp Tips; thegamerhq "two real hours" |
| Slower clock | Custom games can stretch the day to 2, 3 or more times (jp names 3 times as the slowest) | jp Tips; Steam thread of April 2019 |
| Jobs with a ring that fills (crafting, breaking wood, harvesting, reading, mending, sleeping) | the clock races: hours pass in a few seconds, needs sink by the full game hours | news 31 July 2015; N271 |
| Longest sleep in one go | 12 hours, less when the rest bar is full: one wakes up rested and can't sleep on ("Rest as a Resource") | thegamerhq; jp |
| Passing time awake | whole hours only | P188 |

So one *walks* in slow time and *works* in fast time. A 300-metre walk costs a few game minutes; making a bow costs a morning. That is why jobs are kept for storms and nights, and good weather is spent on the road. The price: hunger and thirst also run on the 12-times clock, so a deer feeds you for a few days only and needs feel too fast to new players (09, point 18).

**A day.** Dawn is the coldest hour. It stays fairly mild until about two hours after sunset and cold until about two hours after sunrise (namu difficulty). There is no clock and no compass: the status screen shows sun or moon on an arc, and the sun gives the direction (jp hints). Nights are dark in earnest; only full moon and aurora give light enough to walk or read (news 26 May 2020).

## 4. The four needs and Condition

Four round icons sit at the lower left: **warmth, fatigue, thirst, hunger** (`images/039-tired-sign-turns-red.jpg`). Each empties by itself. Arrows beside an icon show how fast it falls or rises (jp beginner). An empty need does not kill at once, it eats Condition:

| Need empty | Condition lost per game hour | Dead from full health in | What else it does |
|---|---|---|---|
| **Warmth** | about 20 % (18.75 by namu); with hypothermia about 40 % | about 5 hours; under 3 with hypothermia | the only need that kills within one walk; starts the clock for hypothermia and frostbite |
| **Thirst** | about 2 % (2.08) | 2 days | - |
| **Fatigue** | about 1 % (1.04) | a little over 4 days | no sprint, sprains, carrying limit halved |
| **Hunger** | about 1 % (1.04) | a little over 4 days | resets the Well Fed bonus |

(namu status; the same round figures on cheatbook, 2026; thirst 2 days and hunger 4 days also on gameplay.tips. They are for the normal damage; no table by level was found.) **Lacks add up.** Freezing while thirsty and hungry is faster than any of them alone.

**How fast the bars fall.** Warmth depends on air, wind, clothes, wetness and activity (section 5). The other three:

| | Pilgrim | Voyageur | Stalker | Interloper | Source |
|---|---|---|---|---|---|
| Hunger setting | low | medium | high | very high | thegamerhq, March 2020 |
| kcal per hour asleep | 37.5 | 67.5 | 60 | 75 | jp difficulty |
| kcal per hour passing time awake | 62.5 | 112.5 | 100 | 125 | jp difficulty |
| Thirst setting | low | medium | medium | high | thegamerhq |
| Fatigue setting | high | high | high | medium | thegamerhq |

(The two hunger rows contradict each other for Voyageur and Stalker. 60 kcal asleep on Stalker is also given in the studio's forum in December 2015.) The hunger bar holds **2,500 kcal** (jp food; N491). Each kind of movement and work burns its own amount: a walk more than standing, a sprint far more. **Values for walking, sprinting, climbing and chopping were not found** (looked in jp, namu, bloxodes, the studio's forum, a Steam thread of August 2019). Thirst: a player needs roughly 2 to 2.5 litres a day (P63 and a Steam post of January 2019); about 0.66 litres fill the empty bar (jp food).

**Fatigue** is a second fuel tank. Walking loaded, sprinting, climbing, chopping and mending empty it. Twelve hours of sleep fill it from zero, 8.33 % an hour (namu facilities). It was tuned so that one full active day ends in exhaustion (news 25 May 2016). Coffee gives a little back and slows the fall; an energy drink gives about 60 % for a short while; the emergency stim fills it for a couple of minutes of game time and then drops it to nothing (jp food; gameplay.tips).

**The starving trick.** Because hunger costs only 1 % an hour and sleep heals more, players used to eat once a day before bed: 650 to 700 kcal were enough (Steam, January 2019). The studio answered with **Well Fed** (17 December 2018): after 72 hours without an empty hunger bar you carry 5 kg more and have a higher limit of Condition (+5 %, gameplay.tips); one empty bar starts the count anew. After one and a half to two days without food the fatigue bar fills only to half (namu).

**Condition comes back** only while all four needs are above zero:

| Natural recovery | per hour | in 24 hours |
|---|---|---|
| Pilgrim, Voyageur, Stalker | 1.04 % | 25 % |
| Interloper, Misery before its last stage | 0.52 % | 12.5 % |
| Misery after day 46, challenge As the Dead Sleep | 0 | 0 |

(namu status.) Sleep heals far more, and long unbroken sleep most of all: the gain grows with the square of the hours. Players worked out for a usual bed or bedroll about *h × (h − 2b + 11) ÷ 2ⁿ* percent for *h* hours, *b* being the class of the bed (2 the Trapper's bed, 3 bunk or mattress, 4 usual beds, car and snow shelter, 5 bedroll; the bearskin bedroll is class 1 with a formula of its own, *2h × (h + 3) ÷ 2ⁿ*) and *n* the level (1 for Pilgrim to Stalker, 2 for Interloper) (namu facilities). Ten hours in a plain bed (class 4) are then 65 % on Stalker and 32.5 % on Interloper; a player's count of "about 32 %" for the latter stands on the Japanese wiki. Birch bark tea adds a little during sleep, herbal tea makes rest better.

## 5. Cold, wind, wetness

**One number decides: "feels like".** As players describe it, it is *air temperature + warmth of all clothes + bonuses − wind chill*, where windproof clothes take away part of the wind. Above 0 °C the warmth bar rises, below it falls (TV Tropes; jp), and the farther below, the faster.

**What sets the air temperature:** region, height, hour, weather, inside or outside, and the age of the run:

| Level | The world grows colder by | between days | Source |
|---|---|---|---|
| Pilgrim | nothing | - | namu difficulty |
| Voyageur | 5 °C | 26 and 200 | namu; P962 "after 200 days" the same |
| Stalker | 10 °C | 26 and 200 | namu; P962 |
| Interloper | 20 °C | 6 and 50 | namu; P962 |
| Misery | 20 °C | 0 and 3 | namu |

On Interloper days start near -10 °C and are often at -20 to -30 after some weeks (jp Interloper); on Misery it stays between -20 and -45 °C (jp difficulty). The summit of Sundered Pass can reach -45 to -50 °C (jp Tales).

**Wind** is a second cold. It takes degrees off, slows you when you walk against it, wears clothes, blows out torches and matches, puts out or shortens fires (nine or ten minutes left in strong wind) and carries your smell (jp hints; namu difficulty). The studio changed the world so that **real objects give shelter** (31 July 2015): a rock, a wall, a fallen trunk, the lee side of a bluff. An icon at the top, a shield with a spiral, shows when you stand sheltered (jp hints; `images/038-aurora-night-with-rifle-and-signs.jpg`). The wind turns, so a good fire place can go bad.

**Buildings.** Places entered through a loading screen have their own constant temperature and no wind. Open huts, caves with a wide mouth, cars and porches follow the outside, with a bonus: car +3 °C and wind-tight, snow shelter about +15 °C against the air (jp hints; namu facilities). On hard levels even a house can be below freezing.

**Beds add warmth:** bearskin bedroll +10 to +12 °C, full bed +8, twin bed +5, bedroll +5, down bedroll +8, bunk +3 to +6, straw or brush +2 (namu, jp, blox; they differ by 1 to 2 degrees).

**Clothes** are worn in layers: two on the head, four on the upper body, one pair of gloves, four on the legs, two pairs of socks (N368), one pair of boots, and accessories such as ear wraps, crampons or a satchel (blox). Each piece has warmth, windproofing, waterproofing, protection against bites, a weight and often a price in sprint. All values stand in 02, section 7. Rules:
- Worn clothes weigh 25 % less than carried ones (jp; the rule itself: news 7 December 2017).
- Warmth of all layers adds up. By the Japanese wiki only the *outermost* layer counts for wind, water and bites; no second source for it.
- Every piece loses condition with time, in wind and blizzards and in fights, and gives less warmth when worn out. At 0 % it is gone for good and can't be mended (yekbot).
- **Wetness.** Snowfall and water wet the clothes, the outer layer first. Wet clothes weigh more and warm less; fully wet ones freeze stiff in the cold and bring frostbite. They dry by a fire or indoors, faster when taken off (jp beginner; news 19 December 2016).

**The body warms itself** a little when sprinting (news 26 November 2014). A hot drink or meal adds a few degrees for a while (about +4, gameplay.tips); a torch in the hand gives +3 (jp hints).

## 6. Hypothermia and frostbite

- **Hypothermia risk** starts the moment the warmth bar is empty and fills in about two game hours (namu; magicgameworld "a little under 2"; gameplay.tips says three). Then you have **hypothermia**: cold damage doubles, fatigue falls twice as fast. The cure is time alone: stay without a break above an empty bar for 6 hours on Pilgrim, 12 Voyageur, 18 Stalker, 24 Interloper and Misery (jp, namu). One slip starts the count again. Falling through ice gives it at once.
- **Frostbite risk** belongs to a *body part*: bare, or covered by frozen clothes, while the bar is empty. Hands and feet go first. At 100 % that part is frostbitten: **−10 % of maximum Condition for the rest of the run**, each time (jp, namu, magicgameworld). No cure exists. It is the scar that long runs carry.

## 7. Weather and aurora

- Weather moves in patterns with warning signs: wind rises, sky closes, birds fall silent when predators are near (news 17 September and 31 July 2015). A **blizzard** means sight of a few metres (`images/004-milton-tower-in-blizzard.jpg`), strong wind chill and wear on clothes; players describe dying within sight of a hut (P131). Animals go away: bears return to the den (namu difficulty). How often storms come is a setting that rises with the level (section 15).
- **Fog** hides everything without cold. **Glimmer fog** (add-on, far regions, by day) brings insomnia after a longer stay.
- **Aurora.** On some nights, between about 19 and 7 h (namu), green light runs over the sky and electricity wakes: lamps, computers with old messages, radios, the elevator in Cinder Hills mine, the machine bench. It also makes loose wires deadly (they kill in about a second, N563), and it turns wolves and bears into glowing ones that see one and a half times as far (namu animals) and don't fear torch or flare. They do keep away from electric light: a flashlight works in the aurora only and holds them off in its bright mode (blox, jp hunting). So the most useful night is also the most dangerous one. Pictures: `images/047-lamp-wakes-over-the-rails.jpg`, `048`, `009`, and `050` for the flashlight.

## 8. Fire, step by step

1. **Place:** outside on fairly flat ground out of the wind, or in a stove, fireplace, barrel, forge. Not on a house floor (N130).
2. **Open the fire screen** and choose: *starter* (matches, firestriker, lens in clear sun, torch, flare), *tinder* (plug from stick or paper, birch bark, cattail head), *fuel*, and if you want *accelerant*.
3. **Read the chance.** Base by skill: 40, 55, 65, 75, 90 % on Fire Starting levels 1 to 5. Added: cardboard matches 0, wood matches, lens, flare or torch +5, firestriker +15; stick or cedar +15, book +35, fir 0, reclaimed wood −5; accelerant, gunpowder or 0.30 l of lamp oil +40 (jp fire). A failure costs match and tinder. From skill 3 no tinder is needed.
4. **Feed it.** Every piece adds minutes and degrees:

| Fuel | Burns | Warms | Weighs |
|---|---|---|---|
| Stick | 7.5 to 7.8 min | +1 °C | 0.15 kg |
| Book | 18 min | +2 | 0.5 |
| Reclaimed wood (from furniture) | 30 min | +3 | 0.25 |
| Cedar | 60 min | +6 | 0.5 |
| Fir | 90 min | +8 (jp) or +9 (namu) | 1 |
| Coal (only on a burning fire) | 60 min | +20 | 0.3 |
| Firelog | 120 min | +3 | 2 |

   A fire holds at most 12 hours and about +80 °C; only coal goes beyond, and a forge needs 150 °C (jp, namu). Higher skill lets fuel burn up to 50 % longer.
5. **Use it.** Two cooking places at a camp fire, two on most stoves, six on a kitchen range (namu facilities). A **torch** can be pulled out for 10 minutes of the fire's time and lights the next fire: the way to save matches. Charcoal comes out afterwards, about one piece per hour burned, for mapping.
6. **Mind the level.** On Pilgrim and Voyageur any fire at once stops the loss of Condition by cold, but in July 2015 it warmed you only when it was hotter than the air is cold (news 31 July 2015); a guide of 2020 says that there it now lifts the air near it above freezing (thegamerhq). On Stalker and above it must be hotter than the air is cold.

Matches burn about 20 seconds as a light (gameplay.tips). A flare lasts 1 hour, a marine flare 15 minutes, a full torch 1 hour, a storm lantern 4 hours per litre (jp tools).

## 9. Water, food, cooking

- **Water** is made from snow: melt (about 20 game minutes for half a litre), then boil (about 20 more, jp beginner); since 26 September 2023 one can drink straight from the pot or can (news). Melted only, it is *unsafe* and can bring dysentery. Tablets purify one litre each. The water in toilet tanks can be drunk at once. It can't be scooped from holes in the ice.
- **Cooking happens in real time in the world** since 14 June 2018: put meat on a stone by the fire, or a pot or a can on the plate, and walk away. A ring over it shows the state (six plates in use: `images/037-cooking-on-six-plates.jpg`). Too early is undercooked and dangerous, too late is a black lump, water boils dry. Bigger pieces take longer. *Times:* a kilo of meat took players 1 h 30 to 1 h 45 in June 2018 (N306, N309); on 20 June 2018 half a kilo was cut to half the time, and on 27 August times went back near the old ones. A table of today's times was not found. A pot is 20 % faster than a can (jp tools), Cooking skill makes it 10 to 30 % faster.
- **Spoiling.** Everything has a condition in percent. Raw meat loses 20 to 30 % a day indoors and 2 to 3 % outside in the snow (jp hints, hard level, state not dated), so a pile of meat before the door is the larder. On 27 May 2025 the studio let raw and cooked meat and several tins "last much longer in the world", so today's loss may be smaller; new figures were not found. Cooking raises raw meat by about 50 points (yekbot). Smell of meat *on the ground* does not draw animals, that in the pack does (forum, June 2017).
- **Food poisoning** by condition of the food: 75 % and more is safe except raw meat and fish; 20 to 75 % carries a small risk; below 20 % most is risky. Raw even at 100 %: fish 50 %, wolf 55, rabbit 60, bear 70, deer and moose 75 % (jp illness). With Cooking level 5 cooked and tinned food is safe in any state, but on Misery it isn't. Ruined food (0 %) may be used in recipes; the studio had stopped that early in 2025, allowed it again "temporarily" on 27 May 2025 and wants to rework food, decay and the smell of meat (news).
- **Parasites** (Stalker and up): meat of wolf, bear and cougar, also cooked, until Cooking level 5.
- **Cans** need an opener, knife or hatchet; smashing them spills part. Peaches, sodas and condensed milk give water too, crackers and dried meat take it.
- **Recipes** (add-on since 21 June 2023) turn salt, flour, oats, oil and vegetables into dishes with a bonus for hours: more to carry, better sleep, more Condition (02, section 9).

## 10. Afflictions

The game shows a risk first, with a bar that climbs, then the illness. Each has a remedy to be chosen by hand in the First Aid screen; since 7 June 2017 nothing is picked for you.

| Affliction | Cause | What it does | Cure | Time |
|---|---|---|---|---|
| Blood loss | bites, claws, falls | about −30 % an hour, smell of blood | one bandage per wound | at once |
| Infection risk → infection | open bite; risk 50 % growing to 90 | −5 % an hour, faster tiredness | risk: antiseptic or old man's beard dressing. Illness: 2 antibiotics or reishi tea, then 8 h of sleep | by itself about 26 h, rarely survived |
| Food poisoning | bad or raw food | −10 % an hour down to 15 % Condition, faster tiredness | 2 antibiotics or reishi tea, 10 h of sleep | by itself 12 to 24 h |
| Dysentery | unsafe water | −4 % an hour, great thirst, no recovery | as above plus 2 litres of water | about 20 h by itself |
| Parasites | predator meat: 1 % risk after the first piece, 4 % after two, 5 % more for each further | max fatigue −4 % a day, max Condition −2 % a day (magicgameworld: −1) | antibiotics or reishi tea once a day | 10 days Stalker, 20 above; not on Pilgrim and Voyageur |
| Hypothermia, frostbite | cold, wet | section 6 | warmth; none | 6 to 24 h; for ever |
| Sprained ankle | slopes, falls, load, sprint, wolves | slow, no sprint, no rope | bandage, or 4 h of sleep | 48 h untreated |
| Sprained wrist | the same | no bow, rifle, rope | bandage, or 2 h of sleep | 48 h untreated |
| Broken ribs | moose | stamina −50 %, load −25 %, no rope | 2 bandages, 2 (jp) or 4 (namu) painkillers, rest | 120 h, longer each time (168, 216…) |
| Burns | own fire, live wires | max Condition −20 to −25 % | bandage and painkiller or rose hip tea | 30 h |
| Pain | after wounds | narrow sight, dull hearing, no reading | painkiller or rose hip tea | 4 h |
| Headache | energy drink, some pies, caffeine pills | blurred edges | wait | 20 min to 3 h |
| Cabin fever | more than about 18 of 24 hours indoors, counted over 6 days | no sleep, rest or reading indoors | live outside for a day; sleep in cars, open caves, snow shelters | 24 h |
| Scurvy (since December 2023; can be switched off except on Misery) | no vitamin C: a store of 500 units that drains daily | about −0.5 % an hour, load −5 kg, tired half as fast again | 500 units: rose hips, fruit, tins, fish, fresh vegetables, pills | until refilled |
| Insomnia (add-on) | glimmer fog | sleep breaks off | herbal tea or a stew; leave the fog | 18 to 36 h |
| Chemical poisoning (add-on) | green gas and runoff, poisoned wolves | each step −20 % max Condition, five are death | fresh air; respirator with canisters of 45 s prevents it | about 72 h |
| Suffocation (add-on) | mine gas | a timer, then death | get out, respirator | - |
| Serious laceration (add-on) | cougar | max Condition and stamina −50 %, bleeding and infection return about every 12 h | up to 8 each of bandage and antiseptic | 72 h |

(jp illness; namu status; news for dates.) Grace: cabin fever starts to count after day 50 on Voyageur, 25 on Stalker, from the start on Interloper and Misery, never on Pilgrim. Scurvy: about 50 days on Voyageur, 25 above (jp), never on Pilgrim. **State before May 2019:** sprains could come anywhere and were healed with painkillers; many old reviews complain of that rule. Today they threaten only on slopes marked by an icon (news 6 and 9 May 2019).

**What an affliction is for.** It forces a *place* and a *time* on the player: stay warm 18 hours, sleep 10 hours, live outdoors a day. Each breaks the plan just made.

## 11. Moving, carrying, climbing, ice

- **Walk, sprint, crouch.** No jump, no step over a knee-high log. Sprint uses a small stamina bar that refills in seconds and costs fatigue for good. No running backwards (news 22 September 2016). *Autowalk* since 19 May 2020.
- **Load.** 30 kg are free. More slows you: 5 kg over 90 % of the speed, 10 kg over 70 % and no more sprint, 15 kg 50 %, 20 kg 30 %, 25 kg 13 %, 30 kg over you stand still (jp hints; namu 3.3 % per kilo). Below half of the fatigue bar the limit sinks, down to 15 kg at zero (namu, gameplay.tips). Bonuses of +5 kg each: Well Fed, moose-hide satchel, technical backpack: 45 kg at best (N595). The *travois*, a sledge (add-on, December 2023), carries a camp.
- **Slopes.** A warning icon says that the ground is steep: go straight up or down, slowly, or risk a sprain; more risk when overloaded, tired or sprinting. Off an edge one falls: laceration, −15 to −25 % Condition, torn clothes; from high up death (TV Tropes; news).
- **Ropes** hang at fixed cliffs, some must be hung by the player (5 kg). A climb eats stamina; when it is empty you slip. Not possible overloaded (30 to 35 kg, P376, N738), with a sprain or broken ribs. Crampons make climbing cheaper and weak ice safer.
- **Ice.** Rivers, lakes and the sea are roads. Near mouths, bridges and in the marsh the ice is weak: a sign and cracking, then seconds to step back; else you fall in, wet to the skin and with hypothermia at once. Since 19 March 2025 a carcass on weak ice can't be harvested (news).
- **Getting lost** is part of the design: no marker for the player on the map, no compass, footprints that new snow covers. Power lines, rails, roads and smoke are the guides.

## 12. Animals: what they notice and how they react

Exact distances are not published; players report being followed by wolves from 100 to 150 yards (forum, June 2017). Known is the *order*:

- **Sight:** crouching and cover make you smaller. **Sound:** walking and sprinting is heard farther than crouching. A thrown stone makes a noise that predators walk to and prey runs from (jp hints).
- **Smell** is shown on the HUD as lines, in steps. Raw meat, guts, fresh hides, quarter bags and open wounds raise it; each piece counts, not its weight (namu difficulty). Wind carries it: upwind of a wolf you are found far earlier. Animals walk to the spot where they last smelled you.
- **All animals** return after a time; how fast is a custom setting. On 2 December 2024 every place where animals live was set anew, so older maps and guides are out of date, and since 16 December 2024 timberwolves appear less often (news). A bear needs about 10 days (namu), wolves less. Hunted-out ground stays empty for a while, and on every level but Pilgrim the number shrinks as days pass.

| Animal | Behaviour | What drives it off | Killing it |
|---|---|---|---|
| **Rabbit** | lives in a fixed grove, flees | - | stone stuns it, then a choice: break its neck or let go; snares by the burrow (checked by the game about every 12 h, about 50 %) |
| **Ptarmigan** (add-on) | small flocks near a nest on high ground, flies up | - | stone, arrow |
| **Crow** | circles over carcasses and the dead | - | can't be hunted; feathers lie below: the player's signpost |
| **Deer** | grazes, flees from you and from wolves | any noise | arrow or bullet; bleeds out in 45 minutes to hours; may be driven into a wolf |
| **Wolf** | wanders fixed paths. Notices, growls, **stalks** at a walk, then **charges**. Hunts rabbits and deer | torch or flare held up (it circles and comes back), a fire only in part since 2019 (below), thrown stone, torch or flare, a shot, flare gun (sure), dropped meat as bait, a door. Marksmen near a fire often see it flee when aimed at | rifle in chest or head at once; revolver 1 to 2 hits; else it bleeds out |
| **Timberwolf** | howls, gathers a pack of 2 to 5, circles and bites in turns. The pack has a **morale bar** | shots, stones, marine flares and a thrown torch lower the bar (namu; in some versions torches do little, jp); empty means retreat; doors | like the wolf; it ignores bait. One that reaches you bites after a slowed moment in which you may strike: hammer or prybar drives it off for a while, knife, hatchet or revolver makes it bleed and lowers the bar; who fails is stunned and bitten again (namu) |
| **Bear** | walks between den and food ground. Notices, comes slowly, then charges from close by | *not* fire. Flare gun, houses, cars, a ledge | 1 to 2 head or 4 to 5 body hits; bleeds out in 1 to 8 hours; you follow the blood |
| **Moose** | rare, alone, among trees with stripped bark. Lowers its head and snorts first | distance; at times the hit of a thrown torch or flare, or a shot | 2 head or neck, 4 to 5 body hits; does not bleed out |
| **Cougar** (add-on) | holds a territory (where: 02, section 4), marked by scratched trees and torn carcasses; the music outside changes and a cougar sign appears at the lower left (namu); stalks unseen, leaps | houses and cars; it circles a camp fire and holds back while you see both (namu). Torch, flare and flare gun don't help | several hits; does not bleed out |
| **Poisoned wolf** (add-on) | in the Zone of Contamination; attacks about 10 s after noticing | little | gives no meat |

(blox wildlife, jp hunting, namu animals. Pictures: rabbit in the hands `images/040`, bear `041` and `042`, wolf `043`, wolves driven off by a flare `044`.) *Fire and wolves changed:* until 2019 a fire was nearly sure safety; since version 1.64 (December 2019) wolves no longer flee from it, and one that lingers may come in (jp). For a time they ignored fires altogether; that was mended as a fault on 26 September 2023 (news). So today a fire is a zone they avoid, not a wall. *Wolves at the door* leave after 1 to 2 hours.

**The cougar.** *Today's form (since 2 December 2024):* it patrols a territory at the edge of a region. Who meets, hits or kills it makes that territory grow, up to several cougars in one region; left alone it draws back to its first ground (studio in the Steam thread of 8 December 2024). The studio took out much of the older play with "territory control and timers" and wanted signs in the world in place of "in-game HUD elements and map counters" (news 17 October 2024). Players of December 2024 tell of a film scene at its first coming, one on about day 32, of a charge as soon as one aims at it, and of about four hits to kill it (two Steam threads). *Numbers of players, perhaps of the first form (June 2024):* from a first day a chance of 50 % each day, sure on the last: days 30 to 33 on Voyageur, 20 to 23 on Stalker, 10 to 12 on Interloper, 5 to 7 on Misery, never on Pilgrim (jp Tales). The same page says that the map shows its ground, that there can be three cougars in one region, and that about five days without contact shrink the ground again. It can be switched off except on Misery, since 6 December 2024 also in games begun earlier; own rules set its chance in steps (news). *What works against it, by namu (version not named):* only bow, revolver and rifle kill it; after its leap there are about ten seconds for one blow back; three noisemakers destroy its den in the rocks; an attack on it raises the danger to the second of three levels, its death to the third, at which three cougars roam the region; about three days after a kill one is back, and the danger sinks by one level every five days. Players of December 2024 retell another word of the studio: 20 to 30 days of peace in the same territory, none elsewhere (Steam thread).

**The struggle.** A charging wolf that reaches you is on you. You choose from what you carry: fists, knife, hatchet, prybar, hammer, revolver (since 7 June 2017), then click fast to fill a bar, then strike (P529). Knife and hatchet make the wolf bleed: it runs and dies later. Hammer and prybar end the fight sooner and rarely kill at once. The revolver ends it with a shot. Tiredness weakens your blows, the level raises the harm, thick clothes and the ballistic vest lower it. You come out with bleeding, torn clothes, perhaps a sprain and infection risk. **Bear and moose** allow no such fight, and with the cougar it is far harder: a bear mauls you nearly to death (at full Condition you just survive, yekbot), a moose costs about half and breaks ribs, the cougar half of the *maximum* for three days.

## 13. Hunting, shooting, harvesting

- **Rifle:** 10 rounds, one shot at a time, iron sights; **revolver:** 6 rounds, close range; **bow:** silent, arrows are found again; **flare gun:** scares nearly all, can kill; **stones** for small game; **noisemaker:** a thrown charge. Tiredness, cold and shivering make the aim sway; crouching or a full sprint bar steadies it. Dirty guns jam.
- **Location counts.** Head and neck can kill at once, chest soon, legs hardly. *Bleeding out* takes game time in which you wait warm and then follow drops of blood, unless snow covers them. Times for wolf, bear and deer by weapon stand in 02, section 4.
- **Harvesting** costs time and warmth at a smelling carcass, by the amount you choose. Since 5 December 2023 a fresh or frozen kill must first be dressed with a tool; "No more bare-handed Harvesting of newly killed animals." Only then can hands do the rest. Rabbits and ptarmigan are the exception since 24 January 2024: bare hands will do, "at the cost of a small percentage of meat." (news). A frozen carcass must thaw by a fire or be cut with a tool. **Quartering** (deer or wolf about 1 hour, bear or moose about 2) packs the animal into bags of 5 or 10 kg that can be carried off and cut at home, but weigh about twice the meat and spoil by 10 % a day (jp hints).
- **Skins and guts** cure on the floor of a house, not in a box (a fault that allowed it was mended on 3 December 2025): 3 days for a rabbit pelt to 12 for a bear hide (02, section 8).
- **Fishing:** break or drill a hole in the ice, in a hut or, since 21 June 2023, where you like over deep water, hold the line, wait for hours or leave a tip-up standing. A fishing hut has a stove.

## 14. Repair, crafting, light, mapping

- **All things wear:** tools by use, clothes and food by the day, more slowly on easy levels (Pilgrim about a quarter, Voyageur about 80 % of Stalker, Interloper double; namu). Below 20 to 30 % a tool may break (jp, P198). Knives take the whetstone (loses 5 % per use), guns the cleaning kit, clothes cloth or leather and a sewing kit with a chance of 50 to 100 % by skill. Nothing can be repaired in the dark (version 1.71, January 2020).
- **Crafting** needs the materials, daylight or a lamp, sometimes a work bench, a tool, a forge or the ammunition bench, and game hours: 10 minutes for bandages, 5 to 10 hours for a bow, 30 to 60 for a bearskin coat. It can be broken off and gone on with.
- **Breaking down.** Nearly all furniture gives reclaimed wood, cloth or metal in 10 to 60 minutes, faster with hatchet or hacksaw: the house you sleep in is also fuel.
- **Rest of the house** (since 2 December 2024): in more than 100 places furniture can be moved, thrown out or built (02, section 8).
- **Mapping.** The map of a region is white. With a piece of **charcoal** you draw the surroundings from where you stand, outside, in clear sight; from a hill more. It shows places and resources but never yourself. **Polaroids** found in the world name viewpoints ("vistas") from which most of a region is drawn at once (news 19 May 2020). **Spray paint** puts signs on walls and trees that also show on the map; **rock caches** are home-built boxes of stones.
- **Snow shelter** from 15 sticks and 5 cloth in 45 minutes: warm, wind-tight, animals don't enter; falls apart in days if not mended.

## 15. The five levels and the own rules

| | Pilgrim | Voyageur | Stalker | Interloper | Misery |
|---|---|---|---|---|---|
| Name in the studio's sense | explore in peace | the balanced one | hunted | nothing given | Interloper that only gets worse |
| Start | large kit, noon, clear, may be indoors | medium kit, may be indoors, no predators for 24 hours | small kit, worn clothes, outside | thin clothes only: no bedroll, no matches, no choice of the region | fixed, as Interloper |
| Predators | attack only when provoked | normal | many | fewer but deadlier | many |
| Missing things | none | none | some | rifles, revolvers, hunting knife, hatchet, the best clothes: tools must be forged | as Interloper, less still |
| Feats at once | 5 | 4 | 3 | 2 | 0 |
| Cheat Death | yes | yes | yes | yes | no |

(jp difficulty; namu; thegamerhq; news 22 September 2016 and 24 June 2024; how much colder each level grows: section 5.) On Interloper the first place is given by chance and always outside: Pleasant Valley, Desolation Point, Timberwolf Mountain, Forlorn Muskeg or Hushed River Valley (jp Interloper). **Misery** adds a lasting ailment about every stage, five stages up to day 46: *Diminished Form* (stamina, −5 kg), then in random order *Sour Stomach* (food gives 40 % less), *Rheumatic Joints* (slow sprint and aim), *Frigid Bones* (colder for ever), *Haunted Mind* (less sleep and rest), at last *Broken Body*: Condition never comes back.

**Own rules (Custom Mode, since 7 December 2017).** You start from a level and change single settings; the set can be passed on as a code. A custom game gives no progress for feats (by the news of that day "by design"; a later hidden setting allows it, namu). The list as of March 2020, with what each level uses (thegamerhq.com; newer settings after the table):

| Group | Setting | Pilgrim | Voyageur | Stalker | Interloper | Meaning |
|---|---|---|---|---|---|---|
| Start | Baseline Resource Availability | Very High | High | Medium | Low | how much is in the world; on Low no rifle, revolver, hunting knife, hatchet |
| Start | Starting Time of Day | Noon | Random | Random | Random | hour of the start |
| Start | Starting Weather | Clear | Random | Random | Random | weather at the start |
| Start | Indoor Spawns Permitted | Yes | Yes | No | No | may the run start inside a building |
| Start | Survivor Monologue | Yes | Yes | Yes | Yes | the figure speaks about its state |
| Environment | Length of Day Multiplier | 1x | 1x | 1x | 1x | 1x = a day of two real hours |
| Environment | Weather Variability | Low | Medium | High | Very High | how often the weather turns |
| Environment | Blizzard Frequency | Low | Medium | High | Very High | can be off |
| Environment | World Gets Colder Over Time | None | Low | Medium | High | slow fall of the air temperature |
| Environment | Wind Variability | Medium | Medium | Medium | Medium | how often the wind turns |
| Environment | Aurora Frequency | Medium | Medium | Medium | Medium | how often the aurora comes |
| Environment | Fire Overcomes Ambient Air Temp | Yes | Yes | No | No | any fire lifts the air above freezing |
| Health | Calorie Burn Rate | Low | Medium | High | Very High | hunger |
| Health | Thirst Rate | Low | Medium | Medium | High | thirst |
| Health | Fatigue Rate | High | High | High | Medium | tiredness |
| Health | Freezing Rate | Low | Medium | High | Very High | cold |
| Health | At-Rest Condition Recovery Rate | High | High | High | Medium | healing asleep |
| Health | Condition Recovery Rate | High | High | High | Medium | healing awake |
| Health | Hypothermia Recovery Time | Low | Medium | High | Very High | length of the cure |
| Health | Frostbite Rate | Low | Medium | High | Very High | speed of frostbite |
| Health | Cabin Fever | No | Yes | Yes | Yes | on or off |
| Health | Intestinal Parasites | No | No | Yes | Yes | on or off |
| Health | Dysentery | Yes | Yes | Yes | Yes | on or off |
| Health | Sprains | Yes | Yes | Yes | Yes | on or off |
| Health | Food Poisoning | Yes | Yes | Yes | Yes | on or off |
| Health | Broken Ribs | Yes | Yes | Yes | Yes | on or off |
| Health | Rest as a Resource | Yes | Yes | Yes | Yes | no sleep beyond a full rest bar |
| Health | Fires Prevent Freezing | Yes | Yes | No | No | near a fire the warmth bar can't run out |
| Health | Wake Player When Freezing Near a Fire | Yes | Yes | No | No | wakes the sleeper before harm |
| Health | Birch Bark Tea Crafting | Yes | Yes | Yes | Yes | the tea can be made at all |
| Gear | Item Decay Rate | Low | Medium | High | Very High | speed of wear and rot |
| Gear | Loose Item Availability | Very High | High | Medium | Low | things lying about |
| Gear | Empty Container Chance Modifier | None | None | Medium | High | more boxes with nothing in them |
| Gear | Stick, Branch, and Stone Respawn Frequency | Very High | High | Medium | Low | how soon wood lies there again |
| Gear | Starting Gear Allocation | Very High | High | Medium | Low | size of the first kit |
| Gear | Rifle Availability | Yes | Yes | Yes | No | may be found |
| Gear | Revolver Availability | Yes | Yes | Yes | No | may be found |
| Gear | Harvestable Plant Availability | High | High | High | High | number of plants |
| Gear | Reduce Container Item Density | None | None | Low | High | fewer things in a full box |
| Wildlife spawns | Fish Spawn Chance | High | High | High | Medium | number of bites |
| Wildlife spawns | Wolf Spawn Chance | Low | Medium | Very High | High | number |
| Wildlife spawns | Timberwolf Spawn Chance | Low | Medium | Very High | High | number |
| Wildlife spawns | Deer Spawn Chance | Very High | High | Medium | Low | number |
| Wildlife spawns | Rabbit Spawn Chance | Very High | High | Medium | Low | number |
| Wildlife spawns | Bear Spawn Chance | Low | Medium | Very High | High | number |
| Wildlife spawns | Moose Spawn Chance | Low | Medium | Very High | High | number |
| Wildlife spawns | Time to Wildlife Respawn | Medium | Medium | Medium | Medium | days until a killed animal is replaced |
| Wildlife spawns | Reduce Wildlife Population Over Time | None | Low | Medium | High | fewer animals as the run ages |
| Wildlife spawns | Wolf Spawn Distance | Medium | Close | Close | Close | close = one may stand near the door |
| Wildlife spawns | Predator Grace Period | No | Yes | No | No | no wolves or bears for 24 hours |
| Wildlife behaviour | Wildlife Smell Range | Low | Medium | High | High | how far they smell you |
| Wildlife behaviour | Scent Increase from Meat and Blood | Medium | Medium | Medium | Medium | how much carried meat adds |
| Wildlife behaviour | Passive Wildlife | Yes | No | No | No | attack only when provoked |
| Wildlife behaviour | Wildlife Attacks During Rest | No | Yes | Yes | Yes | may a sleeper outside be attacked |
| Wildlife behaviour | Wolf Fear | Medium | Medium | Medium | Medium | how readily a wolf flees |
| Wildlife behaviour | Timberwolf Morale | High | Medium | Low | Low | high = morale falls faster |
| Wildlife behaviour | Wildlife Detection Range | Medium | Medium | Medium | Medium | sight and hearing |
| Struggle | Struggle Bonus | High | Medium | Low | None | help in the struggle |
| Struggle | Struggle Condition Damage Modifier | None | None | None | High | harm in the struggle |
| Struggle | Struggle Clothing Damage Modifier | Low | Low | Low | High | torn clothes |
| Struggle | Struggle Damage Severity | Low | Medium | High | Very High | bleeding, sprains and the like |

Added since: vitamin C drain (24 January 2024), cougar and scurvy on or off, also asked for older runs (24 and 25 June 2024), the trader on or off (studio's plan of October 2024; seen by a player in December), Cheat Death, *Endless Night* (7 December 2020). The meaning of "low" or "high" in numbers is known only where this file gives it.

## 16. Saving, death, second chance

- **Survival saves by itself and only so:** when you enter or leave a building, sleep, pass time, change region, or catch an affliction (jp FAQ; news 26 November 2014). There is no save on quitting: who stops on the open road loses the way since the last door. There are five places for runs (news 17 September 2015; namu).
- The save after an affliction and after the door is there *against* loading back a mistake (news 1 October 2014). It can also lock in a hopeless state (N345, P783).
- **Death** ends the run and shows its log.
- **Cheat Death** (24 June 2024) offers to go on, three times a run, not on Misery. Each time you choose where to come back ("Close Risky Respawn" is one choice, news 16 December 2024) and pay (jp illness):

| Use | Weak for | Limit of Condition for 10 days (Pilgrim) or 20 to 30 days (others) | Limit of Condition for ever |
|---|---|---|---|
| 1st | 36 h Pilgrim, 48 Voyageur, 60 Stalker and Interloper | −50 % | −25 % |
| 2nd | 48, 60, 72 | −60 % | −35 % |
| 3rd | 60, 72, 84 | −75 % | −50 % |

The studio counts the uses and shows them: a run "without cheating death" stays something of its own, and the achievement for 1,000 days asks for it.

## 17. How story mode differs

WINTERMUTE uses the same body, cold and wolves, but other rules (news; jp EP1 to EP5; details of tasks in 02, of the plot in 05):

- **Tasks and people** lead through the regions; five episodes with an end. All are open from the start (news 18 October 2019).
- **Three levels:** Green, Capable, Hardened Survivor (news 7 December 2017).
- **Saving by hand** and by itself, any number of times; death means loading.
- **Things are placed by hand**, not dealt by chance. Goods are often taken away between chapters; each episode starts with its own kit.
- **Two people are played:** the pilot Will Mackenzie (Episodes One, Two, Four, half of Five) and the doctor Astrid Greenwood (Three, half of Five).
- **Only here:** the bear spear and the hunt for the Old Bear, carrying wounded people, a choice about a wounded convict, sneaking past armed men, a train, a shotgun, two or three illnesses such as concussion.
- **Not here:** scurvy (jp), skills' feats, moose and the bow at first (P342).
- Rope limit 35 kg (N738, jp EP1). In Episode Five the map shows where you are and marks the tasks (news 8 April 2026).

## 18. The first 15 minutes and the first days

*Put together from the start kits (jp difficulty), the beginner page and players' reports; the exact course changes with every run.*

**Survival, Voyageur, Mystery Lake.**

| Minute | What happens | What it teaches |
|---|---|---|
| 0 | Choose level, region, man or woman, feats, name. A picture of white woods, breath, wind | no task is given |
| 1 | You stand in snow. A key shows four round icons; the arrow beside warmth points down | the cold is running already |
| 2 | Look round: rails, a power line, a roof. The voice says that it is cold | man-made lines lead to shelter |
| 4 | On the way sticks lie under trees: take all | fuel is everywhere, weight is not |
| 6 | A cabin: loading, silence, no wind. It is dark. A match burns 20 seconds | a door is safety; light is a good |
| 7 | Drawers, cupboards, coat hooks: a tin, a wool hat, two matches. Each search takes seconds, some boxes are empty | search all, but the clock runs |
| 9 | Put the hat on, warmth now falls more slowly | clothes are the real armour |
| 11 | Stove: starter, tinder, fuel, *chance 55 %*. Fails; again; burns | things can fail and cost |
| 12 | Snow in a can on the stove: water in 40 game minutes; the tin beside it | two plates, plan ahead |
| 14 | Bed: how many hours? Thirst and hunger are weighed against rest | time is the currency |
| 15 | Morning, and no more food in the house | home can't feed you: go on |

**The first days** and what follows: 03, section 2.

**Story, Episode One** (Redux of 2018; jp EP1) teaches the same in a fixed order: stove and bed in the hangar, a choice of one of three kits (food, first aid, flare gun), the crash; then alone in a gorge bandage the hand, gather sticks, light a fire in a cave, melt snow, sleep, climb out to Milton. What happens in it: 05, section 3.

## 19. Questions a designer asks first

| Question | Answer |
|---|---|
| What kills most? | By the numbers of section 4 cold and bleeding; players' reviews name wolves first (09, point 10). The studio's own figures were not found |
| Can one be fully safe? | In a house with fire, water and tins, for days. Cabin fever, hunger and the falling temperature push you out |
| Does loot come back? | No. Sticks, coal (on Stalker about every 15 days, namu), birch bark, fish, animals and driftwood on beaches do (jp FAQ); clothes, tins and most plants don't |
| Is the world always the same? | Land, houses and roads yes. Things, some shelters, bunkers and animals' places differ from run to run |
| Can animals enter houses? | No |
| Are there people? | In survival only frozen dead and, in the add-on, a trader's voice on the radio. In the story yes |
| Can one build a house? | No; a snow shelter, and since 2024 the inside of found houses |
| Is there jumping, swimming, riding, driving? | No. The boat and the train of *Iron Road* are the first vehicles (October 2026) |

## 20. How the game teaches

- **Survival teaches by letting you fail** (P390, quoted in 08, point 3). There is no course to play through; six in a hundred satisfied reviews like the freedom (08, point 20), one in twenty of the disappointed miss an explanation (09, point 24).
- What helps: the **voice** that speaks of cold, hunger, pain; **arrows** and icons; chances in percent before each fire and repair; a *risk* before each illness; signs in the world (crows, stripped bark, bones at a bear's den, which only show that a bear *can* live there (Steam thread, October 2026), silent birds); **tips on the loading screens**; a warning before raw meat is eaten (27 August 2018).
- **Story mode is the course:** Episode One leads through fire, water, warmth, food, wolves; side tasks called *Survival Basics* and *Survival School* pay for each craft with a recipe.
- **Pilgrim** lets one learn the land without being hunted. The levels are lessons too: Voyageur teaches wolves, Stalker cold fires, Interloper the forge.

## 21. Where tension, fear and satisfaction come from

1. **The cost is known, the way is not.** All bars are honest. What one doesn't know is whether the next hut has a stove, whether the wind turns, what stands behind the bend.
2. **Two or three needs pull in different directions.** Carry the deer (load, smell) or be fast? Sleep now (warmth) or walk in the last light? Burn the chair or keep the wood?
3. **Slow danger, then a sudden one.** Long calm, a growl, five seconds, and afterwards an hour of care for the wounds. 13 % of the satisfied reviews praise the fear and tension, 12 % the calm of the same game (08, points 13 and 14).
4. **Smallest finds become feasts.** A pair of wool socks, a match, a car to sit in. (P130)
5. **Coming home.** Door, silence, the click of the lamp, steam from the can while the storm howls outside.
6. **Blame lies with the player.** "Chances are if you die, you know full well the risk you took." (P573). A quarter of the satisfied praise just this (08, point 3).
7. **Everything stays.** A carcass, a dropped coat, a burnt fire place lie where one left them; the map in the head is the real progress.

**Where it breaks:** when jobs become a ring to look at (09, point 20), when the land is known by heart, and when the last need is solved, between day 20 and 100 (09, point 8).

## 22. Not found

The list of rules and numbers that no source gives stands in 12, "Not found".
