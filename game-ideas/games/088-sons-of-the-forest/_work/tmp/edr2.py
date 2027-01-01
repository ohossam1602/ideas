import sys
sys.path.insert(0,'/home/user/gmwork/games/088-sons-of-the-forest/_work/tmp')
from edlib import run
RULE=("caves are on the GPS from the start (P573, April 2025; N836, June 2026), and so are the three purple marks of the lost teammates (N710, November 2025). "
"Nearly every other sign, also a locator you placed yourself, shows only while you are inside a certain circle round it (N284, March 2024; N321, June 2024; P573). "
"So a mark seen once can be hard to find again (N321).")
OTHER=("**The other side:** some feel that every goal stands there at once (N444, December 2024; P334, June 2024; N946, November 2026); P279 (March 2024) says both, all places are marked and the small ones are drawn in when you come near.")
run('01-gameplay.md',[
("The scene can be skipped; the skip sign was made clearer","The scene can be skipped (with S, says P29, February 2023); the skip sign was made clearer"),
("green marks for supplies or graves, cave signs when you come near (P34, N59, N710).","green marks for supplies or graves, white arches for caves (P34, N59, N710). Caves are on it from the start, most other signs show only when you come near: the rule stands in section 4."),
("On normal the first real attack comes after three or four days (N325, P780).","When the first real attack comes differs from game to game: from the first minutes to several days (the reports stand in section 10, \"Raids\")."),
("- **The walk back** is new since 1.0: the recipe lies at the end of a cave or bunker, the station can only be built after going all the way out (N906), and a horde comes while you use it (N318, P972).\n\n- At the start only caves and the first marks are on the GPS. Since 20 April 2023",
"- **The walk back** is new since 1.0. The last door lies *inside* the last place: you reach it, must go out again, build the station outside and come in a second time (N284, March 2024). The recipe lies at the end of that cave or bunker (N906, August 2026). Timmy stands before the big door and thinks about the key for as many days as you stay away (N377, July 2024); of the horde that comes while you use the station he says nothing (N318, June 2024).\n"
"- **What the plating costs:** bones, ore and other pieces of armour that you must craft first (N946, November 2026). N673 (October 2025), who doesn't name the station, speaks of a \"monotonous item collection checklist\" that takes longer still alone, because of the carrying limits. The exact list: not found.\n"
"- **How the siege works:** you guard a thing, not yourself. The station can be destroyed when it is attacked (News 2023-10-19), and since 18 April 2024 the attackers go for it instead of for you (News). Traps can help (P972). Put the armour on outside: put on inside, it shows faults (N318).\n"
"- **The rule of the map signs:** "+RULE+" "+OTHER+"\n"
"- Since 20 April 2023"),
("and hold out while mutants come in waves (News; N815 and P972 praise this fight).","and guard it while mutants come in waves, which go for the station and can destroy it (News 2023-09-29, 2023-10-19, 2024-04-18; costs and siege: section 4; N815 and P972 praise this fight)."),
("(N299, April 2024).","(N299, April 2024, who still calls it \"quite an easy game overall\")."),
("unless you switch it off (N49, P492, P464).","unless you switch it off (N49, P492, P464); goods on shelves and some chests come back even then (N170, November 2023; N445, December 2024)."),
("- **Hiding:** leaf armour hides you (P571), but another calls hiding useless (P69).",
"- **Charges and special moves:** N622 (July 2025) finds that enemies cannot be hurt during them; arrows and spears went right through. This may explain the spears without effect in 09-4 (guess).\n"
"- **Hiding:** a display tells in per cent how visible you are (N775, January 2026). Only P571 (April 2025) praises the leaf armour for it. Three say that hiding does nothing: P69 (February 2023) was seen \"even if youre crouched in a bush\"; for N493 (January 2025) it \"does nothing its just a visual thing\"; N775 crouched in a bush at night, read \"0% Visibility\", and the enemies came all the same."),
("You cut the rope, take your pack,","You cut the rope (hold E for some seconds, N836), take your pack,"),
("| First one | after three to four days on normal (N325, P780) |",
"| First one | **differs from game to game: from the first minutes to several days.** Late: after three to four days on normal (N325, June 2024), after about three (P780, February 2026); N372 (July 2024, normal) had one or two hours of play. Early: within ten minutes (N303, April 2024), on days one and two (N367, July 2024), seven at the tent on day one (N99, July 2023), \"almost immediately\" (N504, January 2025), very soon on the first day (N460, January 2025), no peace from the first day (P661, September 2025). N162 (October 2023) says it outright: in some games you wait for weeks, in others the biggest enemies stand at the door after the first night |"),
("P225 needed half an hour for some ways |","P225 needed half an hour for some ways at release, before there were vehicles |"),
("must be pushed; some fall out by a fault (P152) |","must be pushed; some fall out by a fault (P152). Does it run empty? N836 (June 2026) says yes, and the morning sun fills it again; P277, N242 and N801 never ran out |"),
("animals, plants, cases refilling;","animals, plants, cases refilling (not goods on shelves and some chests, N170, N445);"),
("the map that shows all (P279, N63)","the map that gives the goals or draws them in as soon as one is near (P279, N63)"),
])
run('02-content.md',[
("| White arch | cave | EA 2023-03 | P34, P79 |","| White arch | cave; there from the start | 1.0+ 2026-06 | P34, P79, P573, N836 |"),
("The screen shows less than a quarter of the island and only two zoom steps (N284, P69). Bunkers","**The rule of the map signs:** "+RULE+" "+OTHER+" Dead soldiers' locators, too, \"appear when nearby\" (News 2024-02-22).\n\nThe screen shows less than a quarter of the island and only two zoom steps (N284, P69). Bunkers"),
("Outside you build it, lay in the armour with Solafite and hold out against a swarm (N906; N318, N444, P295, P972)","Outside you gather what it takes (bones, ore, other pieces of armour, N946), build it, lay in the armour with Solafite and guard the station against a swarm (N906; N318, N444, P295, P972)"),
("golden for N691; in the east (N393) |","golden for N691; in the east (N393), *inside* the last place, so that you pass the same way twice (N284) |"),
("fight with the changed Jianyu (since 23 June 2023) |","just before it a heap of goods, for N723 (November 2025) a clear sign that the end comes; fight with the changed Jianyu (since 23 June 2023) |"),
("Nobody tells you beforehand: \"zero indication that a horde of enemies would spawn\" (N318).","Nobody tells you beforehand: \"zero indication that a horde of enemies would spawn\" (N318). N284 (March 2024) tells the same way: you reach the last place, must go out, make the things and come in again. The swarm goes for the station, not for you, and can destroy it (News 2023-10-19, 2024-04-18). Costs and siege: 01-gameplay.md, section 4."),
("| Leaf | leaves | hides, hardly protects | 1.0+ 2025-04 | P571 |","| Leaf | leaves | hardly protects; said to hide you (P571), but three players find that hiding does nothing (P69, N493, N775; see 01, section 8) | 1.0+ 2026-01 | as named |"),
("| not described; P255 compares her with a comic hero with claws |","| flies at you through the air and slashes; arrows and spears pass through her meanwhile (N622, July 2025, \"the knife hand cannibal\", most likely she); P255 compares her with a comic hero with claws |"),
])
run('03-progression-and-economy.md',[
("(P295 pays 29 EUR in April 2024)","(P287 pays 25 GBP and P292 29 EUR in March 2024)"),
("P287, P593, P295","P287, P593, P292"),
("| Batteries, circuit boards | short in some phases | N170 |","| Batteries | run short if you do not reload for loot; killed cannibals drop them and duct tape | N170; circuit boards pile up unused for N815 |"),
("custom games with few finds, no refilling and reduced ammunition,","custom games with few finds, no refilling (though goods on shelves and some chests come back even then: N170, N445) and reduced ammunition,"),
("waves while you plate something with gold,","waves that go for the station while you plate something with gold,"),
])
run('07-controls-and-interface.md',[
("| Middle mouse | zoom of the GPS | P69, P100 |","| M | the map (GPS) | P44 (February 2023) |\n| G | a waypoint (P44, February 2023); closes the film in which a new thing is looked at (N284, March 2024) | P44, N284 |\n| Middle mouse | zoom of the GPS | P69, P100 |"),
("| Ctrl | crouch | P201 |","| Ctrl | P201 says only, in a half-joking list, that whoever jumps off a cliff and holds it takes no fall damage. That it means crouching is a **(guess, from general knowledge, not proven here)** | P201 |"),
("| E | use: save at the tent (P79), leave a cave (N661) | P79, N661 |","| E | use: save at the tent (P79), leave a cave (N661) | P79, N661 |\n| E held for some seconds | cuts you free after death, with the film of the escape | N836 |\n| S | skips the opening film (P29); Esc and space are named among the usual skip keys (News) | P29, News 2023-02-28 |"),
("N41, N86, P79 early 2023, N190 November 2023, N661 September 2025.","N29".replace("N29","P29, N41, P44, N86, P79 early 2023, N190 and P201 November 2023, N284 March 2024, N661 September 2025, N836 June 2026.")),
("Shown only when they change (guess) |","The signs of life hang on the screen all the time, says N321 (June 2024) |\n| Visibility | how well you can be seen, in per cent: crouched in a bush at night N775 (January 2026) read \"0% Visibility\", and the enemies came all the same. Where on the screen: not found |"),
("Friends cannot point at it together (P277).","Friends cannot point at it together (P277).\n\n**The rule of the map signs:** "+RULE+" "+OTHER),
])
run('08-what-players-liked.md',[
("act on it: hide, point a gun,","act on it: point a gun,"),
])
run('09-what-players-disliked.md',[
("Because every goal is marked on the GPS, the ground between two marks is only distance.","Because the GPS gives the goals (caves from the start, most others as soon as you come near; 01, section 4), the ground between two marks is only distance."),
("Spears go through a chest without effect.","Spears go through a chest without effect (N622 finds that enemies cannot be hurt during a charge or a special move). Hiding does not help either: the display says \"0% Visibility\" and they come all the same (N775; also P69, N493)."),
("they come by the clock, not by what you did.","they come by the clock, not by what you did. When the first attack comes differs from game to game, from the first minutes to several days (N303, N162; all reports: 01, section 10), so the quiet beginning is left to chance; N303 was set upon while still learning the keys."),
("And after a fight give a stretch of peace that can be counted on.","And after a fight give a stretch of peace that can be counted on, a sure one at the very beginning too. A display must never promise what the enemies do not keep."),
("many marks on the map from the start (N444) and no hint which one can be entered.","the map gives marks, but no hint what they mean (P573) or which one can be entered. Caves are there from the start, nearly all others show only inside a circle round them, so that a mark seen once is hard to find again (N321); to N444, P334 and N946 it feels as if every goal stood there at once."),
("so you walk all the way out, build, fight off a swarm, and only then may go on.","so you walk all the way out, gather bones, ore and other pieces of armour (N946), build, guard the station against a swarm, and only then may go in again (N284 tells the same way). Timmy waits at the door for days and says no word of it (N377, N318)."),
("boxes fill again when you load;","boxes fill again when you load, those on shelves and some chests even when that is switched off (N170, N445);"),
])
run('10-similar-games.md',[
("| Grounded | 2 | 2 |","| Grounded | 3 | 3 |"),
("| The Long Dark, Palworld, No Man's Sky | 1 each | 0 | |","| Palworld | 2 | 0 | |\n| The Long Dark, No Man's Sky | 1 each | 0 | |"),
("a wheel for quick choice of things (N190).","a wheel for quick choice of things (N190); N836 finds that it understood better what made the first Forest game fun."),
])
run('11-how-ours-could-be-better.md',[
("| A GPS with every goal marked from the first minute | kills wonder (09-3, 09-16) | a map that grows with what you have seen |","| A GPS that gives the caves from the first minute and shows the rest only inside a hidden circle | kills wonder (09-3, 09-16), and a mark seen once is hard to find again (09-10) | a map that grows with what you have seen and keeps it |"),
("After a repelled or avoided raid there are three sure days of rest.","The first one comes only when the first roof has stood for a night, in every game alike. After a repelled or avoided raid there are three sure days of rest. If the game shows that one is hidden, no stranger finds one."),
])
run('00-overview.md',[
("about 30 people (P33) or only five (P730) | reviews, both claims |","about 30 people (P33), 10 to 15 (N321) or only five (P730) | reviews, all three claims |"),
])
run('12-sources.md',[
("Fourteen searches on 2 January 2027 (eleven for the first writing, three for the repair).","Sixteen searches on 2 January 2027 (eleven for the first writing, three for the first repair, two by the second checker)."),
("| Night vision goggles, binoculars, can opener |","| Places of single things, all key cards, a map | gamesradar.com/sons-of-the-forest-item-locations, pcgamer.com/sons-of-the-forest-action-cam-location, pcgamer.com/sons-of-the-forest-rope-gun-zipline-location, pcgamer.com/sons-of-the-forest-winter-jacket-location, progameguides.com (all key cards), guides.gamepressure.com (interactive map for 1.0) | found by the second checker; guides exist, nothing of them is used. Worth opening from another computer |\n| Night vision goggles, binoculars, can opener |"),
])
