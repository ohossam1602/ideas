# Applies exact replacements; each old text must occur exactly once, otherwise nothing is saved.
import io, os, sys
sys.stdout.reconfigure(encoding="utf-8")
ROOT = "D:/Omar Games/games/047-somerville/"
E = []
def e(f, old, new): E.append((f, old, new))

# ---------- 00
F = "00-overview.md"
e(F, "the press kit names 20 people | GamesRadar, press kit |", "the press kit names 20 people besides the two founders | GamesRadar, press kit |")
e(F, 'sound tool Wwise | Steam article on "sediment", PCGamingWiki |', 'sound tool Wwise | Steam article on "sediment"; PCGamingWiki, interview with the sound director (A Sound Effect, 2023) |')
e(F, 'The owner\'s list puts the game under "Atmospheric, Psychological & Stealth Horror". That fits only in part:', "The owner's list puts the game in the group Atmospheric, Psychological and Stealth Horror. That fits only in part:")
e(F, 'The same scene is "the most beautiful game', 'The same game is "the most beautiful game')
e(F, "| November 2024 | Thunderful closes Jumpship in a round of lay-offs; a planned follow-up is cancelled | GamesBeat, 12 February 2025 |\n| 12 February 2025 | Dino Patti buys Jumpship back | GamesBeat |",
     "| November 2024 | Thunderful lays off the team and closes Jumpship in the middle of its work on a sequel to Somerville | Yardbarker (Video Games on SI), 18 November 2024; GamesBeat |\n| 12 February 2025 | Dino Patti takes Jumpship back, without any staff, and announces a new direction | Game Developer, GamesBeat |")
e(F, 'One warning about the label "from the makers of Limbo and Inside": Playdead told', 'One warning about calling it a game by the makers of Limbo and Inside: Playdead told')
e(F, "Olsen himself said it is neither a platform game nor a follower of those two (GamesRadar, March 2022).", 'Olsen said it is neither a platform game nor a follower of those two, and spoke of "reductive comments" (GamesRadar and Edge, March 2022).')

# ---------- 01
F = "01-gameplay.md"
e(F, "A player who sent signals to every drone and compared drawings worked out this list; it was published in a long Steam review in January 2023 and fits with three independent guides.",
     "The list was worked out by a player who signalled to every drone and compared drawings. It stands in a long Steam review and in the Steam guide \"How to understand the alien language?\" (both January 2023, the guide last changed in October 2024) and fits with three independent guides.")
e(F, "Not sure: P then B B B B; R B B; B R R; R P R; B P B (heard from single drones).",
     'Not sure, each seen only once or twice: P, then B B B B (the meeting of six, between "who are you?" and "alien"); R B B and B R R (the drone in the car boot, before and after it is freed; perhaps misread R P P and P R R); R P R (cave drones, as an answer to "child"); B P B (two drones in the mine, as an answer to "alien").')
e(F, '**What the drones do with it.** Example of the first one at a fence: it flashes "help", you free it, it flashes "thank you", then meets others and flashes "hello". With blue alone the hero can only say B B B, "human". With red he has eight combinations, but only four get an answer (same review). Child drawings on walls show some of the same signals (`023-cave-with-fire-and-drawings.jpg`).',
     '**Three ways to learn it** (same guide): child drawings on walls (`023-cave-with-fire-and-drawings.jpg`), watching drones, and signalling to them yourself. The first drone, caught behind a fence, flashes "help"; you free it, it flashes "thank you", meets another one, and both flash "hello". With blue alone the hero can only say B B B, "human". With red he has eight combinations, but only four get an answer; the hidden drones in the caves of chapter 6 are the place to try them. Purple can be spoken only in the finale. One last hint: in the first alien eye of chapter 13 a girl signals with a torch in changing rows (Gamer Journalist).')
e(F, "**The last talk (14-1).** Hold the use button to take the hands of the people at both sides, then answer:",
     "**The last talk (14-1).** Hold the use button to take the hands of the people at both sides, keep holding it all the time (Gamer Journalist), and answer with the triggers:")
e(F, '| B B B, B P P | B B B, R P P ("humans help") or P P P, B P P ("aliens kill") | they answer P P P, R P P, R R R ("aliens help children") |\n| P P P, R P P, R R R | B B B, R P P, R R R or P P P, B P P, R R R | ending **Understanding** |',
     '| B B B, B P P | B B B, R P P ("humans help") or P P P, B P P ("aliens kill"), also with B B B behind it ("aliens kill humans") | they answer P P P, R P P, R R R ("aliens help children") |\n| P P P, R P P, R R R | B B B, R P P, R R R ("humans help children") or P P P, B P P ("aliens kill"), also with R R R behind it ("aliens kill children") | ending **Understanding** |')
e(F, "| **Walker** (four legs, folded plates, red lamp as face) |", '| **Walker**, called "stalker" by the makers (four legs, folded plates, red lamp as face) |')
e(F, "The picture fades, you get an achievement, and you go back to the flare box.",
     "The picture fades, you get an achievement, and you go back to the flare box. A second sofa at the start of 13-4, after the son drops the lamp, plays the same scene (Gamer Journalist; Gameranx could not confirm that it gives the achievement).")
e(F, "| Test arena in 12 | 1 light, then 5, then 1 behind a wall, then 1 inside a pillar that must be melted to about 95 % and then hardened |",
     "| Test arena in 12 | 1 light, then 5, then 1 in the middle, then 1 behind a wall, then 1 inside a pillar that must be melted to about 95 % and then hardened |")
e(F, "11. **Morning.** Press the blue trigger three times to get up.", "11. **Morning.** Hold the blue trigger three times to get up.")
e(F, "- **Animals and people as signs:** the dog hides first; the wife looks at the way out.",
     "- **Animals and people as signs:** the dog hides first; the wife looks at the way out.\n- **Things call you by sound:** a lamp you can use sounds and flickers more, the nearer you come, and more again at your touch. Trees, tents and shutters shake louder as a beam comes closer (sound director, A Sound Effect, 2023).")

# ---------- 02
F = "02-content.md"
e(F, "| 5 | Yard with parasols | Stand where their shadow falls; close shutters with a generator |",
     "| 5 | Yard with parasols | They are closed at first; the sweeping beam itself pulls them open, and then you wait in their shade (sound director, 2023). Close shutters with a generator |")
e(F, "| 9 | Blocked exit | Child's lamp and wife's hand |",
     "| 9 | Blocked exit | The child picks up a toy with a light in it. Go to the wife, she takes your hand by herself; melt a way to the front door |")
e(F, "| Walkers | 5 (light), 5-6 (whole) | Four-legged machines of folded plates with a red lamp; players call them lions, wolves, dogs |",
     '| Walkers | 5 (light), 5-6 (whole) | Four-legged machines of folded plates with a red lamp. "Stalkers" for the makers; players call them lions, wolves, dogs |')
e(F, "**Child drawings.** Five wall drawings show signals: three blue circles with a person (cave in 4), three purple triangles, three red circles, and two mixed rows; one single purple triangle too (player's list, January 2023). Exact places of the others: not found.",
     "**Child drawings.** Five drawings in the background show signals: three blue circles with a person behind them (cave in 4), later three purple triangles, three red circles, B P P and B R P. A single purple triangle exists too (Steam guide on the language, 2023). Exact places of the others: not found.")
e(F, "## 8. Achievements\n\n| Name | How | Players who have it (Steam, 2026-12-25) |\n|---|---|---|\n",
     "## 8. Achievements\n\nThe second column holds the only sentences with which the game itself comments on what you do (Steam page; the hidden ones from the Steam achievement guide).\n\n| Name | The game's own line | How | Players who have it (Steam, 2026-12-25) |\n|---|---|---|---|\n")
e(F, "| World's best dad | 2-1:", "| World's best dad | Clean up after your kid. | 2-1:")
e(F, "| Stuck on the john | 5: stay", "| Stuck on the john | Found somewhere quiet to hide. | 5-3: stay")
e(F, "| Weary traveler | 4-6:", "| Weary traveler | Take a short rest. | 4-6:")
e(F, "| Kind of Blue | 5-5:", "| Kind of Blue | Jazz up the stage lighting. | 5-5:")
e(F, "| First contact | All ten drones |", "| First contact | Make some new friends. | All ten drones |")
e(F, '| "Here, boy..." | 5-1:', '| "Here, boy..." | He\'s taking the long way round. | 5-1:')
e(F, "| Resignation | 13-3: sit down beside the stone family |", "| Resignation | Accepted fate on the first offer. | 13-3: sit down beside the stone family |")
e(F, "| Resignation Reprise | 14: enter", "| Resignation Reprise | Accepted fate on the second offer. | 14: enter")
e(F, "| War of the worlds | 14: hold purple |", "| War of the worlds | Chose the path of violence. | 14: hold purple |")
e(F, '| Family First | 14: answer "human"', '| Family First | Chose family above all else. | 14: answer "human"')
e(F, "| Understanding | 14: hold the whole talk |", "| Understanding | Chose diplomacy. | 14: hold the whole talk |")
e(F, "| The guides name no extra scene, only the title screen |",
     "| Gamer Journalist saw only the title screen. The Steam guide on the language tells of a scene: the family comes home with the dog, the house is run down, the aliens still rule |")
e(F, "| PlayStation 4, 2023 | Same content; no separate review found |",
     "| PlayStation 4, 2023 | Same content; 15 screen languages against 9 on PlayStation 5 (PlayStation shop); no separate review found |")
e(F, "A planned follow-up was cancelled in November 2024 (GamesBeat, 2025).",
     "A sequel was in the making when Thunderful cut the team in November 2024 (Yardbarker, 18 November 2024); no picture of it was found.")

# ---------- 04
F = "04-art-and-look.md"
e(F, "**How it is made** (Unity 2020.3): artists set rough boxes, cut them with ball shapes, then a tool breaks them into many tilted blocks (`099-sediment-slab-in-three-steps.jpg`). A grid keeps how full each cell is. From it the graphics card gets a smooth distance field; ready-broken pieces near the border are pushed in, turned or hidden by their distance to it. Slanted edges catch light even in the dark. A lump may have up to 1,024 boxes for collisions.",
"""**How it is made** (Unity 2020.3; makers' articles of 30 June and 9 July 2023)

1. Artists set rough boxes and carve them with ball and box shapes; a tool breaks the lump into many tilted blocks (`099-sediment-slab-in-three-steps.jpg`). The editor shows it just as the game will.
2. A grid keeps how full each cell is. When a lamp shines, every cell sends a ray to it; if nothing is in between, the cell loses a little. This grid is kept apart from the picture, so play and look could be changed without breaking each other.
3. From the cells the graphics card makes a smooth distance field. The border answers at once, parts farther away a few frames later.
4. Ready-broken pieces stand only near the border. Their distance to it shrinks, twists or hides them. Slanted edges catch light even in the dark, and the cracks glow by themselves.
5. Solid parts get boxes for collisions, at most 1,024; the designers choose how fine each lump is.
6. Lumps nobody touches are swapped for still copies. Reshaping whole pieces instead of single corners made that step 48 times lighter.
7. The melting scenery of the last chapters came late: the same field blends a normal wall with a lump carved to the same form.""")
e(F, "- **Fixed and staged.** It slides along, turns a little, then cuts. The player never turns it.",
     "- **Staged by the director.** Three kinds of camera: on a tripod (it only turns towards the hero), on a rail (it slides along a planned line) or loose (it follows). Each area sets position, distance and lens, and one setting glides into the next (sound director, A Sound Effect, 2023); now and then it cuts. The player never turns it.")
e(F, "- Alien things move by unfolding plates; drones roll and wobble.",
     "- Alien things move by unfolding plates; drones roll and wobble. The walkers have no ready-made animations: code turns orders such as go, wait, look and attack into movement (sound director, 2023).")
e(F, 'The makers set the main day at "roughly 4am in the morning" in winter, with fog, burning jet fuel and a storm coming, because winter gives "simplicity of colour" and discomfort. Evergreen grass stays, trees are bare. Order of skies:',
     'The makers chose winter for its "simplicity of colour" and its discomfort: some grass and trees stay green, the others are bare. The forest chapter plays at "roughly 4am in the morning", with fog, burning jet fuel and a storm coming (Steam news, 24 February 2023). Order of skies:')

# ---------- 05
F = "05-story-and-characters.md"
e(F, "- **Time:** today, one winter. The main walk starts at about four in the morning (makers). How long the father lay unconscious is open.",
     "- **Time:** today, one winter. The forest chapter plays at about four in the morning (makers). How long the father lay unconscious is open: a few days (player's guide), about a week (guess of Gamer Journalist).")
e(F, "They are made of a matter that can be soft or hard. Smaller parts of it act as ships, as four-legged walkers and as shy ball drones.",
     "The director described the beings themselves as made of light, like a core that burns for ever; the dark matter, soft or hard, is their shell and their way to act in our world (sound director, A Sound Effect, 2023). Smaller parts act as ships, as four-legged walkers and as shy ball drones.\n- **What the visitors want** can be guessed in one place only. In the ship the taken children sit in false homes. According to the sound director, Olsen wanted this place to feel \"very sacred since those kids are actually being kept safe and protected\" (same interview). So the aliens mean to rescue while they frighten (conclusion); the last talk says the same: \"aliens help children\".")
e(F, "- **The other side:** a secret human force with a base under the sea. It has learned to put alien power into people.",
     "- **The other side:** a secret human force with a base under the sea, the \"resistance\" for the sound director. It has learned to put alien power into people and builds weapons and machines from the alien matter.")
e(F, "| 4 | A ship hunts him through the wood.", "| 4 | Father and dog go through the wood towards the town, hoping to find the trail of the others (makers, 24 February 2023; the game doesn't say it). Ships comb the wood for matter of their fallen allies, and one hunts him.")
e(F, "She looks for painkillers for him and finds none; they leave together.", "She looks for painkillers for him and finds none (a player's guide says she does treat him); they leave together.")
e(F, "**The endings** (how to get them: 01, section 3)\n\n| Ending | What it says |\n|---|---|\n",
     "**The endings** (how to get them: 01, section 3; the game's own lines are its achievement texts)\n\n| Ending | The game's own line | What it says |\n|---|---|---|\n")
e(F, "| Resignation | He gives up", "| Resignation | Accepted fate on the first offer. | He gives up")
e(F, "| Resignation Reprise | He walks", "| Resignation Reprise | Accepted fate on the second offer. | He walks")
e(F, "| War of the Worlds | He destroys the giants, himself and all people in the row. The dog waits at the empty house. |",
     "| War of the Worlds | Chose the path of violence. | He destroys the giants, himself and all people in the row; the alien ships fall. The dog waits at the empty house. |")
e(F, "| Family First | He gives", "| Family First | Chose family above all else. | He gives")
e(F, "| Understanding | He proves", "| Understanding | Chose diplomacy. | He proves")
e(F, "You must prove that you can speak.", "You must prove that you can speak. The sound director's words about the children (section 1) fit this well.")
e(F, "5. Why he walks this way and not another is never shown.",
     "5. Why he walks this way and not another stays unclear. The makers had a reason (the family's trail leads to the town), but it stands only in an article. One player found faint hints: the soldier's stone shaped like the church, purple diamond marks, a vision.")

# ---------- 07
F = "07-controls-and-interface.md"
e(F, "| Use, grab, climb, hold hands | A, held down for most things (Prima Games). Gamer Journalist also names Y for doors and switches | Triangle for doors and switches (Gamer Journalist); others not found | Space bar (players) |",
     "| Use, grab, climb, hold hands | A, held down for most things (Prima Games, Press Start, five players). Only Gamer Journalist names B, and Y for doors and switches | Gamer Journalist: Circle, and Triangle for doors and switches; no second source found | Space bar (players) |")
e(F, 'The PlayStation shop lists "basic subtitles", which must mean the menus or titles (guess), as nobody speaks |',
     'The PlayStation shop lists "Subtitles (Basic)" for "the main story and main characters only", though nobody speaks; PCGamingWiki: "Not required as no dialogue" |')
e(F, '5. Give a "hold or press once" option for every long hold.', "5. Give every long hold a switch: hold, or press once.")

# ---------- 09
F = "09-what-players-disliked.md"
e(F, '- **What exactly:** "melt the wall with the next lamp" comes again and again;', "- **What exactly:** melting a wall with the next lamp comes again and again;")
e(F, '"it needs to have jogging"', '"needs to have jogging"')
e(F, "- **The reason:** the price of the big neighbours without their polish. Later lowered to 19.99, and often sold at 80 to 90 % off (player, 2026).",
     "- **The reason:** the price of the big neighbours without their polish (conclusion from the reviews). Players of 2022 and 2023 name 25 dollars; today Steam asks 19.99, and sales of 80 to 90 % off are common (player, March 2026).")

# ---------- 10
F = "10-similar-games.md"
e(F, '- **Worth learning:** the rule "colour only for the hero and the useful", kept from the first to the last minute.',
     "- **Worth learning:** one rule, strong colour only for the hero and for useful things, kept from the first to the last minute.")

# ---------- 11
F = "11-how-ours-could-be-better.md"
e(F, 'The pause menu has "Put this room back".', "One line in the pause menu puts the whole room back in order.")

files = {}
bad = 0
for f, old, new in E:
    if f not in files:
        files[f] = io.open(ROOT + f, encoding="utf-8", newline="").read()
    t = files[f]
    crlf = "\r\n" in t
    o = old.replace("\n", "\r\n") if crlf else old
    n = new.replace("\n", "\r\n") if crlf else new
    c = t.count(o)
    if c != 1:
        bad += 1
        print("NOT ONCE (%d): %s | %s" % (c, f, old[:110].replace("\n", " / ")))
    else:
        files[f] = t.replace(o, n)
if bad:
    print("nothing saved,", bad, "of", len(E), "do not fit")
else:
    for f, t in files.items():
        io.open(ROOT + f, "w", encoding="utf-8", newline="").write(t)
    print("saved", len(E), "changes in", len(files), "files")
