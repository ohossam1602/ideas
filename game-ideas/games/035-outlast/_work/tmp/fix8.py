# -*- coding: utf-8 -*-
"""Mends after the second reading: quotes, contradictions, claims stronger than their evidence, gaps in 12."""
import sys, pathlib

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(r"D:\Omar Games\games\035-outlast")
texts, bad = {}, []


def mend(name, old, new):
    if name not in texts:
        texts[name] = (ROOT / name).read_text("utf-8").replace("\r\n", "\n")
    n = texts[name].count(old)
    if n != 1:
        bad.append(f"{name}: {n}x {old[:100]!r}")
        return
    texts[name] = texts[name].replace(old, new)


f = "00-overview.md"
mend(f, "10 people plus contractors, 14 months of production after about 1.5 years of concept work and search for money",
        "10 people plus contractors; 14 months of production, after about 18 months spent on the pitch, a trailer and the search for money")
mend(f, "\"about 90 minutes\" on average on Steam, after 12 years; the creative director calls it a badge of honour.",
        "around 90 minutes on average on Steam, even after more than 12 years (as MobileSyrup reports the creative director), who calls it \"almost like a badge of honour\".")
mend(f, "| Finished the game | 25.2 % of the Steam owners | Steam achievements, 2026-12-25 |",
        "| Finished the game | 25.2 % of the Steam owners have the achievement. It came on 30 April 2014, eight months after release: who finished earlier and never started the game again is missing, so the true share may be higher | Steam achievements, 2026-12-25 |")
mend(f, "| January 2015 | about 3 million units of game and add-on on all platforms |",
        "| January 2015 | about 3 million units of game and add-on \"downloaded on all platforms\" (paid and free copies not told apart) |")

f = "01-gameplay.md"
mend(f, "On Normal most players say no: \"never ran out\" is common, bit-tech calls them",
        "On Normal many say no: collect well and \"you'll never run out\" (N122), NintendoWorldReport \"never ran low on batteries in the normal game settings\", bit-tech calls them")
mend(f, "(\"since only in darkness you are not noticed\")",
        "(\"since only in darkness you are not noticed\", translated from Russian, P902)")
mend(f, "(first version: shake the mouse; reworked on 24 Sep 2013, the new input is not named in the sources read); then you may run",
        "(first version: shake the mouse. The Steam news of 24 Sep 2013 says the struggles were reworked and mouse shaking removed, yet gamepressure's add-on pages of May 2014 still say \"move the mouse to shake him off\": the sources differ); then you may run")
mend(f, "| Walk | normal, fairly quiet |", "| Walk | normal; quieter than running |")
mend(f, "Walking and crouching are mostly safe.",
        "Crouching is the quietest way. Walking is quieter than running (a gamepressure writer walks so as not to be heard), though one player finds even the steps loud (N612).")
mend(f, "the music itself reports the state: quiet unease = nobody or searching, fast strings = you are seen, silence = he gave up.",
        "the music itself reports the state: none = nobody hunts you, gloomy and slow = a hunter is near and has not seen you, fast and tense = you are seen, fading = he has lost you (Steam reviews, e.g. N287).")
mend(f, "Only numbers change, not the behaviour,",
        "One player sums up what the level sets: how many batteries there are, how fast they run out and how many hits you can take (N122, 2015). Only numbers change, not the behaviour,")
mend(f, "15. Down into the cellar: two pumps, a switch, a man with a club in the dark. From here on the game is what it will be.\n",
        "15. Down into the cellar: two pumps, a switch, a man with a club in the dark. From here on the game is what it will be.\n\nTiming: the TV of step 8 comes after about ten minutes (GamesBeat), so the quarter of an hour ends somewhere between steps 10 and 13 (guess). The later steps are kept because they show the last things the opening teaches.\n")

f = "02-content.md"
mend(f, "rooms patrolled by the cook around the trapped doctor (canteen with ice room, washroom, dark side rooms)",
        "rooms around a prisoner handcuffed to a door, patrolled by the cook (canteen with ice room, washroom, dark side rooms)")
mend(f, "under a broken fence to the church", "over a damaged fence to the church")
mend(f, "air locks that blow decontamination gas (\"purge gates\")",
        "air locks that blow decontamination gas (one paper there is the Purge Gate Maintenance Memo)")
mend(f, "| 1, 2, 4, 6, 7, add-on |", "| 1, 2 (only traces: his cell, writing), 4, 6, 7, add-on |")

f = "03-progression-and-economy.md"
mend(f, "an achievement (25.2 % of owners have it, Steam, 2026-12-25) |",
        "an achievement (25.2 % of owners have it, Steam, 2026-12-25; added eight months after release, so more may have finished) |")
mend(f, "| \"far fewer\" | PowerPyx |",
        "| fewer (N122); on Insane \"significantly less batteries\", at the same fixed places as on Nightmare | PowerPyx; N122 |")
mend(f, "| about 3 minutes of night vision | not found | one player's measurement |",
        "| about 3 minutes of night vision | shorter, says one player (N122); no figure found | one player's measurement; N122 |")
mend(f, "5. One honest price, discount weeks, a free gift at the right moment and one good add-on: this carried a team of ten for thirteen years.",
        "5. Plan the money as this game did: one honest price, discount weeks, a free gift at the right moment and one good add-on.")

f = "05-story-and-characters.md"
mend(f, "Waylon frees himself, takes a camera and runs",
        "Waylon gets out of his restraints (Wikipedia; in the game a fellow inmate then opens the cell, gamepressure), takes a camera and runs")
mend(f, "a tailor who makes \"perfect guests\" for his party out of people", "a tailor who builds guests for his party out of people")
mend(f, "a cult of \"the Signal\" with its own signs and songs", "a cult of a radio signal, with its own signs and songs")

f = "06-sound-and-music.md"
mend(f, "\"the most exact way to know whether you are safe\" (translated)",
        "\"the most exact way to know whether you are safe\" (translated from Chinese, N287)")
mend(f, "Crouching is the only quiet way to move (Steam review).",
        "Only crouching is truly quiet, one player writes: walking already sounds loud (N612). A guide writer walks so as not to be heard (gamepressure).")
mend(f, "it tells \"hunted\" and \"safe\", never \"someone is near\"; that is",
        "it tells only hunted or safe, never that somebody is near; that is")

f = "08-what-players-liked.md"
mend(f, "The chasers are \"tragic figures\" (in sum).",
        "The chasers are \"deeply troubled or even tragic characters\" (P857).")
mend(f, "the old picture of the \"mad killer\".", "the old picture of the mad killer.")
mend(f, "- **What:** joke reviews: \"warm family game\", \"gym for running\", \"dating game\".",
        "- **What:** joke reviews that call it \"a really heart-warming game\" (translated from Chinese, P397), a \"running doe simulator\" (translated from Russian, P100) or a \"dating simulation\" (translated from Chinese, P491).")
mend(f, "Otherwise you sell a game that 75 % never finish.",
        "Otherwise you sell a game that most owners may never finish (only 25.2 % have the end achievement, which came eight months after release).")
mend(f, "Press opinions stand apart in each point and in a table at the end.",
        "Press opinions stand apart in each point and in a table at the end. The **Why** lines are this manual's reading unless a source is named.")

f = "09-what-players-disliked.md"
mend(f, "The press stands apart in each point or in the table at the end.",
        "The press stands apart in each point or in the table at the end. The **Reason** lines are this manual's reading unless a source is named.")
mend(f, "about 280 reviews, 28 %, the largest point in every year; also about 22 of the positive reviews.",
        "about 280 reviews, 28 %; the largest point in seven of the nine time slices of the reading, level with point 2 from late 2019 to mid 2021 and behind it from 2023 to 2025. Also about 22 of the positive reviews.")
mend(f, "The studio: \"some things needed more love. The ending was one of those things.\"; people like the end of the add-on more (postmortem, in sum).",
        "The studio on a playtest before release (July 2013): \"some things needed more love. The ending was one of those things.\" The postmortem's writer thinks the add-on's ending was more satisfying still (in sum).")
mend(f, "Only 25.2 % of the owners have the achievement for the end (Steam, 2026-12-25).",
        "Only 25.2 % of the owners have the achievement for the end (Steam, 2026-12-25). It was added eight months after release, so the true share who reached the end may be higher.")

f = "10-similar-games.md"
mend(f, "Players and, by his own words, the studio's head think the first game is better liked; reviews say \"closed rooms, purer fear\".",
        "Red Barrels co-founder Philippe Morin says the general view he reads on Reddit is that the first game is better (MobileSyrup, in sum); players who agree like its tight indoor rooms and its more coherent story (P484, P923).")
mend(f, "less story, less loneliness, needs others;",
        "less story, less loneliness, built for up to four although it can be played alone (Wikipedia);")

f = "11-how-ours-could-be-better.md"
mend(f, "and 08's warning that only a quarter reaches the end.",
        "and 08's warning that only about a quarter of owners have the achievement for the end.")
mend(f, "An exhibition \"Home of tomorrow\" from 1962", "An exhibition *Home of tomorrow* from 1962")

f = "12-sources.md"
mend(f, "| destructoid.com | refused (403).",
        "| gamechronicles.com | refuses programs | an Xbox One review that might name the buttons |\n| destructoid.com | refused (403).")
mend(f, "| First price of the add-on | Steam, PlayStation Blog, PC Gamer |",
        "| First price of the add-on | Steam, PlayStation Blog, PC Gamer |\n| Which button looks back over the shoulder | PCGamingWiki, gamepressure, Polygon |\n| Whether Insane must be unlocked first (only one review says so, N221) | Steam news, PCGamingWiki, PowerPyx, gamepressure |")
mend(f, "| Players of the series | 50 million (MobileSyrup; PC Gamer, 2026) | 60 million (PC Gamer; Deadline, 2026) | both named |",
        "| Players of the series | 50 million (MobileSyrup; PC Gamer, 2026) | 60 million (PC Gamer; Deadline, 2026) | both named |\n| Is anyone hostile about while the camera is lost? | TV Tropes: no | gamepressure: one attacker grabs you | both named |\n| Shaking a man off | Steam news, 24 Sep 2013: mouse shaking removed | gamepressure add-on pages, May 2014: move the mouse | both named |")

if bad:
    print("NOT written, fix these first:")
    print("\n".join(bad))
    sys.exit(1)
for name, t in texts.items():
    (ROOT / name).write_text(t, "utf-8", newline="")
    print("written", name)
