import io, sys, os
BASE = r"D:\Omar Games\games\051-among-the-sleep"
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

M = {}

M["02-content.md"] = [
 ("| every verb: look, crawl, climb, drag, carry, hug | none | 005 to 015 |", "| every verb: look, crawl, climb, drag, carry, hug | none | 005 to 015, 093 to 096 |"),
 ("| only noises and a shadow | 016 to 027 |", "| only noises and a shadow | 016 to 027, 097 to 099 |"),
 ("| the machine, the valve, jars as progress | none | 028 to 035 |", "| the machine, the valve, jars as progress | none | 028 to 034, 102, 103 |"),
 ("| the woman seen from afar | 036 to 048 |", "| the woman seen from afar | 037 to 048, 104 to 106 |"),
 ("| the woman, long scenes | 049 to 070 |", "| the woman, long scenes | 049 to 070, 107 to 110 |"),
 ("| the coat | 071 to 083 |", "| the coat | 071 to 082 |"),
 ("| none any more | 084 to 088 |", "| none any more | 084 to 088, 111, 112 |"),
 ("| woman, furnace | 089, 090 |", "| woman, furnace | 089, 090, 113 to 115 |"),
 ("| + | Museum | white halls, hidden rooms and tunnels | look, listen, find the chest | models, sketches, cut levels, cut ending | none | 091 |\n",
  "| + | Museum | white halls, hidden rooms and tunnels | look, listen, find the chest | models, sketches, cut levels, cut ending | none | 091 |\n\nSome picture numbers are not used, so the ranges have gaps.\n"),
 ("**Layout:** a ring; the way back shows the known rooms changed.", "By the front door a coat on its stand, boots below it, looks like a tall person (picture 098). **Layout:** a ring; the way back shows the known rooms changed."),
 ("The slide behind the round door always leads to the next place.", "The slide behind the round door always leads to the next place. Two lamps on the ring of the round door glow orange while it is shut (picture 030) and green when it opens (102). Outside, dark stars hang from the sky on threads (103)."),
 ("**Layout:** open yard with four arms. Players' least loved level (\"scavenger hunt\", 2020).", "**Layout:** open yard with four arms. The yard lies under shafts of orange light when the child arrives (104, 105) and in cold blue-green later (042, 106). Players' least loved level (\"scavenger hunt\", 2020)."),
 ("A cracked door, the own bedroom in the morning, stairs, kitchen, front door.", "A cracked door, the own bedroom in the morning (087), stairs, the mother in the kitchen (111, 112), front door (088)."),
 ("One house in snow with ground floor, upper rooms and cellar. Five frozen dolls.", "One house in snow (113) with ground floor, upper floor and basement. A player's drawing guide names the child's bedroom with its closet, a second bedroom, an office, a dining room, hallways on both floors, a room reached through a grate upstairs and a basement with the furnace room. Five frozen dolls, the rabbit among them (Wikipedia); two can be seen in the pictures: a knitted brown rabbit with a blue neckerchief (114) and a rag doll with thick red-brown plaits, star collar and stitched eyes (115)."),
 ("Reached through the chapter choice after the end of the story. Several halls,", "Reached through the chapter choice. Players advise going there after the story; one forum user found it open before that (2 November 2017), and one player lost his place in the story by opening it in the middle of a chapter (2021). Several halls,"),
 ("| Storybook \"Five thirsty animals upon a dry dry hill\" | day room; pier | memory 3 |", "| Storybook (Teddy reads from it: \"Five thirsty animals upon on a dry dry hill\", the doubled word stands on screen, picture 012) | day room; pier | memory 3 |"),
 ("On Xbox each is worth 100 points (cheatcc.com, 2016).\n\n| Name | How | Remark |\n|---|---|---|\n| Completed Among the Sleep | finish the story | - |\n| Strike | knock over all bowling pins in the child's room | chapter 1 |\n| Baby Mozart | play all instruments | toy piano beside the television, wooden toy piano after the first pipe of the playground |\n| Bad Lullaby | find the second, broken music box | closets, first side cupboard after the first bridge, small yellow door |\n| House Drawings | all drawings in the house | - |\n| Cave Drawings | all drawings in the playground | - |\n| Forest Drawings | all in the forest | - |\n| Closet Drawings | all in the closets | - |\n| Prologue Drawings | all in the Prologue | Prologue is chosen in the chapter menu |\n| Collector | all drawings | needs all five chapters |\n",
  "On Xbox each is worth 100 points (cheatcc.com, 2016). The last column is the share of Steam players who have it (Steam, 2026-12-25); Steam hides three of the ten.\n\n| Name | How | Remark | Share |\n|---|---|---|---|\n| Completed Among the Sleep | finish the story | - | hidden |\n| Strike | knock over all bowling pins in the child's room | chapter 1 | 37.6 % |\n| Baby Mozart | play all instruments | toy piano beside the television, wooden toy piano after the first pipe of the playground | hidden |\n| Bad Lullaby | find the second, broken music box | closets, first side cupboard after the first bridge, small yellow door | hidden |\n| House Drawings | all drawings in the house | - | 5.9 % |\n| Cave Drawings | all drawings in the playground | - | 5.8 % |\n| Forest Drawings | all in the forest | - | 5.2 % |\n| Closet Drawings | all in the closets | - | 5.0 % |\n| Prologue Drawings | all in the Prologue | Prologue is chosen in the chapter menu | 4.9 % |\n| Collected all drawings | all drawings | needs all five chapters | 4.7 % |\n"),
 ("Several report that a missed drawing means playing the whole chapter again.\n",
  "Several report that a missed drawing means playing the whole chapter again. Accounts differ on the last achievement: two commenters got it only when they played the Prologue after the story (2016, 2017); another held all five chapter awards and still did not get it (2024).\n\n### Where the 50 drawings are\n\nFrom one player's guide on Steam (February 2016, so before the Enhanced Edition; not checked against it). \"Left\", \"right\" and \"middle\" are the three picture doors of the forest hall.\n\n| No. | House | Playground | Forest | Closets | Prologue |\n|---|---|---|---|---|---|\n| 1 | upstairs, left of the stairs | at the start: before the first slide turn round, on the left | left: on the mattress before the crawl to a jigsaw piece | at the very start, behind a door on the left, before the fall | in the closet of the child's bedroom |\n| 2 | behind the piano | under the bench left of the tower | left: left of the tree one climbs to get out | under the table after the fall from the first long drawer | under the bed in the next bedroom |\n| 3 | corner between the two sofas | under the bench at the second roundabout | right: under a corner chair before the first door | in an open pink door, beside a closed yellow door and a changing picture | on a middle-high bookshelf in the hall between bedroom and office (climb) |\n| 4 | living room, corner left of the way into the kitchen | inside the triangle-shaped thing with three round holes | right: corner of the room where the boot drops | in the room of many coats | on the office filing cabinet (climb) |\n| 5 | inside the kitchen island | in the chest under the rock (the guide says behind it, a commenter says inside) | right: where one lands after the hole in the floor | behind a bookcase near the star door, left of the doors to the second long drawer | on a tall bookshelf in the hall near the dining room (climb) |\n| 6 | first cupboard in the corridor after the kitchen | in an owl figure in the maze before going underground | right: under a table at a wall in the forest, left of the first hollow log | behind a closed pink door before the yellow door to the kitchen (take it before the star) | under the dining table, by the wall |\n| 7 | behind the office door | underground, before the owl stone | right: by a sofa near the shore, left of the second log on the way to the key house | behind a closed pink door next to the yellow door, after the star | under a chair in the basement, before the furnace room |\n| 8 | on the office filing cabinets (climb the drawers) | leaving the underground, go left: behind the bench | right: below the key on the ground in the shed | behind a barred door at the right-angle turn past the first bottles | on a shelf in the upper hall (climb drawers, cabinet, three wall shelves) |\n| 9 | right of the shoes in the walk-in closet past the office | on top of the tower | middle: turn right at once, under the farthest bookshelf past the chair | in either of the two yellow doors beside the barred door out of the bottle room | under the bed behind the first door upstairs |\n| 10 | in the closet left of the bed | just before the rope bridge (the guide calls it the musical bridge) | middle: under the bed beside the last grate | behind the blue door at the end of the short corridor after the elephant | under the yellow sofa in the room reached through the upstairs grate |\n"),
 ("| Pyjamas | several colours, in the options menu; number not found |", "| Pyjamas | chosen free in the options menu (Xbox One release and Enhanced Edition). Seen on players' screenshots: blue, pink and purple with yellow moons and stars, lilac with unicorns and rainbow cuffs, turquoise with an animal face on the belly; the total was not found |"),
 ("The places of the 50 drawings one by one, the names of the dolls, the number of pyjamas, the full text of the museum boards, the content of the museum chest. Looked for in: both guides, Wikipedia, cheatcc, PCGamingWiki, all 1,899 reviews;",
  "Drawing places in the Enhanced Edition (the list above is older), the names of the dolls, the number of pyjamas, the full text of the museum boards, the content of the museum chest. Looked for in: both guides, Wikipedia, cheatcc, PCGamingWiki, one Steam guide and one forum page, all 1,899 reviews;"),
]

M["01-gameplay.md"] = [
 ("the child has to cover its eyes, which is the pause key.", "the child has to cover its eyes, which is the pause key (the menu then carries \"Hint: Press ESC to cover your eyes\", picture 014)."),
 ("picture book \"Five thirsty animals upon a dry dry hill\", toy train.", "picture book (Teddy reads \"Five thirsty animals upon on a dry dry hill\"), toy train."),
 ("(all words are scribbles because the child cannot read)", "(printed words are gibberish because the child cannot read)"),
 ("She comes back with a present, carries the child up,", "She comes back with a present, carries the child up (the title glows in the upstairs hall, picture 093),"),
 ("Most frights in the house are nothing, and the best ones.", "Most frights in the house are nothing, and the best ones. Shapes do the same: by the front door a coat on its stand with boots below it looks like a tall person (picture 098)."),
]

M["05-story-and-characters.md"] = [
 ("Everything written is scribble.", "Printed writing is gibberish (players and one press review); what can be read is a child's drawing with the word \"MOM\" (picture 099), letters on toy blocks and the glowing title."),
 ("Bed. Lullaby.", "Bed. Lullaby (picture 094)."),
 ("In the kitchen the mother is crying, an empty wine bottle in one hand, the damaged Teddy in the other.", "In the kitchen the mother sits crying on the floor (pictures 111, 112); by Wikipedia she holds the damaged Teddy in one hand and an empty wine bottle in the other, which she drops."),
 ("The child has to find them frozen in the rooms and thaw them:", "The child has to find them frozen in the rooms (one is a knitted rabbit, picture 114; one a rag doll with plaits, 115) and thaw them:"),
 ("The rabbit doll has dropped out of a window.", "The rabbit, one of the five, has dropped out of a window."),
 ("- **Looks:** see 04. Kind, a bit sleepy, a bit uncanny.", "- **Looks:** see 04. Kind, a little uncanny."),
 ("Voice, knock, light. Never seen.", "Voice, knock, light; never seen in the main story (in the Prologue's flashbacks he is a bright figure, Wikipedia)."),
 ("The five dolls and the rabbit (Prologue)", "The five dolls of the Prologue, the rabbit among them"),
 ("| Paintings | the woman and the well; mother and child reading |", "| Paintings | the woman and the well; mother and child reading (picture 067), then the child alone with the book where the mother was (110) |"),
 ("many players too (\"predictable\" about 62 times in 901 negative reviews).", "many players too: about 62 of 901 negative reviews call the story obvious, thin or heavy-handed (09, point 7)."),
]

M["04-art-and-look.md"] = [
 ("from the 92 pictures in the folder `images`", "from the 100 pictures in the folder `images`"),
 ("| Playhouse outside | black-brown void, dark orange clouds | yellow windows, one lantern | `028-playhouse-island-in-void.jpg` |",
  "| Playhouse outside | black-brown void, dark orange and rust-red clouds; dark stars hang from the sky on threads | yellow windows, one lantern | `028-playhouse-island-in-void.jpg`, `103-playhouse-front-under-hanging-stars.jpg` |"),
 ("| Playground | grey-green and teal fog, black leaves | orange flowers on long stalks work as lamps; one far street lamp | `037-cave-with-orange-plants.jpg`, `042-playground-slide-in-fog.jpg` |",
  "| Playground on arrival | orange and brown, black bare trees | shafts of orange light from holes above | `104-playground-arrival-orange-light-shafts.jpg`, `105-play-tower-and-rope-bridge-in-orange.jpg` |\n| Playground later, the same yard | grey-green and teal fog, black leaves | orange flowers on long stalks work as lamps; one far lamp, cold blue light | `037-cave-with-orange-plants.jpg`, `042-playground-slide-in-fog.jpg`, `106-playground-by-night-spring-rider.jpg` |"),
 ("`061-forest-well.jpg`, `050-forest-hall-empty-frames.jpg`", "`061-forest-well.jpg`, `107-forest-hall-chandelier-and-roots.jpg`"),
 ("| House, morning | striped yellow wallpaper, pale grey | cool daylight, then white-gold light through the edges of the front door | `088-front-door-with-light.jpg` |",
  "| House, morning | cloud wallpaper in the child's room, striped yellow in the hall | warm gold in bedroom and kitchen; daylight in the door panes and a bright line round the opening front door | `087-bedroom-in-the-morning.jpg`, `111-end-mother-crying-in-striped-light.jpg`, `088-front-door-with-light.jpg` |"),
 ("| Prologue | everything in one deep blue, moss-green cupboards | snow glow through an open window | `089-prologue-kitchen-in-snow.jpg` |",
  "| Prologue | everything in one deep blue, moss-green cupboards; warm yellow only in windows and lanterns | snow glow through an open window | `089-prologue-kitchen-in-snow.jpg`, `113-prologue-house-in-snowstorm.jpg`, `114-prologue-rabbit-in-snow-with-lantern.jpg` |"),
 ("books with invented letters. **All writing is scribble, because the child cannot read.** Players love this detail.",
  "books with invented letters. **Printed writing is gibberish, because the child cannot read**, and players love this detail. What can be read is there on purpose: letters on toy blocks, a crayon drawing with \"MOM\" (`099-crayon-drawing-mom.jpg`) and the title that glows in the upstairs hall (`093-title-glows-in-upstairs-hall.jpg`)."),
 ("plump pink hands, short fingers, blue pyjamas with yellow moons and stars, small belly, bare or socked feet |", "plump pink hands, short fingers, blue pyjamas with yellow moons and stars (other colours and patterns can be chosen, see 02), small belly, bare or socked feet |"),
 ("**heavy lids over black eyes, with a white sickle showing below the eye**", "**black eyes with a pale rim; when he looks up at the child, white shows below them**"),
 ("`010-teddy-portrait-in-day-room.jpg`, `009-teddy-on-rug-with-own-hands.jpg`", "`096-teddy-full-figure-in-day-room.jpg`, `009-teddy-on-rug-with-own-hands.jpg`"),
 ("same height, bent, arms down to the knees |", "same height, bent, arms so long that the hands hang almost to the ground |"),
 ("eyes as two white discs. `066-wild-haired-woman-attacks.jpg` |", "eyes as two white discs. `066-wild-haired-woman-attacks.jpg`, `108-wild-haired-woman-far-off-in-fog.jpg`, `109-wild-haired-woman-comes-between-trees.jpg` |"),
 ("| Father | never seen | shadow behind the door, light, voice |\n",
  "| Father | never seen in the main story | shadow behind the door, light, voice; a bright figure in the Prologue's flashbacks (Wikipedia) |\n| Prologue dolls | soft toys of cloth and wool | a knitted brown rabbit with long ears and a blue neckerchief; a rag doll with thick red-brown plaits, star collar and big stitched eyes. `114-prologue-rabbit-in-snow-with-lantern.jpg`, `115-prologue-frozen-doll-behind-icicles.jpg` |\n"),
 ("| Hug | Teddy is held | round soft yellowish glow for about two arm lengths; it covers part of the view |",
  "| Hug | Teddy is held | the bear glows orange-white in the arms and lights the floor only about two steps ahead; his head covers part of the view. `100-hugging-teddy-glow-from-above.jpg`, `101-hug-light-reaches-two-steps.jpg` |"),
 ("| Memory | touch | colour drains, then white |\n",
  "| Memory | touch | colour drains, then white |\n| Memory delivered | the machine has it | light and sparks burst from the round door, its two lamps turn green, a jar lights. `102-round-door-bursts-open.jpg` |\n"),
 ("- **Threat:** outlines only, black in front, no colour in the middle.\n",
  "- **Threat:** outlines only, black in front, no colour in the middle.\n- **False alarm:** ordinary things stacked into a person, as the coat on its stand with boots below (`098-coat-and-boots-by-front-door.jpg`).\n"),
 ("- Let letters be scribbles; it saves translation of props and tells who the hero is.", "- Let printed letters be scribbles; it saves translation of props and tells who the hero is."),
]

M["07-controls-and-interface.md"] = [
 ("Whoever does not know the switch thinks the pad is broken. About 18 reviews complain that \"full controller support\" is not true.",
  "Whoever does not know the switch thinks the pad is broken. The same switch turns the on-screen hints from keyboard and mouse icons into Xbox ones (Steam forum, 2 November 2017). About 18 of 901 negative reviews complain about pad and keys, several that \"full controller support\" is not true (09, point 15)."),
 ("| Subtitles | same letters, grey, lower third, no box behind | hard to read on bright ground; look nice |",
  "| Subtitles | same letters, white, lower third, no box behind (095, 097); Russian uses plainer letters (094) | hard to read on bright ground; look nice |"),
 ("| Blue bear | tiny symbol at Teddy's slot (032) | easily missed |\n",
  "| Blue bear | tiny symbol at Teddy's slot (032) | easily missed |\n| Door lamps | two lamps on the ring of the round door: orange while shut (030), green when it opens (102) | part of the world, not of the screen |\n"),
 ("Load From Last Checkpoint, Main Menu (picture 014).", "Load From Last Checkpoint, Main Menu (picture 014). During the hide and seek game the line \"Hint: Press ESC to cover your eyes\" stands above them."),
]

M["08-what-players-liked.md"] = [
 ("all writing is scribble because it cannot read", "printed words are gibberish because it cannot read"),
]

M["00-overview.md"] = [
 ("After the credits: chapter choice, drawings to collect, Prologue, museum.", "Around the story: chapter choice, drawings to collect, the Prologue and the museum."),
]

M["03-progression-and-economy.md"] = [
 ("(pictures 034, 035, 086)", "(pictures 034, 086, 102)"),
 ("| End of the story | chapter choice in full, museum |", "| End of the story | chapter choice in full; time for the museum (one forum user found it open before the end, 2017) |"),
]

M["10-similar-games.md"] = [
 ("59 % of 39 (Metacritic users)", "59 % of 39 (Metacritic users, score 7.1)"),
]

ok = True
for name, pairs in M.items():
    p = os.path.join(BASE, name)
    t = open(p, encoding="utf-8", newline="").read()
    done = 0
    for old, new in pairs:
        c = t.count(old)
        if c != 1:
            print("MISS", name, "count", c, "|", old[:90].replace("\n", " / "))
            ok = False
            continue
        t = t.replace(old, new)
        done += 1
    open(p, "w", encoding="utf-8", newline="").write(t)
    print(name, done, "of", len(pairs))
print("ALL OK" if ok else "SOME MISSED")
