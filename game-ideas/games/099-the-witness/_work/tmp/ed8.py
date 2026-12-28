import re
B='/home/claude/gmwork/games/099-the-witness/'
import glob
def ed(f,pairs):
    p=glob.glob(B+f+'*.md')[0]; t=open(p).read()
    for a,b in pairs:
        n=t.count(a)
        if n!=1: print('!!',f,n,a[:70]); continue
        t=t.replace(a,b)
    open(p,'w').write(t)
ed('00',[
("Alone, without clock, enemy or goods. Details in 01.","Alone, without enemy or goods; a clock runs only at two places, late in the mountain and in the cave. Details in 01."),
("| Calm (08-9) | Slow machines, waits, a race at the end (09-6, 09-14, 09-17) |","| Calm (08-9) | Slow machines, waits, two races against the clock at the end (09-6, 09-14, 09-17) |"),
("Of the reviews 1,069 were read to the last word, 931 long ones only in their first part (12, part 2).","All reviews have been read to their last word, the long ones in two halves (12, part 2)."),
])
ed('01',[
("- **The one real loss** is the timed challenge in the cave, see part 8.","- **A clock runs at two places only** (P235): at two doors near the end of the mountain, which everybody has to pass, and in the timed challenge in the cave. Both are in part 8."),
("| Walked maze | Walk the hedge maze without a mistake, then draw the way you went |","| Walked maze | Walk the hedge maze without a mistake, then draw the way you went; the last panel shows all four mazes, to be crossed with one line, so N281 had to walk them again to note the ways |"),
("| Orchard, temple | The hint is missing |","| Orchard, a tree without an apple | No fruit shows the way | Compare panel and tree, broken branches included: the one branch too many is the answer; the apple lies cut on a tray behind the door that this panel opens. Another tree must be looked at from quite another side | Fair: all can be seen, but N283 found the hint too thin | N283, P251 |\n| Orchard, temple | The hint is missing |"),
("| Quarry | Two ways in.","| Damaged panels in several places | Lines are broken, scratched or missing | The damage means three things: think back to how it was, or the damage is itself the hint, or it means nothing | Bad: one sign, three meanings | N468 |\n| Shipwreck door | It seems to break a rule that the cave teaches (P172), and hardly any panel leads up to it | Know the other signs well, then try the way on paper (P296) | Disputed: P172, P84 and N750 call it badly made, P296 found it clear | as named |\n| Quarry | Two ways in."),
("which count when they are full (P735, N97, P907).","which count when they are full (P735, N97, P907). One line lies in the fourth film, whose code is the prize of the challenge, so without that prize one pillar stays open (P98); N138 opened this film by guessing the code."),
("Others click by chance on a coloured lamp with flowers behind it in the town (P907).","Others click by chance on a coloured lamp with flowers behind it in the town (P907); N656 saw a first one at once from a tower of the start castle. Some miss it for long: N335 until almost the end, P610 in the whole first try, which was given up."),
("| Walking and running | Free; no jump; low steps can stop you.","| Walking and running | Free; no jump; ankle-high steps stop you (N646), and an unseen wall stands at every edge, so you must go back the way you came (N513, N828, P36)."),
("## 8. The timed challenge\n\nIt waits deep","## 8. The timed panels\n\n### Two doors on the main way\n\nNear the end of the mountain stand two doors with panels made by chance (N487, N742; P715 lists them just before the pillars). After a short time, 20 seconds as N487 remembers, or after a mistake (N408), a new panel appears. So nobody can copy an answer (N487, P172, P348, P904). The left one mixes block shapes with coloured squares and held N487 for 10 to 15 minutes; N742 got through by scribbling. **Everybody must pass here to see the first ending.** N172 stopped for good at timed panels close to the end, N426 for a while.\n\n### The timed challenge\n\nIt waits deep"),
("P852 was finished just as the first of the two pieces ended, with luck.","P852 was finished just as the first of the two pieces ended, with luck; P680 needed less than 3 minutes, with easy panels."),
("- Players made a mod with a harder challenge (P871).","- Players made a mod with a harder challenge (P871) and one that mixes all panels of the game anew, with an expert step (P525)."),
("441 (P798); N266 needed only about 370.","441 (P798); N266 needed only about 370. The least that is needed is far lower: fewer than 150 of the 523, says P324."),
])
ed('02',[
("| Pillars | Round panels before the last door;","| Two doors with a clock | Panels made by chance; a new one appears after about 20 seconds or after a mistake (01, part 8) | N487, N742, N408, P715 |\n| Pillars | Round panels before the last door;"),
("40 to 50 panels with the hardest form of all rules;","40 to 50 panels with the hardest form of all rules, among them squares whose colour changes step by step and which then count as one colour (P172);"),
("| Moving things | Boat, lift, platforms in the marsh, sails of the windmill | P907, N591, N691 |","| Moving things | Boat, lift, platforms in the marsh, sails of the windmill; parts of the line join only during the ride, which is why these things move slowly (P335, N126) | P907, N591, N691 |\n| Your own shadow | One puzzle needs it; which one is not told | P158 |"),
("| Films | Lines across the picture in the cinema, one of 57 minutes | P907, P173, P166 |","| Films | Lines across the picture in the cinema, one of 57 minutes. The film with the candle holds one at its very end: the picture draws back, and a broken wall and the damage of the screen join (P66). Some films can be wound forward to their line, the long one not (P324) | P907, P173, P166 |"),
("| Symmetry island, by the fading line | P964 |","| Symmetry island, by the fading line; so the text is also a hint for the panel (N329) | P964, N329 |"),
("this is what makes them work for those who like them (08-5).","this is what makes them work for those who like them (08-5). The length is not shown before the start, and a text can be heard only at its place (N969)."),
("| Turtle rock | By the waterfall | P151 |","| Turtle rock: a plain rock from the other sides | By the waterfall | P151, P26 |\n| A bird in flight, made of branches | Not told | P26 |"),
("23 finds, the full number","24 finds, the full number"),
])
ed('03',[
("The tree houses are reached by a boat that lies behind panels which already use stars (N350, P893, N438).","The tree houses are reached by a boat that lies behind panels which already use stars (N350, P893, N438), and once there you meet a large star panel before the one that introduces the rule (N646)."),
("- In the mountain it gets harder by disturbing the eye rather than by better thoughts (P550, N12, P893).","- In the mountain it gets harder by disturbing the eye and, at two doors, by a clock, rather than by better thoughts (P550, N12, P893, N487)."),
("- After the first ending a new, empty game is the current one (N579, P824).","- After the first ending a new, empty game is the current one (N579, P824). Nobody tells you that older saves can be loaded, so some never learn it (P172)."),
])
ed('05',[
("| 9. Pillars |","| 9. Two doors with a clock | Panels made by chance, a new one after about 20 seconds or a mistake (N487, N408) | N172 gave up at timed panels near the end | Know the signs of block and square well, let a bad panel pass and wait for an easy one (own advice) |\n| 10. Pillars |"),
("| 10. Water and cage |","| 11. Water and cage |"),
("a phantom, and a dream.\" (N235).","a phantom, and a dream.\" (N235). P309 names the Diamond Sutra, a Buddhist text, as the source."),
("P173 and P964 read it as a Buddhist thought on letting go.","P173 and P964 read it as a Buddhist thought on letting go. P20 sees a hint in the return to the start: the panels were only practice, and sun and gate, the first line of the second game, now stand right before you."),
("The full words of the closing voice,","The full words of the closing voice (only the last lines are quoted),"),
])
ed('07',[
("| Line goes dark, red symbols | Wrong, and these are the symbols that were broken (N914) |","| Line goes dark, red symbols | Wrong, and these are the symbols that were broken (N914). Not everywhere: N678 saw it only in the teaching rows, N769 only sometimes |"),
("This is the best part of the interface: no word, and it works in every language.","This is the best part of the interface: no word, and it works in every language. Its gap: the late, hard panels just say no, where help is needed most (N678)."),
("| Picture quality | Yes; low shadow quality makes shadow puzzles unreadable | N591, N349 |","| Picture quality | Three steps, v-sync, full screen (P22); more only by editing a file (N141). The game proposes a step at the start: N153 was told the highest, N349 a low one. Low steps make some panels unreadable, and trees appear late | N591, N349, N711, N153 |"),
("| Breaks; look at a far tree | P32 |","| Smoothing of the view changed until turning no longer makes dizzy | P976 |\n| Breaks; look at a far tree | P32 |"),
("| Hard of hearing | Bamboo, hedge maze, wreck | N845, N298 |","| Hard of hearing | Bamboo, hedge maze, wreck. The first ending can still be reached, since not every area is needed (P46, P573), but the game never says so | N845, N298 |"),
("| Unsteady hands | Places that ask for a spot to the pixel | N954, N818 |","| Unsteady hands | Places that ask for a spot to the pixel | N954, N818 |\n| Weak short memory | Walked mazes and hints that lie far from the panel; a phone picture helps | P556, N549 |"),
("| Without Steam | The files start without Steam too (P39) |","| Without net | The files start without Steam too (P39), and some play offline (P246, N215); N29 could not start it offline in February 2016 |"),
("but the drawing point is not seen (P248, P223) |","but the drawing point is not seen (P248, P223); mirrors in the water are wrong for two eyes (P602) |"),
])
ed('08',[
("It is one reader's judgement and may be off by about 10 either way. Of the other long reviews many were read only in their first part (12, part 2).","It is one reader's judgement and may be off by about 10 either way. The other reviews were read whole too, the long ones in two halves (12, part 2)."),
("- **For ours:** one large, late surprise that makes the known world new.","- **For ours:** one large, late surprise that makes the known world new, placed so that nobody can miss it: here N335 found it almost at the end and P610 not at all in a first try."),
("no wall ever stops the whole game; sleep solves a lot (P839).","no wall ever stops the whole game; sleep solves a lot (P839); and a task with a place of its own is easy to remember and to find again (P428)."),
("about the use of emptiness at the round pond.","about the use of emptiness at the round pond. Now and then the text even helps with the panel, as the one on the seen and unseen God beside the line that fades (N329)."),
("finds 17 of the 1,000 good reviews (P96, P196, P232, P280, P353,","and reading find 19 of the 1,000 good reviews (P44, P96, P196, P232, P280, P325, P353,"),
])
ed('09',[
("(one reader's sorting, about 10 either way; the review numbers stand in `_work/notes.md`). Several complaints can stand in one review. Of the other long reviews many were read only in their first part (12, part 2).","(one reader's sorting, about 10 either way; the review numbers stand in `_work/notes.md`). Several complaints can stand in one review. The other reviews were read whole too, the long ones in two halves (12, part 2)."),
("Statues and rooms raise questions that stay open (N18, N422, N591, P34).","Statues and rooms raise questions that stay open (N18, N422, N591, P34). Some rows and hidden panels open nothing at all, and a cable can end in a crevice (N30, N31, N609, P601)."),
("signs are needed long before the place that teaches them (N350, N438, P893).","signs are needed long before the place that teaches them (N350, N438, P893); in the tree houses a large star panel stands before the one that introduces the rule (N646)."),
("no link seen to the play (N832, N924, N350, N645).","no link seen to the play (N832, N924, N350, N645). Nobody sees how long a text is before it starts, it breaks the thought one is in, and it can't be taken along for later (N969)."),
("30 for another (N547), 40 to 60 for some ways to open (N516).","30 for another (N547), 30 for a lift that goes down after each mistake (N193), 40 to 60 for some ways to open (N516), a minute and a half for a platform over a narrow water (N575). Unseen walls at every edge and no jump make ways longer still (N513, N828, N219)."),
("- **How often:** 18 of 100.\n- **Why:** each wrong try costs the whole trip again (N222).","- **How often:** 18 of 100. Over all reviews 29 bad and 3 good ones hold one sentence of the shop page against the game, that it \"treats your time as precious\" (numbers in 12, part 3).\n- **Why:** each wrong try costs the whole trip again (N222). There is a reason for the slowness: many landscape lines join only while a machine moves (P335, N126, P489). But it stays slow for those who know nothing of these lines, and after they are found (N126)."),
("- **For ours:** nothing moves longer than three seconds; quick travel to known places.","- **For ours:** nothing moves longer than three seconds; if a secret needs a slow ride, let the player choose the speed; quick travel to known places."),
("coloured light and glass (N845, N298, N844, N115).","coloured light and glass (N845, N298, N844, N115). The colour lift even asks for knowledge of how light mixes, which the game never teaches (P701, N907, N750)."),
("- **Why:** no second way and no setting (N563).","- **Why:** no second way and no setting (N563). The first ending can be reached without the sound areas (P46, P573), but nobody is told, so people fight on or give up (N49, N353)."),
("Some panels in it have no solution on purpose and need to be spotted (N587, P852).","Some panels in it have no solution on purpose and need to be spotted (N587, P852). The two doors near the end of the mountain have a clock and chance as well, and those cannot be left out (N487, N507, N616, N426)."),
("- **Why:** it breaks the calm that they had come for (N651, N832).","- **Why:** it breaks the calm that they had come for (N651, N832, N507)."),
("- **What:** no map, no names, no list of open tasks or heard recordings (N10, N349, N476, N884, P357).","- **What:** no map, no names, no list of open tasks or heard recordings, no sign of how many are left (N10, N349, N476, N884, N264, P357). N519 and N742 each looked half an hour for the first panel of an area. After a pause of some weeks one no longer knows the rules nor the place, and nothing reminds (N256, N816, N898, P285, P417)."),
("- **For ours:** a picture map that fills itself.","- **For ours:** a picture map that fills itself, and a short reminder of the learned rules after a pause."),
("(N282, N510, N757, N884, N910).","(N282, N510, N757, N884, N910, N785)."),
("- **How often:** none of the 100; told by the five named above and by N585, so a rare complaint.","- **How often:** none of the 100. In all, 18 bad reviews and one good one tell of it (numbers in 12, part 3), about one in fifty of the bad ones."),
("where only one line counts.\n","where only one line counts. P152 takes the cases for a handful of oversights.\n"),
("| Low frame rate in some directions | 2018 to 2026 (N198, N693, N859, N953, N992) | still told |","| Low frame rate in some directions, short freezes | 2017 to 2026 (N96, N198, N693, N859, N953, N992) | still told |\n| Does not start while the computer is offline | February 2016 (N29) | not known; others played offline (P246, N215) |\n| One panel in the bamboo jungle \"utterly broken\" | 2017 (N163) | not known |\n| Achievement not given | 2016 (P76) | not known |"),
("| Keys can be changed since 2017-12-21 |","| Keys can be changed since 2017-12-21; N183 (2018) says that this setting does not work |"),
])
ed('11',[
("| A must-win race with chance | 09-14 |","| A must-win race with chance, as at the two doors in the mountain | 09-14 |"),
("and the game shows which sign was broken. Answers 09-3.","and the game shows which sign was broken, in the last task as well as in the first (07, part 3). Answers 09-3."),
("photos can be pinned to it. Answers 09-15.","texts once found can be heard again there; photos can be pinned to it. After a pause it shows in three pictures what you knew and where you stood. Answers 09-15, 09-4."),
("Say plainly what the game is; the first area free. Answers 09-7, 09-2.","Say plainly what the game is, and promise nothing that a tired player can throw back at you, as here the \"precious\" time (09-6); the first area free. Answers 09-7, 09-2."),
])
ed('12',[
("Two writers worked one after the other. The first read N1 to N1000 and P1 to P622 in these portions and was stopped early; the second read P623 to P1000 the same way and did not read the first 16 portions again, but tested 20 claims from the notes (right except for two small wordings). Since the repair of 2026-12-28 both chance samples and every review that this manual cites have been read to the last word, by one or the other. So today 1,069 reviews are read whole: 649 that were never shortened and 420 long ones. **Of 931 long reviews only the beginning was read**; their ends (about 814,000 characters) were only searched for words. A place, a fault or a thought that stands only there can be missing.",
"Two writers worked one after the other. The first read N1 to N1000 and P1 to P622 in these portions and was stopped early; the second read P623 to P1000 the same way and did not read the first 16 portions again, but tested 20 claims from the notes (right except for two small wordings). In the repair of 2026-12-28 both chance samples and all reviews that were cited then were read to the last word: with the 649 that had never been shortened 1,069 whole reviews. **The cut-off ends of the other 931 (about 814,000 characters) were read last, on the same day, by one more teammate**, in 15 portions; what they added is listed in `_work/notes.md`. So every review has been read to its end, but these 931 in two halves by two different readers, and the beginnings of most of them only once, by the first writer."),
("17 good reviews really say it, named in 08-13.","17 good reviews really say it; the reading of the ends added P44 and P325; all 19 are named in 08-13.\n\nThe sentence of the shop page, \"treats your time as precious\" (09-6): searched with `precious / kostbar / précieu / value (your / my) time / respects? (your / the player's) time`, each hit read, counted only where it speaks of the shop's or the game's own promise: N43 N45 N55 N76 N98 N100 N126 N138 N176 N180 N201 N257 N271 N281 N322 N328 N341 N374 N438 N456 N470 N531 N575 N578 N591 N733 N856 N989 N998, P140 P208 P314.\n\nA line that keeps the rules is refused (09-19): found with `only accept / only one (solution / answer / works) / multiple solutions / won't accept / одно решение / LA solution` and by reading: N65 N153 N279 N282 N424 N510 N583 N585 N708 N757 N785 N792 N827 N884 N887 N904 N910 N947, P152. Players who misread a rule can be among them.\n\nRules forgotten after a pause (09-15): found by reading, five reviews, named there; surely not all."),
("start value of the view (80 or 84),","start value of the view (80 or 84), picture step that the game proposes at the start (N153 the highest, N349 a low one), time at the two doors in the mountain (20 seconds, one player), fewest panels for the first ending (fewer than 150, one player),"),
])
