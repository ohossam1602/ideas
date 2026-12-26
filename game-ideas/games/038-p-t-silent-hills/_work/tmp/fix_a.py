# Exact replacements for the manual; prints every text that is not found.
base = "D:/Omar Games/games/038-p-t-silent-hills/"
E = []
def r(f, old, new): E.append((f, old, new))

f = "00-overview.md"
r(f, "After version 1.0.8 the author stepped back because of hate mail; he calls it about 97% complete (mp1st, 2026-10-21).",
     "After version 1.0.8 the author stepped back because of hate mail and called it about 97% complete (mp1st, 2026-10-21); releases went on after that (the project page names 1.1.1 and later ones, read 2026-12-25).")

f = "01-gameplay.md"
r(f, "| 0:00 | Black. A voice:", "| First start only | A loading picture of a forest, then the made-up studio's logo with a spooky sound (BFI, 2024-08-12); once, the options screen: brightness, subtitles, camera direction (port page: on PS4 too only at the first start) | Settings are asked once, then there is no menu in the way |\n| 0:00 | Black. A voice:")
r(f, "| Some thought the game was stuck and quit after 10 minutes (AVForums, 2014) |", "| One forum player was stuck there after about 10 minutes, \"seemingly with no way out\" (AVForums, 2014) |")
r(f, "| Many ran past the hole for minutes (4 or more players in one thread) |", "| Several players ran round for a long time before finding it (AVForums, 2014) |")
r(f, "| 3 | Crying in the bathroom | walk | Nothing. Crying and a bang behind the bathroom door |", "| 3 | Crying in the bathroom | walk | Nothing. A woman cries (Lisa, port) and something bangs on the bathroom door |")
r(f, "| Start again | concrete room | walk | The paper bag speaks if you zoom in |", "| Start again | concrete room | walk | A paper bag is on a table; in the rebuilt code it speaks only if Lisa has caught you (port) |")
r(f, "The game gives you scraps in seven languages, flashed for a second.", "The game gives you scraps in seven languages: five flashed for a second, Spanish and French ones whispered or played backwards.")
r(f, "(The voice file knows only this one word. \"Jarith\", \"Lisa\" or single letters, as 2014 guides claimed, are not in the data.)", "(The voice file knows only this one word. \"Jarith\", \"Lisa\" or single letters, as guides and rumours of 2014 claimed, are not in the data.)")
r(f, "| Follower that kills | loop 8 and after |", "| Follower that kills | loop 8; in loops 11 and 15 after one of her rushes |")
r(f, "Then she rushes at you; under 0.8 m she has you.", "Then she rushes at you; under 0.8 m the rush ends and she is your follower again, 3 m behind you, of the killing kind unless she has already killed you once.")
r(f, "- If you do not come near or look away she vanishes and the waiting starts again.", "- Solving any riddle switches her off for the rest of that loop (port).\n- If you do not come near or look away she vanishes and the waiting starts again.")
r(f, "**What being caught costs:** a scene of about 20 seconds,", "**What being caught costs:** a short scene (length not found),")
r(f, "| Creature in the sink | Cries in loops 3 to 6; speaks in loop 13; laughs in loop 15 | Look at it |", "| Creature in the sink (baby) | Cries in loops 4, 6, 9, 10 and 11 (the crying of loop 3 is Lisa's, port); speaks in loop 13; laughs in loop 15 | Look at it |")
r(f, "| Paper bag | Speaks once in the start room:", "| Paper bag | Speaks once, in the start room, after Lisa has caught you (port):")

f = "02-content.md"
r(f, "| Fixed scenes in the data | about 40, of which 30 are listed by name in section 7 (port) |", "| Fixed scenes | 33 cutscenes in the port's museum, listed in section 7; its code and test scripts name 41 scene files in all (port) |")
r(f, "| As before | Woman or baby crying, one hard bang on the bathroom door; from now on photo pieces can be found |", "| As before | A woman cries (Lisa, port), one hard bang on the bathroom door; from now on photo pieces can be found |")
r(f, "| Cries, laughs, speaks | 6, 13, 15; heard in 3, 9, 10, 11 |", "| Cries, laughs, speaks | seen in 6, 13, 15; crying heard in 4, 6, 9, 10, 11 (port) |")
r(f, "| Speaks once when you zoom; in the data it is empty (GamesRadar, 2019) |", "| Speaks once when you zoom, in the rebuilt code only after Lisa has caught you; in the data it is empty (GamesRadar, 2019) |")
r(f, "| Any | being caught (about 21 seconds) |", "| Any | being caught |")
r(f, "| No cockroaches; bag on a table speaks |", "| No cockroaches; a bag on a table (speaks only if Lisa has caught you, port) |")

f = "05-story-and-characters.md"
r(f, "13. The game seems to break down. You wake again; a bag tells you:", "13. The game seems to break down. You wake again in the first room, where a bag on a table may tell you:")

f = "08-what-players-liked.md"
r(f, "scores 1 to 10, thirty of them 10/10)", "scores 1 to 10, 27 of them 10/10)")
r(f, "32 of 46 Metacritic reviews praise the fear; 15 of them call it the scariest or one of the scariest games they know.", "at least 32 of 46 Metacritic reviews praise the fear; about 14 of them call it the scariest or one of the scariest games they know.")
r(f, "about 11 of 46 reviews use the word atmosphere or describe it; several say \"keeps it simple\".", "about 11 of 46 reviews name the atmosphere or describe it; one says it \"keeps it simple\".")
r(f, "3 of 46 reviews name it as the best part (others name it as the worst,", "2 of 46 reviews praise it, one of them as the best part (others name it as the worst,")
r(f, "- **How often:** 1 review, 2 forum posts.\n- **Why:** you doubt your memory", "- **How often:** 2 forum posts; one review (8/10, February 2016) names the random changes as a hurdle.\n- **Why:** you doubt your memory")

f = "09-what-players-disliked.md"
r(f, "the most named fault. 6 of 46 reviews, at least 8 forum posts, nearly every press text.", "the most named fault. 7 of 46 reviews, at least 8 forum posts, nearly every press text.")
r(f, "Only the letters \"R3\" on a picture that many never see.", "The only help is the letters \"R3\" on a broken picture frame, which are easy to miss.")
r(f, "3 reviews, 2 forum posts; one asks for a third-person game, one for a gun.", "2 reviews, 2 forum posts; one review asks for a third-person game, one forum player for a gun.")
r(f, "about 12 of 46 reviews are sad or angry", "11 of 46 reviews are sad or angry")
r(f, "about 8 forum posts; 2014 guides give three different methods, two of them wrong.", "about 8 forum posts; guides give different words (\"Jarith\", the letter \"J\"), while the game's data knows only \"Jack\" (port).")
r(f, "4. Finished it: nothing left to do, no new mode.", "4. Finished it: there is no second mode to come back for (our reading; the texts read do not complain about it).")
r(f, "| PC port 2026 | Its author stopped after version 1.0.8 because of hate mail and threats (mp1st, 2026-10-21). The issue list I could open on 2026-12-25 showed no open fault report. |",
     "| PC port 2026 | Its author stepped back after version 1.0.8 because of hate mail and threats (mp1st, 2026-10-21); later versions followed. The project's issue list is closed because of spam and faults are reported on Discord (project page, 2026-12-25), so open faults could not be counted. |")
r(f, "| \"I've been trying different things for about an hour and getting absolutely nowhere!\" (forum, August 2014)", "| \"I've been trying different things for about an hour and getting absolutely nowhere!\" (forum, August 2014). Years later a player of another game praises it for keeping the spirit of P.T.'s puzzles \"while removing the completely frustrating parts of it\" (Steam review, October 2025)")

f = "10-similar-games.md"
r(f, "Read for this: all passages that name P.T. in the Steam reviews collected for the manuals 043 and 044. In 201 of 1,992 reviews of Visage it is named (146 happy, 55 unhappy; manual 043), in about 40 reviews of MADiSON. Eight years after its removal it is still the measure.",
     "Read for this: the English passages that name P.T. in the Steam reviews collected for the manuals 043 and 044. By a word search for \"P.T.\", \"PT\", \"playable teaser\" and \"Silent Hills\", 146 of 1,992 reviews of Visage name it (109 happy, 37 unhappy) and 30 of 1,433 reviews of MADiSON (23 happy, 7 unhappy); 98 of these 176 are English. Up to eleven years after its removal it is still the measure.")
r(f, "2. Being caught is part of the play: about 13 seconds of film, then you go on where you were.", "2. Being caught is part of the play: a short scene, then you go on where you were.")
r(f, "3. A follower who is really there, 3 metres behind you, before you ever see her.", "3. A follower who is really there, 3 metres behind you, though you cannot see her.")

f = "images/index.md"
r(f, "For study only: never use these in a game, a shop page or anything public.\n", "For study only: never use these in a game, a shop page or anything public.\n\nAbout a third (33 of 92) are 620 to 1,000 pixels wide, because their sources offer no larger ones (the GamesRadar walkthrough, GAME Watch, silenthillmemories.net, Kill Screen). Pictures 018, 081, 082 and 089 to 092 are from the PC port of 2026, and 041 and 083 to 085 from game data shown by others.\n")
r(f, "It is stylish, but many players never saw it (see 09).", "It is stylish, but easy to miss (our guess; see 09).")
r(f, "Many players ran past it for minutes;", "Several players ran past it for a long time;")

# apply
import collections
files = collections.OrderedDict()
for f, old, new in E:
    if f not in files:
        files[f] = open(base + f, encoding="utf-8", newline="").read()
    t = files[f]
    n = t.count(old)
    if n != 1:
        print("MISSING" if n == 0 else "TWICE(%d)" % n, f, "::", old[:90])
        continue
    files[f] = t.replace(old, new)
for f, t in files.items():
    open(base + f, "w", encoding="utf-8", newline="").write(t)
print(len(E), "replacements planned,", len(files), "files written")
