import re
def ed(f,pairs):
    t=open(f,encoding='utf-8').read()
    for a,b in pairs:
        assert t.count(a)==1,(f,t.count(a),a[:80]); t=t.replace(a,b)
    open(f,'w',encoding='utf-8').write(t)
ed('01-gameplay.md',[
('on the notebook page of picture c014)','on the notebook page of `014-notebook-venom-wound.jpg`)'),
('(notebook, picture c014, an early version)','(the same page, an early version)'),
('(P18; picture c016)','(P18; `016-unreal-warriors-out-of-the-fog.jpg`)'),
('(such as 41W 22S, picture c019)','(such as 41W 22S, `019-watch-with-coordinates-at-sunset.jpg`)'),
('palm or banana leaf (picture c008)','palm or banana leaf (`008-notebook-platform-materials.jpg`)'),
('(notebook, picture c003; a player','(`003-notebook-eternal-flame.jpg`; a player'),
])
t=open('01-gameplay.md',encoding='utf-8').read()
t,n=re.subn(r'"Picture c008" is [^.]*?`_work/cand`\.','Names such as `008-notebook-platform-materials.jpg` are pictures in `images/`.',t); print('src',n)
open('01-gameplay.md','w',encoding='utf-8').write(t)
ed('07-controls-and-interface.md',[
('(pictures c031, c045)','(`029-co-op-friend-in-the-tin-hut.jpg`, `043-stranded-blue-boat.jpg`)'),
('| Lower left | Ring round a brain (sanity)','| Lower left | Ring round a head with its brain (sanity)'),
('watch for an empty need, each with a number; a radio when a talk waits | when there is one |','watch for an empty need, each with a number (Gamepressure, players); a small radio when a talk waits (`069-new-talk-by-radio.jpg`); a breastplate (`033-village-family-round-the-fire.jpg`, meaning not proven: worn or damaged armour) | when there is one |'),
('| new pages, a new talk |','| new pages, a new talk; for a moment also a line at the top right, "new dialogue unlocked" (translated, same picture) |'),
('| always; key list can be switched off |','| always; the key list can be switched off, it is long (`030-painted-boxes-with-plantain-lily.jpg`) |'),
('| Name and a thin health bar | co-op |','| Name and a thin health bar, and a sign while they sleep (`081-friend-asleep-in-the-hammock.jpg`) | co-op |\n| On a table or shelf | Small white rings where a thing may be put down (`055-bananas-on-the-table.jpg`) | when looking at it |'),
('(pictures c003, c008, c014)','(`003-notebook-eternal-flame.jpg`, `008-notebook-platform-materials.jpg`, `014-notebook-venom-wound.jpg`)'),
])
ed('02-content.md',[
('(bamboo form read from picture c008)','(bamboo form read from `008-notebook-platform-materials.jpg`)'),
('newspapers, posters, letters; pictures c040, c065 |','newspapers, posters, letters; `038-poster-jake-higgins-assassino.jpg`, `061-room-with-newspapers.jpg` |'),
('| Achievements | 68, of which 50 are named below | Steam |','| Achievements | 68, all named below | Steam, Exophase, Vandal |'),
('Buildings | 118 with their bamboo forms; 63 stand below with costs','Buildings | 129 drawings in the notebook with their bamboo forms; 63 stand below with costs'),
])
t=open('02-content.md',encoding='utf-8').read()
i=t.index('68 on Steam; shares of 25 December 2026'); j=t.index("PinDrop's file text asks for 1,000 km")
new='''68, forty for the game itself and 28 that came later with Spirits and the animals. The first figure is the share of all Steam owners (Steam, 25 December 2026; its page lists none below 7.1 %), the second in brackets the share among the 45,968 players whom the site Exophase follows. Those are keener than the average (guess), so compare only within one column.

| Achievement | For | Steam | Exophase |
|---|---|---|---|
| Caveman | first tool | 82.1 | (97.3) |
| The first step to greatness | die | 72.6 | (84.4) |
| I made fire! | light a fire | 69.1 | (88.4) |
| Fresh Water | drink safe water | 68.5 | (83.5) |
| Welcome to the jungle | outlive one night | 67.5 | (83.8) |
| I'm saved | save in a shelter | 48.8 | (66.0) |
| Self-defense | kill a tribesman | 44.3 | (59.9) |
| Home Sweet Home | build a shelter | 41.4 | (60.1) |
| You are not prepared | finish the tutorial | 40.9 | (63.2) |
| Leeches, leeches everywhere | pluck 50 | 27.8 | (40.0) |
| Improvise, adapt, survive | maggots on an infected wound | 24.7 | (37.2) |
| Tastes like chicken... | eat human flesh | 23.3 | (34.2) |
| Globetrotter | walk 64 km | 18.4 | (24.9) |
| Got to catch them all | 12 kinds of wound and illness | 16.9 | (23.5) |
| Pyromaniac | 4 fire tools | 11.7 | (17.1) |
| Making progress | one skill at its top | 7.8 | (10.3) |
| Going back home | tortoise soup in its shell | 7.1 | (11.2) |
| King of the jungle | rattlesnake, jaguar, puma, caiman, 3 kinds of spider or scorpion | 7.1 | (12.6) |
| Soul Vine | first brew in the stone bowl | - | (50.3) |
| Am I losing it? | strike down an unreal warrior | - | (37.8) |
| I have it! | make the cure | - | (14.3) |
| It's all over, again | bad ending | - | (13.6) |
| Just, wait for me... | good ending | - | (12.9) |
| Gotcha! | 9 water animals | - | (9.7) |
| Librarian | read 50 texts | - | (9.3) |
| I don't need to sleep | 5 levels of insomnia | - | (8.7) |
| Do you want to play with a snowman? | 3 packets | - | (8.5) |
| Greedy | carry the gold sack to the end | - | (7.9) |
| Keeper of the flame | one fire for more than 5 days, normal level or harder | - | (7.5) |
| Casted Far Away | find William | - | (7.1) |
| Iron Man | full metal armour | - | (5.6) |
| I made it | 10 days on King of the Jungle or harder | - | (5.1) |
| It's all their fault | find the green mushroom | - | (5.0) |
| Cartographer | 60 places | - | (2.7) |
| Gardener | 12 kinds of plant | - | (2.5) |
| Pacifist | as "I made it", without killing, traps, or harming nests | - | (2.4) |
| Vegan! | 25 days on plants and mushrooms, normal level or harder | - | (2.3) |
| Green Hell | the story on the hardest level | - | (2.2) |
| Mr... I don't feel so good | ten troubles at once | - | (1.8) |
| I'm not afraid of any work | all 7 challenges | - | (1.7) |
| **Animals:** A new friend; Emotional support; Circle of Life | an animal in a pen; stroke one; breed one | 10.4; -; - | (9.4; 4.8; 2.9) |
| **Spirits, deeds:** Molineria-man; Cleaning volunteer; Rest in peace; Cage opener; Babysitter; Fishing in troubled waters; Handyman | heal a villager; 10 waste piles; 10 bodies; 9 women; 9 children; 5 fishermen; 10 totems | 15.7; 11.7; 11.5; 11.4; 11.2; 11.0; - | (11.5; 6.8; 6.3; 6.2; 5.9; 5.8; 3.1) |
| **Villages found:** Oyohua Mu'agi; Oyohua Un'garaca; Oyohua Habbacu; Are we there yet? (Yabahuaca) | reach them | 7.2; -; -; - | (7.6; 4.5; 2.3; 2.2) |
| **800 points of trust:** Mu'agi Friend; Un'garaca Friend; Habbacu Friend | | - | (3.1; 2.4; 1.9) |
| **Trials:** The Ritual of Mu'agi; of Un'garaca; of Habbacu; Work hard, play hard (the last one) | | - | (3.0; 2.4; 1.9; 1.8) |
| **Legends:** The Legends of Mu'agi; of Un'garaca; of Habbacu | all of one village | - | (2.2; 1.9; 1.6) |
| This is Jake Higgins... | report to the base by the boat's radio | - | (3.2) |
| Map Collector | 5 maps of Spirits | - | (2.5) |
| This is how it began | finish the story of Spirits | - | (1.7) |
| Thats the spirit! | every award of Spirits | - | (1.2) |

Read as a funnel, on Exophase: half of the players take the first brew, one in seven sees an ending, one in thirteen finds the first village of Spirits, one in sixty finishes it.

'''
t=t[:i]+new+t[j:]
open('02-content.md','w',encoding='utf-8').write(t)
ed('03-progression-and-economy.md',[
("(we take it for the soundtrack of 1 Sept 2023, guess)","(the soundtrack of 1 September 2023, 1.99 dollars)"),
("gives no share below 7.1 %, which fits.","gives no share below 7.1 %, which fits. Among the keener players on Exophase it is 13 to 14 % for each ending and 1.7 % for the end of Spirits (02, \"Achievements\")."),
('| Story by the shop page | "25+" | Steam |','| Story by the head of the studio, for newcomers | 10 to 15 | GamingBolt, December 2019 |\n| Story by the shop page | "25+" | Steam |'),
])
ed('00-overview.md',[
("| Team | 5 people made the first tries in 2016 (news, 4 May 2026); a player speaks of 13 in 2019 (P115). No head count of the studio was found | as named |",
 "| Team | 4 or 5 people made the first tries in 2016 (Edge: 4; news, 4 May 2026: 5); a player speaks of 13 in 2019 (P115); 22 employees in October 2020, 15 of them from Techland, some with Dead Island behind them (Edge). A later head count was not found | as named |"),
("| Languages | 20 for texts, English and Chinese voices | Steam |","| Voices | Jake: Brandon Fague, Mia: Marta Da Silva | Cultured Vultures |\n| Languages | 20 for texts, English and Chinese voices | Steam |"),
("| Scores | Metacritic 78 (PC), 78 (PS4), 84 (Xbox One); Nintendo Life 8/10, The Games Machine 8/10, Screen Rant 4/5 | Wikipedia |",
 "| Scores | Metacritic 78 (PC, 13 reviews), 78 (PS4), 84 (Xbox One); OpenCritic 79, 58 % recommend it. Single papers: 08, \"The press\" | Wikipedia, Metacritic, OpenCritic |"),
])
