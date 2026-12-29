import sys,pathlib
R=pathlib.Path(sys.argv[1])
def ed(f,pairs):
    p=R/f; t=p.read_text("utf-8")
    for a,b in pairs:
        n=t.count(a)
        if n!=1: print("!!",f,n,a[:90]); continue
        t=t.replace(a,b)
    p.write_text(t,"utf-8")
ed("01-gameplay.md",[
 ("Players measured about 24 minutes, one minute an hour, of which 16 to 18 stay after sleeping (P783, N596). A mod that changes the speed of time (tested with version 2.5.2) names 20 real minutes of day and 10 of night as the values of the game itself, 30 in all; P242 also found about 20 minutes of light.",
  "Players measured about 24 minutes, one minute an hour, of which 16 to 18 stay after sleeping (P783, N596). A mod that changes the speed of time (tested with version 2.5.2) names 20 real minutes of day and 10 of night as the values of the game itself, 30 in all; P242 also found about 20 minutes of light, N434 only some ten."),
 ("So the length lies between 24 and 42 minutes, and only a stopwatch in the game can settle it.","So the length lies between 24 and 42 minutes, and only a stopwatch in the game can settle it; the other files point here."),
 ("- Raw meat: half of all meals bring parasites. Cooked, smoked and dried is safe.","- Raw meat: half of all meals bring parasites; raw red crab, angelfish and discus bring food poisoning instead. Cooked, smoked and dried is safe."),
 ("spike tree | skull with a number | tobacco dressing (3 levels less on the notebook page of `014-notebook-venom-wound.jpg`); lily leaf raw 2, brewed 4; tobacco brew 4 |",
  "spike tree | skull with a number | tobacco dressing (3 levels less on the notebook page of `014-notebook-venom-wound.jpg`); lily leaf raw 2, brewed 4; tobacco brew 4; painkillers too, by one player (P191) |"),
 ("below 20 warriors appear who are not real, but whose blows count (Steamah).","below 20 warriors appear who are not real, but whose blows count (Steamah; an undated early guide, Yekbot, names 80 and 50)."),
 ("Three logs at a time (N366).","Three logs at a time (N366) or five long sticks (N755)."),
 ("a big stone struck becomes small ones, a long stick becomes sticks, a coconut two bowls, a bone needles.","a big stone struck becomes five small ones, a long stick two sticks, a stick two small ones, a long bamboo stick two bamboo sticks, a bone two needles (Yekbot), a coconut two bowls."),
 ("Things are laid down, and if they fit together a name appears.","Six things at most are laid down (Gamepressure), and if they fit together a name appears."),
 ("4. Feed it. Stick 1 game hour, charcoal and plank 4 each, leaves and feathers a third to a half (PinDrop).","4. Feed it. In game hours: charcoal and plank 4 each; stick, bamboo stick and droppings 1; small stick, rope, wooden spoon, small pile of leaves, a leaf of molineria, tobacco or ficus 0.5; feather, bird nest, fibre, dry leaf 0.3 (PinDrop)."),
 ("set the pale outline (green fits, red doesn't)","set the pale outline (white fits, yellow asks to clear the plants first, red doesn't; Rutab, 2019)"),
 ("two-handed axe, each blow throws one down; no death by one arrow |","two-handed axe, each blow throws one down; no death by one arrow, for his heavy mask stops hits on the head (TV Tropes) |"),
 ("Whether things of the story can be lost: no by that discussion, yes by N299 |","Whether things of the story can be lost: no by that discussion, possible by N299 |"),
])
ed("00-overview.md",[])
ed("03-progression-and-economy.md",[("**One day** (42 real minutes by PinDrop's figures, 30 by a mod's page, 24 by players; 01, section 4) holds","**One day** (its real length is open: 01, section 4) holds")])
ed("09-what-players-disliked.md",[("**Why.** A day lasts about 24 minutes by players (P783, N596), 30 by a mod's page, about 42 by the figures in the game's files (01, section 4), so a real day's meals fall into less than an hour.","**Why.** By every source a whole day passes in well under an hour of real time (01, section 4), and all its meals fall into it.")])
ed("07-controls-and-interface.md",[
 ("Keys from Magic Game World (keyboard), Corrosion Hour, the news and players;","Keys from Magic Game World (keyboard), Corrosion Hour, the news, three Steam discussions (2019, 2022, 2023) and players;"),
 ("| Notebook | N |\n","| Notebook; map | N; M (Steam discussion, 2023) |\n"),
 ("| Bag | Tab |\n","| Bag; body view | Tab; then the magnifying glass at the right (P783), or C and the magnifying glass |\n"),
 ("| Take a whole stack in the bag | Alt (P705, P506) |","| Take a whole stack in the bag | hold Alt and drag (P705, P506; discussions of 2022 and 2023); not for things on the ground |"),
 ("| Sort the bag | a key of its own, named only in the key menu (P698) |","| Sort the bag | hold Y, a short press does nothing (discussions of 2019 and 2022; P698 found it only in the key menu) |"),
 ("On an Xbox pad the wheel opens with the View button and a stone is thrown with Y (TechRaptor, 2023). A full list of buttons was not found.","On an Xbox pad the wheel opens with the View button and a stone is thrown with Y (TechRaptor, 2023); the cross pressed down sorts the bag (Steam discussion, December 2019, before the rework); LT draws the bow and B closes a talk (news, 2021). A full list of buttons was not found."),
 ("- Four places for games alone and four for shared ones (news, 18 June 2020).","- Four places for games alone and four for shared ones (news, 18 June 2020; numbered 0 to 3 in the files, help pages of the studio)."),
 ("- Faults in saving: 09, point 9 and \"Bugs\".","- One player warns: whoever saves at the camp and then takes \"Save and quit\" as well gets two saves, one of which spoilt the other (Steam discussion, February 2025).\n- Faults in saving: 09, point 9 and \"Bugs\"."),
])
t=(R/"02-content.md").read_text("utf-8")
a=t.index("## Food from animals\n"); b=t.index("## Animals to hunt and keep\n")
new='''## Other food

Newest figures first: PinDrop, version 2.9.5. A dash means "none named".

| Food | Fat | Protein | Remark |
|---|---|---|---|
| Tapir: raw, cooked, smoked, dried, soup | 30, 24, 22, 21, 26 | 100, 80, 75, 70, 90 | S -5, +5, +4, +3 |
| Tapir: burnt, spoiled | 15, 21 | 50, 70 | S -2, -4; spoiled always poisons |
| Capybara: cooked, smoked, dried, soup | 20, 18, 17, 22 | 68, 64, 60, 72 | |
| Peccary: cooked, soup | 16, 15 | 60, 65 | raw 20 fat (Game Rant); smoked 15 and 56 (2018); *not for ours* |
| Tortoise soup | 5 | 10 | 5 C; the shell is the pot |
| Mud turtle soup | 52 | - | fattest food |
| Bone brew | 10 | 15 | 2018 (N818 confirms both in 2025); 30 W, fever -3, poisoning -3 |
| Bag of nuts | 32 | - | found at the docks; Game Rant has 28, and 5 S |

Every soup adds 30 water.

**From older lists,** which may have changed since (the list of 2018 agrees with PinDrop for peccary and for capybara soup, but has 60 protein for cooked capybara):

| Food | Fat | Protein | Other | Source |
|---|---|---|---|---|
| Jaguar or puma (one kind of meat in the files): cooked, soup | -, 5 | 36, 40 | 15 E, 12 E | Steam discussion, 5 September 2018 |
| Arowana: cooked, smoked | - | 31, 26 | 10 E, 8 E | same |
| Peacock bass: smoked, soup | - | 22, 28 | 8 E, 12 E | same |
| Piranha: cooked, smoked, soup | - | 22, 18, 24 | 10 E, 8 E, 12 E | same |
| Soup of mouse, rattlesnake, macaw, larvae or maggots | - | 12, 15, 13, 8 | 5 E; macaw 12 E | same |
| Goliath spider, cooked | - | 12 | S -5 | same |
| Mushroom soup; fruit brew | - | - | 2 to 5 C; 5 C | same |
| Green iguana, cooked | - | 28 | | Entrafun, June 2025 |
| Egg, raw or boiled | 10 | 10 | boiled 1 S; bird nests | Game Rant, August 2022 |
| Small tin (tuna) | 10 | 15 | 15 C (our reading); docks, drug lab | same |
| Large tin (sausages) | 15 | 30 | cave of the plane, drug lab | same |
| Dried beef | 26 | 36 | cave of the plane | same |
| Crisps | 14 | - | 27 C, 5 S; drug lab | same |
| Coffee; tea | - | - | 15 E; 8 E | Steamah |

In 2018 cooked capybara, peccary and jaguar gave 15 energy, and soup 12 to 15. Crab and snail raise sanity (Emm-Archives). **Not found:** honey, prawn, crab and snail in figures, armadillo, caiman, anteater, stingray, small fish, sweets. They stand only in PinDrop's interactive planner, which does not come back as text (asked twice).

'''
t=t[:a]+new+t[b:]
(R/"02-content.md").write_text(t,"utf-8")
ed("02-content.md",[
 ("some 55 values below | PinDrop, Steam discussion of 2018 |","some 70 of them with values below | PinDrop, Bloxodes, Steam discussion of 2018, Game Rant |"),
 ("9 ropes, 26 palm leaves (PinDrop, Bloxodes; Mejoress 6 and 29).","9 ropes, 26 palm leaves (PinDrop, Bloxodes; 6 long sticks by three other guides, one of them with 29 leaves)."),
 ("Costs from Mejoress (April 2024) and Bloxodes; where they differ, both.","Costs from Mejoress (April 2024) and Bloxodes; where they differ, both. How a drawing is learnt: table below."),
 ("PinDrop's crafting calculator holds them, but only as an interactive page.\n","PinDrop's crafting calculator holds most of them, but only as an interactive page; three more guides of 2018 to 2026 know only the older ones.\n\n**Where the drawings are learnt** (Bloxodes; two Chinese guides on Bilibili, 2023 and 2024; Steamah):\n\n| Where | Drawings |\n|---|---|\n| From the start | hut, small shelters, leaf beds, small fire, stone trap, frames |\n| By taking or making something | mud buildings (mud); forge (iron ore or a brick); spike trap (weak spear); rod trap (fishing rod); frog stretcher (blowpipe or dart); drum (skin of a young tapir) |\n| Abandoned village, 46W 26S | dryers, cage trap, campfire, stone ring |\n| Drug lab, 50W 27S | killer trap, grill rack, water collectors, campfire, stone ring |\n| Fishing dock, 51W 19S | water filters, both fish traps |\n| Camp in the bamboo, 52W 17S (Bloxodes 53W 16S) | bamboo smoker; tribal fire starter |\n| Western native camp, 47W 17S | weapon rack; tribal fire starter |\n| Lift, 40W 18S | snare trap |\n| Cave by the plane, 40W 24S | log beds |\n| Eastern native camp, 37W 19S | smoker |\n| Anaconda Island, 35W 26S | rod trap, prawn trap, campfire, stone ring |\n| Spirits | collectors and filters: book at the ship; dryers: village of the Mu'agi; smokers: cave at 47W 37S; killer trap: cave at 36W 32S; snare trap: 38W 37S |\n"),
])
ed("images/index.md",[
 ("a friend sits behind. After September 2024 (furniture). |","a friend sits behind. After September 2024 (furniture). A player's name above the bar was covered by us with a dark box. |"),
 ("blue mattress, clothes, plank floor. |","blue mattress, clothes, plank floor. A player's name above the bar was covered by us with a dark box. |"),
])
k=R/"_work/keep.txt"; L=k.read_text("utf-8").splitlines(); n=len(L)
L=[x for x in L if not x.startswith(("c031 |","c086 |"))]; print("keep",n,len(L)); k.write_text("\n".join(L)+"\n","utf-8")
ed("_work/keep.txt",[
 ("a friend sits behind. After September 2024 (furniture). |","a friend sits behind. After September 2024 (furniture). A player's name above the bar was covered by us with a dark box. |"),
 ("blue mattress, clothes, plank floor. |","blue mattress, clothes, plank floor. A player's name above the bar was covered by us with a dark box. |"),
])
ed("_work/handover.md",[
 ("- All 13 files, 81 pictures with","- All 13 files, 79 pictures with"),
 ("c070 (black).","c070 (black). Dropped after check 1: c031 and c086 (029 and 079), which show a player's name; in 055 and 081 the name is covered (`_work/tmp/repair1/cover.py`)."),
])
