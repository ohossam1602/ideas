import os, sys
sys.stdout.reconfigure(encoding="utf-8")
D = "/home/user/gmwork/games/046-bramble-the-mountain-king/"
E = []
def e(f, old, new): E.append((f, old, new))

# ---------- 00
e("00-overview.md", "First patch: lost saves; the film", "First patch: saves that fell back to chapter 2 (crashes that wipe the only save are reported until December 2025, see 09); the film")

# ---------- 01
e("01-gameplay.md", "| Mud at the Näcken, low water with traps in the troll forest, the pit of remains,", "| Mud at the Näcken, the pond with the crying gnome on his head, the butcher's lake of offal, low water with traps in the troll forest, the pit of remains,")
e("01-gameplay.md", "you only steer left and right round the rocks (walkthrough) |", "you only steer left and right round the rocks (walkthrough); a crash into one means trying again, for one player 20 times (N290) |")
e("01-gameplay.md", "In round 3 there are no trees left and two attacks can come together.", "In round 3 there are no trees left and two attacks can come together. One player took an attack over the whole field in this round for a fault, because no tree is left to hide behind (P1039, translated, Chinese): probably the red wave, which one can jump over (guess). The game does not seem to teach that jump clearly (my reading).")

# ---------- 02
e("02-content.md", "So the shadow children of the swamp are probably the mylings, and Olle's burial of the baby follows that belief (my reading).", "Another player says it outright: the black shadows of the swamp are mylings (P559, translated, Russian). Olle's burial of the baby follows the old belief (my reading).")

# ---------- 03
e("03-progression-and-economy.md", "There is only one automatic save.\n", "There is only one automatic save, and a crash can wipe it (see \"What players find unfair\").\n")
e("03-progression-and-economy.md", "(N219, N386, N420; see 09, Bugs named).", "(N219, N386, N420; see 09, Bugs named). Crashes and broken scripts that wipe or ruin the only save are reported from December 2024 to December 2025 and were never repaired.")
e("03-progression-and-economy.md", "(own observation; nobody complains about paid extras).", "(own observation; nobody complains about paid extras). Steam adds five trading cards with badges, emoticons and profile backgrounds (Steam news, 4 May 2023).")
e("03-progression-and-economy.md", "(P55; the most helpful review of all, 140 votes).", "(P55, 5 May 2023; the most helpful review of all, 140 votes), another got a new save file at once (P70, 18 May 2023, translated, German).")
e("03-progression-and-economy.md", "| about 34 of 425 name bugs | N10: back to chapter 2 |", "| about 34 of 425 name bugs | First weeks: back to chapter 2 (N10, 3 May 2023) or save gone (P55, 5 May 2023; P70, 18 May 2023); the fall-back was repaired on 10 May 2023. Later, never repaired: a crash or a broken script wipes or ruins the only save (N230, 27 December 2024; P460, 5 January 2025; N247, 23 January 2025; N328, 14 December 2025): \"it crashed almost two hours in and deleted all my save data\" (N328). Chapter menu: N142, N210 |")
e("03-progression-and-economy.md", "6. Never let a menu wipe progress.", "6. Never let a menu or a crash wipe progress.")

# ---------- 04
e("04-art-and-look.md", "On very wide screens black bars stay left and right (037-ultrawide-screen-with-black-bars.jpg).", "On very wide screens black bars stay left and right (037-ultrawide-screen-with-black-bars.jpg). The makers' reason, as one player passes it on: one could see past the edge of the sets (P350, who says that this does not happen). PC players take the bars away with outside tools (07); N206 finds that it looks odd. A set built for one camera ends where the picture ends; whoever wants to fill wide screens must build further to both sides from the first day (my reading).")
e("04-art-and-look.md", "| Strong blur in front and behind | Everywhere; cannot be switched off in the menu |", "| Strong blur in front and behind, and motion blur (P60, P233, P635) | Everywhere; no switch in the menu, on PC only by hand in a settings file (07) |")
e("04-art-and-look.md", "- PC: runs on a middle card from 2017", "- PC: Steam asks for Windows 10, a Core i5-2300 or FX-4350, 4 GB of memory and a GTX 570 or Radeon HD 7850 as the least, and advises a Core i5-4590, 8 GB and a GTX 1660; 8 GB on the disk (Steam, 2026-12-25). It runs on a middle card from 2017")
e("04-art-and-look.md", "\"abuse\" of effects (P1066, translated).", "\"abuse\" of effects (P1066); P60 names depth blur, motion blur and grain together. Some love it: P635 finds the motion and depth blur better than in any other game that the player remembers.")
e("04-art-and-look.md", "a new game should keep it.\n2. Build for one camera: put the work where the lens looks.", "a new game should keep it.\n2. Build for one camera: put the work where the lens looks, with a margin at both sides for very wide screens.")
e("04-art-and-look.md", "6. Give blur, grain and brightness their own switches.", "6. Give depth blur, motion blur, grain and brightness their own switches.")

# ---------- 05
e("05-story-and-characters.md", "He falls through a hole and finds a glowing stone.", "He falls through a hole and finds a glowing stone (from a statue of the goddess Tuva, writes P312, translated, Portuguese; no other source says so).")
e("05-story-and-characters.md", "water lilies are his flowers | A mocked musician;", "water lilies are his flowers, he hides under their leaves and seizes people (P559, translated, Russian) | A mocked musician;")
e("05-story-and-characters.md", "That they are meant as mylings is my reading |", "P559 calls the black shadows of the swamp mylings outright (translated, Russian) |")
e("05-story-and-characters.md", "the name is Norwegian for \"plague\" (P756, translated) | She watches with her rake,", "the name is Norwegian for \"plague\" (P756, translated). If she enters a town with a rake, she thins it out; with a broom, she sweeps it empty (P559, translated, Russian) | She carries the rake of the tale: she watches with it,")
e("05-story-and-characters.md", "Some miss more of him: he comes once and is dropped (N27, N54, translated) |", "One finds that he is only touched in passing (N54, translated, Chinese); another misses the whole idea of being tiny, frog king included, which is dropped later (N27) |")
e("05-story-and-characters.md", "| Desperate, led by voices |", "| Desperate; wants to give her child to a dark power in a satanic ritual (Wikipedia) |")
e("05-story-and-characters.md", "32 of 425 negative reviews (8%) call it too cruel or cheap.", "32 of 425 negative reviews (8%) call it too cruel or cheap, and six of these name the satanic or occult side (09-15).")
e("05-story-and-characters.md", "| Occult rite, child killing, suicide |", "| Occult rite, child killing, suicide; some players turn away from it, too (09-15) |")
e("05-story-and-characters.md", "| Mixing by signs on a burning door | Witchcraft |", "| Mixing by signs on a burning door | Witchcraft (N250 is repelled by \"a rite of witchcraft\", probably this scene, guess) |")

# ---------- 06
e("06-sound-and-music.md", "One clear female voice over long string notes (PC Gamer: \"almost angelic vocals\")", "One clear female voice over long string notes (PC Gamer: \"almost angelic vocals\"); one player recognises kulning and praises its use (P342; kulning is an old Nordic herding call, general knowledge, not from the review)")
e("06-sound-and-music.md", "It is sung while Olle rides the hedgehog over the pond (M3).", "It is sung while Olle rides the hedgehog over the pond (M3); P559 hears it in a short rest on a meadow full of flowers, in the sun beside sparkling water (translated, Russian), probably the same part of chapter 6 (guess).")
e("06-sound-and-music.md", "| 5 | The Loneliest Child in the World | 1:50 |", "| 5 | The Loneliest Child in the World (sung by BJOERN, a bonus track: The Ongaku) | 1:50 |")
e("06-sound-and-music.md", "P859 the tension and waiting that it creates (both translated).", "P859 the discreet music that creates tension, silence and waiting (both translated).")

# ---------- 07
e("07-controls-and-interface.md", "the direction cross works, too (P1067) |", "the direction cross works, too, and one player finds that the boy walks faster with it than with the stick (P1067, translated, Russian) |")
e("07-controls-and-interface.md", "| Switch off blur, grain | No (N38, P1066) |", "| Switch off depth blur, motion blur, grain | Not in the menu (N38, P60, P1066). On PC by hand: P60 passes on lines for the file Engine.ini (under AppData/Local/Bramble_TMK/Saved/Config/WindowsNoEditor) that take away all three, and wishes them as options in the game; N38 says that most of the depth blur can be taken off there |")
e("07-controls-and-interface.md", "| Very wide screen | No, black bars (037-ultrawide-screen-with-black-bars.jpg) |", "| Very wide screen | Not in the menu: black bars (037-ultrawide-screen-with-black-bars.jpg). On PC with outside help: PCGamingWiki names the Universal Unreal Unlocker against the bars, a line for Engine.ini that changes the angle of view, and \"Lyall's fix\"; N206 finds that the fix looks odd. The makers' reason, as P350 passes it on: one could see past the edge of the sets; P350 says that this does not happen |")
e("07-controls-and-interface.md", "special triggers and pad speaker, on PC only by cable |", "special triggers and pad speaker, on PC only by cable; there triggers and vibration may fail until Steam's own pad settings are switched off (P543, translated, Ukrainian) |")
e("07-controls-and-interface.md", "- At release some saves fell back to chapter 2; repaired on 10 May 2023. Single later reports remain (N10, P460).", "- **Lost saves, old fault:** in the first weeks the save fell back to chapter 2, Nearby Forest (N10, 3 May 2023), or was gone at the next start (P55, 5 May 2023; P70, 18 May 2023). The patch of 10 May 2023 repaired the fall-back.\n- **Lost saves, never repaired:** a crash or a broken script wipes or ruins the only save (N230, 27 December 2024; P460, 5 January 2025; N247, 23 January 2025; N328, 14 December 2025). Steam shows no patch after 21 June 2023. Details in 09, Bugs named.")
e("07-controls-and-interface.md", "(GE-Proton helped P861, several other versions did not help N386)", "(GE-Proton helped P861, and P936 finished the game on Linux with it and says that it runs smoothly, June 2026, translated, Portuguese; several other versions did not help N386)")
e("07-controls-and-interface.md", "8. Blur, grain and darkness that cannot be switched off.", "8. Depth blur, motion blur and grain without a switch in the menu, and scenes that stay too dark.")
e("07-controls-and-interface.md", "6. Three save places, and the chapter choice always opens a copy.", "6. Three save places, and the chapter choice always opens a copy. The last good save stays until the new one is complete, so a crash costs minutes, not the whole game.")

# ---------- 08
e("08-what-players-liked.md", "and repaired a lost save by hand. People also like", "and repaired a lost save by hand. A second player whose save was gone after a restart got a new one at once and could go on (P70, 18 May 2023, translated, German). People also like")

# ---------- 09
e("09-what-players-disliked.md", "| 15 | Gore and harm to children | 32 (8%) |", "| 15 | Gore, harm to children, satanic scenes | 32 (8%) |")
e("09-what-players-disliked.md", "| 21 | Dark, blur, no wide screen | 13 (3%) |", "| 21 | Dark, blur, no wide screen | 14 (3%) |")
e("09-what-players-disliked.md", "- **Why it matters:** there is one automatic save. A fault or a wrong menu click costs hours.", "- **Why it matters:** there is one automatic save. A crash or a broken script can wipe or ruin it (N230, 27 December 2024; P460, 5 January 2025; N247, 23 January 2025; N328, 14 December 2025), and a wrong menu click throws away the running place (N142, N210).")
e("09-what-players-disliked.md", "\"Bug still not fixed in 2026\" (N386, on the black screen)\n", "\"Bug still not fixed in 2026\" (N386, on the black screen). \"it crashed almost two hours in and deleted all my save data\" (N328)\n")
e("09-what-players-disliked.md", "- **For a new game:** several save slots, a chapter select that never erases,", "- **For a new game:** several save slots, a spare copy that a crash cannot touch, a chapter select that never erases,")
e("09-what-players-disliked.md", "### 15. Too cruel, above all to children", "### 15. Too cruel, above all to children, and for some too satanic")
e("09-what-players-disliked.md", "that the boy must pick up and bury, hard death scenes of the boy.\n- **How often:** 32 (8%).\n", "that the boy must pick up and bury, hard death scenes of the boy. Beside the blood stands the occult: a mother gives her baby to a dark power in a satanic ritual, and the boy mixes a potion by signs (05, Not for ours).\n- **How often:** 32 (8%). Six of these 32 name the satanic or occult side: N169, N204, N250, N300 (translated, Polish, only as a warning to buyers), N394, N425 (translated, Lithuanian), about 1% of the negative reviews. One happy player lists it, too, as a part of the dark tale (P235, translated, Russian).\n")
e("09-what-players-disliked.md", "- **Why it happens:** the game looks like a children's book at the start and is rated for adults.\n", "- **Why it happens:** the game looks like a children's book at the start and is rated for adults. N394 had a good time as long as it was \"really fun and fantasy\"; N204 finds such pictures overdone in horror and says that they break the mood.\n")
e("09-what-players-disliked.md", "WADING IN GORE and BABY SACRIFICES TO SATAN.\" (N169).", "WADING IN GORE and BABY SACRIFICES TO SATAN.\" (N169). \"it just got way too satanic\" (N394). \"Honestly we all have our limits and drowned babies is as far as I'll go.\" (N250).")
e("09-what-players-disliked.md", "Say clearly on the shop page what is inside, and offer a mild picture setting.", "Say clearly on the shop page what is inside, and offer a mild picture setting. Rites and spells are not for ours anyway; the clean replacements stand in 11 under \"Drop\".")
e("09-what-players-disliked.md", "depth blur and grain cannot be switched off; 21:9 screens get black bars.\n- **How often:** 7 too dark or bright, 6 blur (3% together).\n", "depth blur, motion blur and grain have no switch in the menu; 21:9 screens get black bars. On PC the blurs and the grain can be taken out by hand in the file Engine.ini (N38, P60), the bars with outside tools (PCGamingWiki; N206 finds that it looks odd); see 07.\n- **How often:** 7 too dark or bright, 6 blur, 1 wide screen (N206): 3% together. Four positive ones also miss wide screens (P314, P350, P384, P500).\n")
e("09-what-players-disliked.md", "and blur and grain belong to the look, with no switch.", "and blur and grain belong to the look, with no switch in the menu. Against wide screens the makers said, as P350 passes it on, that one could see past the edge of the sets; P350 says that this does not happen.")
e("09-what-players-disliked.md", "- **For a new game:** brightness, blur and grain can be changed at any moment.", "- **For a new game:** brightness, depth blur, motion blur and grain can be changed at any moment in the menu; sets are built wide enough for 21:9.")
# bugs
e("09-what-players-disliked.md", "Ways out: GE-Proton (P861; but several Proton versions did not help N386)", "Ways out: GE-Proton (P861; P936 finished the game on Linux with it, June 2026; but several Proton versions did not help N386)")
e("09-what-players-disliked.md", "| Progress jumps back to Nearby Forest | save system | N10 | patch of 10 May 2023 |\n", "| Progress falls back to Nearby Forest (chapter 2), or the save is gone at the next start | save system | N10 (3 May 2023), P55 (5 May 2023), P70 (18 May 2023), all translated | the fall-back: patch of 10 May 2023; P55 and P70 got their saves back from the makers |\n| **A crash or a broken script wipes or ruins the only save** | anywhere | N230 (27 December 2024: names crashes and ruined saves together); P460 (5 January 2025, translated, Russian: broken scripts ruined the save file, and only odd tricks got round it); N247 (23 January 2025, translated, Spanish: the PC crashed and the whole game was erased); N328 (14 December 2025: crash after almost two hours, everything deleted) | **not repaired**; no patch after 21 June 2023 |\n| **Something that should happen does not, until the checkpoint is loaded again** | many places; once a log, in which the boy is stuck (P823: 20 minutes; P125 names \"the log by the troll\") | N1 (April 2023), N35 (May 2023, translated, Chinese: a ledge could be climbed only after loading), P125 (November 2023, translated, Russian), N216 (December 2024: twice in four hours, translated, Korean), P555 (April 2025, translated, Portuguese), N305 (September 2025: \"more softlocks\" than hard parts), P823 (December 2025), N423 (December 2026) | not repaired |\n| The boy dies although nothing touches him, and jerks back and forth; no way on | Troll Forest, the water with the bear traps | N310 (October 2025; the refund was refused) | not known |\n| Climbing the vines at a huge gate leads to a checkpoint with no way back | Troll Forest, after the troll's light in the reeds | N413 (October 2026), one player. The walkthrough, too, goes on by vines after the second hiding place; whether it is the same spot is not clear | not known |\n| Action signs vanish, only a restart helps; the stick fails | signs: place not said; stick: while he hangs on cages | N23 (11 May 2023) | not known; N23 hopes that the patch of the day before cured the signs |\n| The boy is stuck in small corners and cannot move | anywhere | N65 (August 2023), P157 (December 2023), N282 (June 2025), P845 (January 2026, translated, Chinese: only loading the checkpoint helps) | not known |\n| A close view cannot be left; the game must be closed | while looking for things | P949 (July 2026, translated, Spanish) | not known |\n")
e("09-what-players-disliked.md", "| Scripts break and can spoil the save | not said | P460 (translated, Russian, January 2025) | not known |\n| Boy stuck in a log until reload | a scripted event | P823 | not known |\n", "")
e("09-what-players-disliked.md", "| \"Book worm\" not awarded | achievement | P689 | open in July 2025 |\n", "| \"Book worm\" not awarded | achievement | P689 | open in July 2025 |\n| An attack over the whole field comes in round 3, where no tree is left | Skogsrå | P1039 (October 2026, translated, Chinese) | perhaps no fault: the red wave can be jumped over (01; guess) |\n")
e("09-what-players-disliked.md", "| Blur and camera effects off | P1066 |", "| Depth blur, motion blur and grain off | N38, P60, P84, P1066 |")
e("09-what-players-disliked.md", "| Wide screen 21:9 | P314, P350, P384, P500 |", "| Wide screen 21:9 or wider | N206, P314, P350, P384, P500 |")
e("09-what-players-disliked.md", "twenty minutes of searching for one gnome (N293, translated, Portuguese).\n", "twenty minutes of searching for one gnome (N293, translated, Portuguese).\n- **Satanic scenes:** N204 stopped in the \"4th chapter\" (own count) because of them, N250 goes no further than the drowned baby; for N394 they ruined \"a perfectly good game\".\n- **A lost save:** N10 and N328 had no wish to play it all again.\n- **No way on:** the black film (above), the bear traps (N310), the gate (N413).\n")

# ---------- 11
e("11-how-ours-could-be-better.md", "| Mixing by signs on a burning door (01, 05) | Witchcraft |", "| Mixing by signs on a burning door (01, 05) | Witchcraft (09-15) |")
e("11-how-ours-could-be-better.md", "| Occult rite, child killing | A mother hides", "| Occult rite, child killing (09-15) | A mother hides")
e("11-how-ours-could-be-better.md", "\n\n**Dropped for quality and taste:**", "\n\nPlayers of Bramble point the same way: six negative reviews name the satanic and occult scenes (N169, N204, N250, N300, N394, N425; 09-15), N300 only as a warning, and N204 stopped playing because of them. So the replacements for the mixing and for the mother take away a reason to turn away (my judgement).\n\n**Dropped for quality and taste:**")
e("11-how-ours-could-be-better.md", "a chapter menu that wipes progress (09-11),", "a chapter menu that wipes progress and a single save that a crash can destroy (09-11),")
e("11-how-ours-could-be-better.md", "blur that cannot be switched off (09-21)", "blur without a switch in the menu (09-21)")
e("11-how-ours-could-be-better.md", "Brightness, depth blur, grain and shake can be changed", "Brightness, depth blur, motion blur, grain and shake can be changed")
e("11-how-ours-could-be-better.md", "wide screens are filled.\n", "wide screens are filled, because every set is built further than the edge of the normal picture.\n")
e("11-how-ours-could-be-better.md", "chapter choice that always opens a copy, a \"last five checkpoints\" list.", "chapter choice that always opens a copy, a \"last five checkpoints\" list. The old save is kept until the new one is complete and tested, so a crash can cost one scene at most. If an event does not start, \"load the last checkpoint\" is offered by the game itself.")
e("11-how-ours-could-be-better.md", "Loss, shadows and blood traces stay; no child dies on screen.", "Loss, shadows and blood traces stay; no child dies on screen, and no rite is shown.")

# ---------- 12
e("12-sources.md", "| Engine version, picture and sound options, controls, languages, Metacritic 77 |", "| Engine version, picture and sound options, controls, languages, Metacritic 77, place of the settings file, ways to fill wide screens |")
e("12-sources.md", "demo figures, prizes, Game Pass date, boxed version |", "demo figures, prizes, Game Pass date, boxed version, trading cards (4 May 2023) |")
e("12-sources.md", "Two web searches (soundtrack page, second singing of the hymn) gave titles and addresses only.\n", "Two web searches (soundtrack page, second singing of the hymn) gave titles and addresses only.\n\n**Second repair, 2 January 2027.** No page opened and no search made; lost saves, faults, blur, wide screens and the satanic scenes were looked up again in all saved reviews, PCGamingWiki and the Steam news.\n")

# ---------- images
e("images/index.md", "sparks fly; white flowers grow from his shoulders.", "sparks fly; pale violet flowers grow from his shoulders.")
e("_work/keep.txt", "sparks fly; white flowers grow from his shoulders.", "sparks fly; pale violet flowers grow from his shoulders.")

dry = len(sys.argv) < 2
T = {}; bad = 0
for f, o, n in E:
    s = T.get(f) or open(D + f, encoding="utf-8", newline="").read()
    c = s.count(o)
    if c != 1:
        bad += 1; print("NOT ONCE", c, f, "|", o[:110])
    else:
        s = s.replace(o, n)
    T[f] = s
print(len(E), "edits,", bad, "bad")
if not dry and not bad:
    for f, s in T.items():
        open(D + f + ".new", "w", encoding="utf-8", newline="").write(s); os.replace(D + f + ".new", D + f)
    print("written", sorted(T))
