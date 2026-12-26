base = "D:/Omar Games/games/051-among-the-sleep/"
def patch(name, edits):
    p = base + name
    t = open(p, encoding="utf-8").read()
    for old, new in edits:
        n = t.count(old)
        if n != 1:
            print(f"!! {name}: {n} x {old[:70]!r}; FILE NOT WRITTEN")
            return
        t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print(f"{name}: {len(edits)} edits")

patch("07-controls-and-interface.md", [
 ("| Action | Keyboard and mouse (player, 2016) |", "| Action | Keyboard and mouse (player, 2016; controls screen of July 2019, picture 118) |"),
 ("| Throw | throw while holding (key not found) | left shoulder button | not found |", "| Throw (while holding) | **no key until one is set** (\"Throw Object: None\") | left shoulder button | not found |"),
 ("| Carried things | not found | Y on Xbox, cross up on PC | not found |", "| Carried things (\"View Memories\") | Tab | Y on Xbox, cross up on PC | not found |\n| Turn a held thing (\"Rotate Object\") | R | not found | not found |"),
 ("| Lean round a corner | exists, key not found | not found | - |", "| Lean round a corner | Q left, E right | not found | - |"),
 ("- **Changing keys:** a buyer of 2015 could not change the movement keys (he is left-handed); a buyer of 2020 was \"glad Among the Sleep allows the player to rebind the controls\". So it came with an update; which one was not found.",
  "- **Changing keys:** a buyer of August 2015 could not change the movement keys (he is left-handed); a buyer of 2020 was \"glad Among the Sleep allows the player to rebind the controls\", and the controls screen of July 2019 lists a key for each action (picture 118). So the movement keys probably became free with an update (guess: the patch notes name none; patch 1.0.1 of May 2014 only added the missing rebinding of \"Throw Object\" for pads)."),
 ("- **Trap at the first start:** two players (2019, 2025) found no keys assigned at all; pressing \"default\" in the menu helps.",
  "- **Trap: throwing has no key.** The controls screen reads \"Throw Object: None\" (picture 118), and the closets cannot be passed without throwing (02, Chapter 5); players of 2021 and 2025 stumbled over it. One player (2019) found no keys assigned at all at his first start and advises setting the controls to default."),
 ("- **Up and down swapped:** not possible on the phone (Pocket Gamer, July 2026).",
  "- **Up and down swapped:** on PC a box \"Invert Look Up/Down\" (picture 118); not possible on the phone (Pocket Gamer, July 2026)."),
 ("The **main menu** and the options screen could not be shown: the only pictures (PCGamingWiki) are too small.",
  "The **options** are four screens of thin white storybook letters on black (pictures 116 to 119; PCGamingWiki, July 2019, 526 pixels wide, nothing larger found). No picture of the **main menu** was found."),
 ("""| Picture | field of view 60 to 90, edge smoothing on or off, depth of field, brightness, window or full screen | PCGamingWiki; Steam news; reviews |
| Sound | effects, ambient, music; speaker arrangement | PCGamingWiki; Steam news |
| Play | dot on or off, spoken comments of the makers, pyjamas, languages | Steam news |
| Input | mouse speed, smoothing, "Use Joystick", keys | PCGamingWiki; reviews |""",
  """| General | subtitles on or off, spoken comments of the makers, dot on or off, field of view (60 to 90), language, pyjamas with a small preview | picture 116; PCGamingWiki |
| Video | resolution, quality level, full screen, gamma ("Adjust"), SSAO, FXAA edge smoothing, depth of field, V-Sync, dynamic light shafts | picture 117 |
| Audio | master, effects, ambient and music volume, a 5.1 switch | picture 119 |
| Controls | mouse speed and smoothing, up and down swapped, "Use Joystick", all keys | picture 118; reviews |"""),
 ("| **Not there** | sway off, blur off, fear distortion off, vibration off, text size, captions for sounds, content warning, difficulty | reviews; PCGamingWiki |",
  "| **Not there** | sway off, motion or fear blur off (only depth of field has a switch), vibration off, text size, captions for sounds, content warning, difficulty | pictures 116 to 119; reviews; PCGamingWiki |"),
])

patch("01-gameplay.md", [
 ("| Pick up, carry, throw | balls, fruit, blocks, plates, bottles | only small things |", "| Pick up, carry, throw | balls, fruit, blocks, plates, bottles | only small things; on a keyboard throwing has no key until one is set (07) |"),
 ("| Lean | small peek round corners |", "| Lean (Q, E) | small peek round corners |"),
 ("Physics is real for loose things: balls roll, bottles tip over, drawers can jam. The developers name an endless drawer in the closet level as their worst physics bug (Bloody Disgusting, 2015-09-01).",
  "A held thing can also be turned: the controls screen lists \"Rotate Object\" on the key R (picture 118). Which puzzle needs it was not found.\n\nPhysics is real for loose things: balls roll, bottles tip over, drawers can jam. Among their technical troubles the developers name the endless drawer of the closet level, which was built with physics: \"it wouldn't come out or it came out and got blocked somewhere else\" (Bloody Disgusting, 2015-09-01)."),
 ("| Key by shape | triangle and square key in the forest, moon and star in the closets | 4 |",
  "| Key by shape | triangle and square key in the forest, moon and star in the closets | 4 |\n| Latch or bar | climb to a door, flip the small latch under its handle, then push (picture 018); take away the piece of wood that holds a tunnel door shut | night hallway, playground |"),
 ("| 15 | Hallway, stool, door handle, humming laundry room. Pull the plug, open the washing machine: Teddy is inside |",
  "| 15 | Hallway: push the stool to the door, climb, flip the latch under the handle, push. Humming laundry room: pull the plug, open the washing machine, Teddy is inside |"),
 ("""1. A slide drops the child into a new place. Teddy lies beside it.
2. The goal is shown early behind a block: the memory glows on the far side of a gap or behind roots (picture 051).
3. One main room with two or three arms. Each arm holds one part and ends near its start, so there is little walking back.
4. The wild-haired woman or the coat walks through one or two of the arms.
5. The last part opens the way; a white rippling veil marks the memory (picture 070). There it is always safe.
6. Touch the object, go down the next pipe, back to the playhouse.""",
  """The chapters do not share one plan (details in 02).

| Chapter | Shape | What holds it together | Danger |
|---|---|---|---|
| 1 Birthday | one room, everything reachable in any order | Teddy leads from station to station | none |
| 2 Night house | a ring through the known house, back past changed rooms | find Teddy, then look for mother; memory in the cellar | only noises and a shadow |
| 3 Playground | an open yard with four arms, parts collected in free order | six owl stones weigh down a seesaw, then tower and rope bridge | the woman, only seen from afar |
| 4 House in the forest | a hall with three pictures as doors, each a loop; by far the longest | three jigsaw pieces for the big painting, then the library | the woman hunts, above all on the ways back |
| 5 Closets | one long winding line with a view back to the start | two shaped keys, bottles as alarms | the coat in the corridors |
| 6 Torn | a grey plain, the playhouse, the house in the morning | follow the lamps; no puzzle | none |
| Prologue | a house in snow with ground floor, upper floor and basement | five frozen dolls to thaw | the woman, the furnace monster |

What the three dream places (3 to 5) share: the slide behind the playhouse's round door drops the child in, with Teddy beside it; a memory waits at the end; touch it, go down the next pipe, back to the playhouse. In the playground and the forest the goal is shown early behind a block: across a gap (picture 105) or behind roots (051). In the forest a white rippling veil marks the way to the memory (070); there it is safe."""),
 ("Combat, jumping, crafting, stamina bar, levels, difficulty choice,", "Combat, jumping, crafting, stamina bar, experience levels, difficulty choice,"),
])

patch("02-content.md", [
 ("Players' least loved level (\"scavenger hunt\", 2020).",
  "Players differ: one (2019) found the search a rather dull \"scavenger hunt\", a Chinese player (2021) calls it the worst level (slow walk, the whole yard to search), others praise the yard and the drop around it (2014, 2020). No count."),
 ("(a stool flies through the picture: the best known jump scare)", "(a stool flies through the picture: a jump scare that a walkthrough and one player name)"),
 ("it holds an object that is only useful in another run (two players, 2020; a third, in 2021, could not open it; which object: not found).",
  "it holds a present (two players, 2020; one of them says it is only of use in another run; a third player, in 2021, could not open the chest; which object: not found)."),
 ("Full completion takes 2 to 4 hours more than the story; one player did everything in 133 minutes, others needed 6 to 7 hours.",
  "Players needed between about 2 and 7 hours in all, story and finds together: one did everything in 133 minutes (2025), one 100 % in 3 to 3.5 hours with the Prologue (2019), one in almost 4 (2026), one in under 5 (2026), one needed 7 (2017)."),
 ("| Valve, crank | playhouse, well | turn to start |", "| Valve, crank | playhouse, well | turn to start |\n| Latch under a door handle; piece of wood on a tunnel door | night hallway; playground | simple locks: flip the latch, take the wood away |"),
])

patch("03-progression-and-economy.md", [
 ("22 negative reviews are about this", "19 negative reviews are about this"),
])

patch("05-story-and-characters.md", [
 ("- **Voice:** warm, dry, slightly hoarse; an elderly friend, \"like a little Grand Father\" (player, 2023).",
  "- **Voice:** \"comforting and unsettling at the same time\" (player, 2018); pleasant and calm (a Russian player, 2024); \"raspy\" in a preview of 2013 (Engadget, 2013-03-28); an elderly friend, \"like a little Grand Father\" (player, 2023)."),
 ("The studio learned the hard way: \"We expected people to understand and pick up on all of the small hints\", but outside testers understood nothing until late; so parts were cut and others said more clearly (Bloody Disgusting, 2015-09-01).",
  "The studio learned the hard way: \"We expected people to understand and pick up on all of the small hints\", but it \"didn't test this with external people until very late\", and only then saw that the story was too vague and too confusing for most. Through more testing it closed the gaps; late on it also cut a few major plot points as too messy (Bloody Disgusting, 2015-09-01). The lesson: test the story on strangers early."),
])

patch("06-sound-and-music.md", [
 ("About 108 of the 998 positive reviews name it (rough count by hand),", "About 180 of the 998 positive reviews praise it (218 hold a word for sound, music or voices; of 45 of these read by chance, 38 praise it),"),
 ("Three sliders: effects, ambient sound, music (PCGamingWiki);", "Four sliders: master, effects, ambient sound, music, and a 5.1 switch (PCGamingWiki; picture 119);"),
])

patch("08-what-players-liked.md", [
 ("(2014, 429 helpful, the best-rated review of all)", "(2014, 429 helpful: third among all reviews, second among the positive ones)"),
 ("- **How often:** about 108 of 998, and in many negative reviews as the one good thing.", "- **How often:** about 180 of 998 (218 hold a word for sound, music or voices; of 45 of these read by chance, 38 praise it), and many negative reviews name it as the one good thing."),
])
