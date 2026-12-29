exec(open('/home/claude/gmwork/games/087-the-forest/_work/tmp/edit1.py',encoding='utf-8').read().split("ed('01-gameplay.md'")[0])
ed('02-content.md',[
("There is no general chest: each store takes only its own kind, many things such as circuit boards or lizard skins can be put nowhere (N545, N560, N752, N773), a cupboard holds 12 things (N837), and what lay on it is lost when it is smashed (N752) |","There is no general chest, see \"Storing\" below |"),
("the only clue, a photo of this body with an arrow and the word \"keycard\", lies far away on the ground before the laboratory door (N608);","the clue told of, a photo of a dead body with the card in its hand, an arrow and the word \"keycard\", lies not here but far away, on the ground before the laboratory door (N608); by the card itself nothing points to it (N970);"),
])
ed('07-controls-and-interface.md',[("| N773, P123 |","| N773 |")])
ed('09-what-players-disliked.md',[
("The best example: the only picture that shows where the keycard is lies on the ground before the very door that asks for it, a whole journey away from the card (N608, N924).","The best example is the keycard: the photo of a dead body with the card in its hand lies on the ground right before the door that asks for it (N608), while the card is in a cave on the other side of the map (N896, N924). N883 had met a hint earlier but did not see that it meant another cave; N970 calls the pictures and the task \"explore the wet cave\" useless as guidance."),
])
ed('01-gameplay.md',[
("What stays unsaid: that enemies","What stays unsaid: how sleep works, that weapons never wear out, that enemies"),
])
ed('12-sources.md',[
("Shares by year (09-1,","| S01 | no general chest or store | negative | 18 of 1000 | 12 of 18 (all read) | chest, storage, cabinet, cupboard |\n\nShares by year (09-1,") if False else ("### Full patterns\n\n```\n","List S01 (no chest that takes everything) was added in the first repair, 2026-12-29: 18 of 1,000 negative reviews hold one of its words, all 18 were read, 12 of them miss such a store (N45, N194, N540, N545, N560, N752, N758, N773, N778, N837, N941, N964). It was run with `gm reviews 087`, not with `count.py`.\n\n### Full patterns\n\n```\nS01  \\bchests?\\b|storage|cabinet|cupboard|\\bbox(es)?\\b[^.]{0,30}stor|stor\\w+[^.]{0,30}box|储物|储存|шкаф|хранилищ|収納|창고|cofre|sandık\n"),
("| Boss | under a minute (P975)","| Enemies in peaceful mode | in the caves (P456, P493); none but the boss (N965) | gives both |\n| Changing the difficulty | not possible after the start (P722, N686); by typed console yes (P493) | gives both |\n| Whether sleepers are attacked | no (N357, 2018; N965, 2026); in early versions yes (P37, 2014; P119, 2015) | takes the later ones as the rule |\n| What a garden yields | plenty, seeds come back (P436); nothing comes back (N682); nearly useless (N773) | gives all three |\n| Joining a running game | not possible (N736, N905); in 2016 strangers came \"anytime\" (P139) | takes the later ones as the rule |\n| Damage between friends | cannot be switched off (N837); can (P674) | gives both |\n| Lizard skins | can be stored nowhere (N560); the makers built a skin rack for them (news, 2016-08-04) | follows the makers |\n| Boss | under a minute (P975)"),
("amounts for the warm suit, bone arrows, spear bag |","amounts for the warm suit, bone arrows, incendiary spear, spear bag; how much most stores hold |"),
("| Length of a day in minutes |","| Length of a day in minutes; length of the waiting time between two sleeps; time a plant needs |"),
])
