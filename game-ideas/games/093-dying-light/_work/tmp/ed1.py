import sys
B='/home/claude/gmwork/games/093-dying-light/'
def ed(f,rows):
    t=open(B+f,encoding='utf-8').read()
    for i,(a,b) in enumerate(rows):
        n=t.count(a)
        if n!=1: print('SKIP',f,i,n,a[:70]); continue
        t=t.replace(a,b)
    open(B+f,'w',encoding='utf-8').write(t); print('ok',f)

ed('00-overview.md',[
('| Early sales | 5 million by August 2015, as a player retells it | P283 (not checked) |',
 '| Early sales | 5 million by August 2015, as a player retells it | P283 (not checked) |\n| Players of this game | "more than 16 million players around the world" in the maker\'s words | Steam, 2023-04-06 |'),
('| Bad Blood (Early Access from',
 '| Free step up (5 May 2022) | every Standard Edition became Enhanced free of charge, with The Following, The Bozak Horde, Cuisine & Cargo, Ultimate Survivor and Crash Test. This helped those who already owned the game; people who bought later write that they had to pay for the big bundle (N914, P1010) | Steam, 2022-05-05 |\n| Bad Blood (Early Access from'),
('| Retouched Update (26 June 2025)',
 '| Essentials Edition (on sale in December 2026) | base game, The Bozak Horde, Cuisine & Cargo, Ultimate Survivor, and the 5th and 10th Anniversary, Harran Ranger, Gun Psycho, Volatile Hunter, Retrowave and Shu Warrior bundles; **The Following is not in it** | Steam store, 2026-12-25 |\n| Retouched Update (26 June 2025)'),
])

ed('01-gameplay.md',[
('**No quick travel** between safe zones (N201, P827).',
 '**No quick travel** between safe zones (N201, P827). In co-op one can jump to a friend (Steam, 2015-04-10; P270).'),
('police cars have the hardest (N838, P607).','police cars have the hardest (N838, N724, P607).'),
('they have no part in the story and look much alike (P270).',
 'they have no part in the story and look much alike (P270). More followed: four masked figures in April 2018, four in May, and a hero of Left 4 Dead 2 in 2020 (list in 02, section 12).'),
('- Opens after the prologue;','- Voice chat is open to strangers at the start (P273).\n- Opens after the prologue;'),
('A stranger enters as Night Hunter, or one looks for a match.','A stranger enters as Night Hunter, or one looks for a match. The makers held "Zombiefest" events for this mode, and since January 2016 community maps can hold versus games too (Steam, 2016-01-12).'),
('- Survivors live by the ultraviolet lamp: light takes away the hunter\'s leap (N34).',
 '''- He also rams, sends out a shock wave (P75), breaks single survivors with a finishing move on Q and, late in his tree, wins health back with a counter-blow (P274). The more survivors, the stronger the hunter (P245).
- After spitting he waits about 40 seconds, while a survivor's empty lamp is full again after 9 (N228).
- Survivors live by the ultraviolet lamp: light takes away the hunter's leap (N34). They see him on their round map (N6), time slows for them when he leaps (N228), and their weapons don't wear out in this mode (P75).'''),
('- Reward: gold weapons and boosters (N185, P245).',
 '- Reward: gold weapons and boosters (N185, P245). The chance of gold grows with the player\'s rank (P75), and losers get something as well (P276, P291).'),
('- Invasions can be off, only at night, or always (P902).','- Invasions can be off, only at night, or always, and their frequency can be set (P902, P245).'),
('## 11. Difficulty\n','''### Exact numbers of versus play
From the last balance patch (Steam, 2022-05-03). "Before" is the value it replaced.

| Hits to destroy a nest | Now | Before |
|---|---|---|
| Throwing knives | 9 | 200 |
| Heavy weapon, charged blow | 10 | 5 |
| Heavy weapon, one-handed or two-handed | 13 | 10 |
| Dropkick | 14 | 7 |
| Tackle | 18 | 13 |
| One-handed weapon | 24 | 18 |
| Knife | 25 | 30 |
| Kick | 30 | 20 |
| Arrow or bolt | 32 | 18 |
| Fists | 33 | 20 |
| Mine | 200 | 5.5 |
| Buggy | 2.5 | 2 |

| Other value | Now | Before |
|---|---|---|
| Hunter's ultraviolet shield | 2.5 s | 2.1 s |
| Pause after his ground pound | 1 s | 1.5 s |
| Spit goes off after | 1.1 s | 1 s |
| Poison spit | 24 % damage a second within 4.5 m | 30 %, 6 m |
| Tackle throws back by | 17 m | 12 m |
| Shock wave of a leap reaches | 4.5 m | 5 m |
| C4 lies for | 50 s | 25 s |
| Special flares burn for | 20 s | 25 s |
| Grace after getting up from a knockdown | 0.6 s | 1.5 s |

Every booster now works as a Night Hunter booster there: 105 seconds, 10 % faster, 10 % more damage, 35 % less damage taken. The hunter can no longer climb ledges, only the outsides of houses. Some things were taken out of the mode; players name the shield and the revolver Last Wish and miss them (N527, N612, N639).

**What to learn:** the makers balance by counting blows, not by feeling. The mine fell from the best tool against a nest to the worst because it made the rest useless (the reason is a guess).

### New Game Plus
After the main story one starts it again and keeps all levels, abilities and things (P31, P129, P236). It can be repeated as often as one likes (P215). Enemies grow somewhat stronger (P236).

| Point | What players say |
|---|---|
| Harder | Demolishers wear huge armour; the one in Rais' pit takes very long, and the Bozak Horde within its time is nearly impossible (P193) |
| Broken | after 290 hours N545 writes in 2021 that a game-breaking fault of the second round was never mended |
| Worth it? | P269 played seven rounds; P696 sees no reason to begin again |

## 11. Difficulty
'''),
('Critics say that Hard and Nightmare only make',
 'Hidden joke weapons and weapons from orange or gold blueprints can\'t be used on Nightmare (P245, P493), but its traders do sell ammunition (P493). Critics say that Hard and Nightmare only make'),
('| Extraction, sewers |',
 '| Radio tower of the Old Town | the mast suddenly blows up and throws the player into fire, which goes on taking health; then he climbs without the hook (N960, N260, N932) | he burns to death before he can act (N960) | go in with full health (guess) |\n| Extraction, sewers |'),
('the keys are W A S D and then F (N436, P694) | very short time for the last one (N891) |',
 'the keys are W A S D, then F many times (N436) or held twice (N139). The first sign comes without warning in the middle of a film, in answer to a thrown knife (N960) | a miss kills at once (N960); the last sign leaves about half a second and follows false moves (N891) |'),
('| The Mother | fists only | no hints (N412) | dodge, strike |',
 '| The Mother | first a talk with two answers, then, if one refuses her, a fight with fists only | N958 only wanted to hear her out, and the bomb started at once; the fight gives no hints (N412) | the answer is the ending: read it as a decision. Dodge, strike |\n| Seeing the other ending | start the last chapter again and answer differently (N143) | P734 needed long to find the way back | look in the menu for the chapter, not for a save |'),
])

ed('02-content.md',[
('| **Bozak\'s arena** | course of rooms full of traps | The Bozak Horde | P841, N62 (an abandoned stadium, P85, N59) |',
 '| **Bozak\'s arena** | abandoned stadium turned into a course of traps, with great differences in height | The Bozak Horde | P85, N59, P841, N892 |'),
('''| Post office of the ghost town (The Following) | the same small town: four screamers, endless Virals, one locked door per house, no sign on the map | N960 |
''',''),
('| Ghost town | four screamers cry in empty houses of the Countryside | P245 |',
 '| Ghost town | small empty town on the right side of the map of the Countryside, with the post-office task. Four turned small children cry in the houses and can be heard from far off. Endless Virals while one is inside, no sign on the map, one locked door for each house, one child high up in a tower, a Bomber right behind one door | P245, P670, N960 |'),
('| Mario-like level | secret area',
 '''| Named quarantine zones | Stuffed Turtle and Bright Mountain Tunnel in the Slums, Striped Dragon Hotel in the Old Town | Steam, 2020-10-27 |
| Underground car park | several Volatiles that dodge arrows shot from behind | N982 |
| Tunnel behind the power station | full of Volatiles; the hook doesn't hold, the ladder hangs from the ceiling | N982 |
| Container yards | search for a key card without a hint which of two yards it is | N978 |
| Pylons of Infamy Bridge | a blueprint on the first one; the cut-off part of the bridge can be reached by swimming and is full of gauze and loot | P366 |
| Floor 13 of the Tower | blood and an empty cradle | P273 |
| Dam | inside, the small map shows nothing below ground | N960 |
| Mario-like level | secret area'''),
('| 9 "On the air" | sewers | find the way to the Old Town | darkness, a guide who betrays Crane | picture 025 (name translated from Russian), P1011 |',
 '| 9 "On the air" | sewers | find the way to the Old Town. Jammers all over Harran keep every call inside the walls, so nobody can ask for help (P900, P273) | darkness, a guide who betrays Crane | picture 025 (name translated from Russian), P1011 |'),
('light a sign of fire on a house to show the world that people live here; jets destroy it | rooftops, rifles | P1011 |',
 'because no radio gets through, light a sign of fire on a house to show the world that people live here; jets destroy it. 48 hours are named until the bombs, but the clock isn\'t real: one can do side jobs for a week (N232) | rooftops, rifles | P1011, P900 |'),
('| 12 | Old Town | climb the radio tower and speak to the world | longest climb so far | P900, N64 |',
 '| 12 | "Antenna", a small third district (P284, P660) | climb the radio tower and speak to the world; the mast blows up under way | fire, climb without the hook; P640 calls it the worst climb | P900, N64, N960 |'),
('| 14 "Extraction" | sewers, skyscraper | run to Rais, last fight, keep the file | solo | picture 047, N916 |',
 '| 14 "Extraction" | sewers, skyscraper | run to Rais, who has climbed the tower alone with one arm and fires a rocket launcher (N910); last fight with only a knife (N548, P311), keep the file, wave off the GRE\'s helicopter (P363) | solo | picture 047, N916 |'),
('### Main steps of The Following (from P900, P1011 and P245)\n',
 '### Main steps of The Following (from P900, P1011 and P245)\nIt begins about a week after the main story (P900).\n'),
('| 6 | Race to the dam in 6 minutes (N341). |','| 6 | Tolga and Fatin call: they are out of Harran and had kept a chair for Crane, who refuses (P245, P373). Race to the dam in 6 minutes (N341). |'),
('| 7 | The Mother tells the truth; choice: launch the bomb or fight her. |',
 '| 7 | The Mother tells the truth. The choice lies in the talk with her: one answer starts the bomb at once (N958), the other leads to the fight. To see the other ending, play the last chapter again (N143). Endings in 05, item 19. |'),
('| Aliens\' menu | The Following: feeding "aliens" | odd | N818 |',
 '''| Aliens' menu | The Following: feeding "aliens" | odd | N818 |
| Fort Jefferson | Jeff believes he is a commander, builds a fort and gives orders | funny, then sad | P1011, picture 044; "Fort Jefferson's fearless commander" in Steam, 2020-02-20 |
| The boy who breeds infected | a child keeps them as others keep pets; it made P624 furious | dark | P624 |
| The child and the dog, the doll house | two quests P1011 names as the most human | gentle | P1011 |
| Lost notes | the notes of a field reporter lie in an internet cafe | quiet | P472 |
| The man in the gas mask | wants a bag from the bottom of a lake | odd | P472 |
| Forgotten glasses | go back for a pair of glasses | errand | N924 |
| Jasir's end | the head of the village wants to take his life; the quest starts only when one has gone far away | dark | N678 |
| Missing people | The Following: one of them sits in a store that opens only through another side quest | hated, no hint | N678 |
| Bursting water pipes | The Following: once begun it can't be left | annoying | N563 |
| Weapon against aliens | a man prepares for them | comic | P407 |
| The skull, the uncle who ate the dog | two odd jobs | black humour | P407 |
| "Detective Style" | a quest name one player remembers | | P407 |
| "The Clinic" | later quest; gives the blueprint for quiet ammunition a place in the story | | Steam, 2017-12-19 |
| Light bulbs on Infamy Bridge | screw in new lamps high over the water | proud | P293 |
| "Launch" (translated) | start a small submarine; it explodes, no reward | comic | N985 |
| Password poem | The Following: a verse hides the word | riddle | P235 |
| The beeping radar | The Following: find a person by a sound that grows faster | search | P624, P1011 |
| First pistol | a man in the Tower asks for the player's first gun | hard choice | P528 |'''),
('| Shields | from later packs | |','| Shields | from later packs | taken out of versus play (Steam, 2022-05-03; N527, N612) |'),
('| V-40 Suspender | holds enemies in the air | Astronaut Bundle | Steam, 2021-08-18 |',
 '''| V-40 Suspender | holds enemies in the air | Astronaut Bundle | Steam, 2021-08-18 |
| V-23 Eraser, V-27 Shifter | laser rifle; a gun that moves things | the same bundle | Steam, 2021-08-18 |
| Gut Render | chainsaw | free, with patch 1.49 | Steam, 2022-05-04 |
| Snowstorm | launcher that freezes | winter event | Steam, 2021-12-16 |
| Volkatronix | bullets with electricity | Christmas 2019 | Steam, 2019-12-21 |
| Van Crane's boomerang | comes back when thrown | Van Crane bundle | Steam news |'''),
('| **The Bozak Horde** | arena course of tasks against the clock, led by the mocking voice of Bozak; three deaths in all, then back to the first task (N62); 1 to 4 players | Bozak Bow, arrow blueprints by feats and time (P75), gold weapons |',
 '| **The Bozak Horde** | 20 tasks in one go against the clock, led by the mocking voice of Bozak; about 30 minutes; own things stay outside and the clothes are changed (N892); running, searching, holding out, carrying bombs (P247, N892); three deaths in all, then back to the first task (N62); 1 to 4 players | see the table below |'),
('| **Prison Heist** | reach the armoury as fast as possible; two giants at the end; the faster, the more time for five locked chests (N910, P276) | gold weapons, King parts |',
 '| **Prison Heist** | reach the armoury as fast as possible; giants at the end, two for N910, three for P528; the faster, the more time for five locked chests (N910, P276) | gold weapons, King parts; the soldiers at the gate drop a first rifle and can be fought again and again, with a stash beside them (P528, P312) |'),
('| **Hellraid** | dungeon through an arcade machine in the Tower; ranks, own weapons bought with coins; Raid mode and, since June 2021, Story mode; wands, potions, crystals |',
 '| **Hellraid** | dungeon through an arcade machine in the Tower; clear a room, open the door, about 30 minutes a round (N892); ranks, own weapons bought with coins; Raid mode and, since June 2021, Story mode; details below |'),
('| **Community maps** |','| **New Game Plus** | the main story again with all levels and things, stronger enemies (01, section 10) | | P269 played it seven times |\n| **Community maps** |'),
('## 11. Community events\n','''### The Bozak Horde: what each round brings

| Feat | Prize | Source |
|---|---|---|
| finish once | the Bozak Bow, a mask | N892, N62 |
| kill ten runners with the bow | electric arrows | P156 |
| kill ten Toads with the bow | fire arrows | P156 |
| finish within 30 minutes (N62 says 31) | explosive arrows | P156, N62 |
| do only the first part of the tasks | a slip that the quartermaster changes for a gold weapon | P363 |
| be the last friend alive in co-op | an achievement; one lost life can spoil it | P844, N892, N988 |

The advice of P156 is to plan three rounds: bow, then both kinds of arrows, then speed. The Bozak Horde and the prison have doors of their own in the Tower, there and back (P363).

### Hellraid in detail
A power cut in the Tower leads to an old arcade machine in the cellar; behind it lies a stone dungeon taken from a fantasy game that Techland never finished (Steam, 2020-04-29, 2020-06-26). Up to four play. Camouflage is forbidden (Steam, 2020-08-07).

| Date | What came | Source |
|---|---|---|
| August 2020 | three floors, coins for weapons that can be taken back to Harran | Steam, 2020-08-13 |
| September 2020 | ranks Shieldbearer and Thunder Lord; weapons Lightning Swan and Thunder Eagle, the shield Shock Bearer; bounties; notes about Lord Hector | Steam, 2020-09-30 |
| June 2021 | Story mode beside Raid mode; bow Corrupted Justice; rank Vanquisher with the hammer Bonecruncher; own things needn't be put away any more | Steam, 2021-06-07 |
| October 2021 | quest "Imprisonment", which opens the armoury; the helper Lucius; three challenge rooms; Fire Wand; potions of endurance, speed and power | Steam, 2021-10-14 |
| December 2021 | a writing room, the character Anat, the enemy Sir Asmorod, Dark Wand | Steam, 2021-12-09 |
| May 2022 | Deathbringer, the only gun there; 13 blueprints through trials; five crystals; spikes and barrels that blow up; weapons at half the price | Steam, 2022-05-02, 2022-05-05 |

| Crystal | Gain | Price |
|---|---|---|
| Red | double damage | breath comes back slowly |
| Blue | faster | half damage |
| Green | health comes back fast | breath comes back slowly |
| Yellow | each hit is critical, less breath used | 15 % slower |
| White | double damage, less damage taken, less breath used | health doesn't come back |

**Not for ours:** wands, potions and magic crystals. The good idea in them is clean: *each strength costs another one*. Use tools instead, such as a heavy battery pack (strong, but slow) or running shoes (fast, but no room in the bag).
What players say: three lives for a round (N946), an achievement for a round without a death (N868), too dark for the eyes (P1034), doors that stay shut because an enemy didn't appear (N988, N668).

## 11. Community events
'''),
('| Double XP | twice the points | |',
 '| Double XP | twice the points | |\n| Summer Madness | HyperMode and Super-Crane at once, in several summers from 2019 | |\n| Undying Love (February) | a million co-op quests together | a crossbow and a paint for the buggy; **not for ours** (romance): make it a day of friends |'),
('## 12. Add-ons and packs\n41 are listed on Steam; names found in the saved texts:\n',
 '## 12. Add-ons and packs\n41 are listed on Steam; names found in the saved texts:\n'),
('Harran Tactical Unit, Savvy Gamer, Astronaut, Van Crane, Snow Ops, Dieselpunk |',
 'Harran Tactical Unit, Savvy Gamer, Astronaut, Van Crane, Snow Ops, Dieselpunk, White Death, Classified Operation, Wild West, Winter |'),
('## 13. Achievements\n','''**Other people to play.** They are chosen at the stash, alone or in co-op, and change only the look:

| When | Who |
|---|---|
| 13 February 2018 | the Harran Fighters: Khaleel Zouba, Jurn Nemenfedl, Dallan Kavanagh |
| 26 April 2018 | The Masquerade: Loan Shark, Pale Specter, Original Punster, Flayed Man |
| 15 May 2018 | Masquerade Encore: Torero, Woodworm, Superstar, Intimidator |
| 27 October 2020 | Bill, a guest from Left 4 Dead 2 |

Source: Steam news of these days. P270 (April 2018) misses a part in the story for them and finds that they look alike.

## 13. Achievements
'''),
])
