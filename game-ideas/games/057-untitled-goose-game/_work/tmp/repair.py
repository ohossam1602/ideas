import io, sys

sys.stdout.reconfigure(encoding="utf-8")
BASE = "D:/Omar Games/games/057-untitled-goose-game/"

E = {}


def r(f, old, new, n=1):
    E.setdefault(f, []).append((old, new, n))


f = "00-overview.md"
r(f, "fifteen harder extra jobs, four lists against the clock and a crown.",
     "fifteen harder extra jobs, four challenges against the clock and a crown.")
r(f, "Polygon (3 h), entertainment.ie (\"a normal playthrough\" 2 to 6 h); everything:",
     "Polygon (3 h); entertainment.ie: 2 to 6 h for a normal playthrough, \"depending on how many objectives you want to go through\"; everything:")

f = "01-gameplay.md"
r(f, "starts the clock in timed lists", "starts the clock in the timed challenges")
r(f, "(marked * below)", "(marked * in the task tables of 02)")
r(f, "After the end each of the four areas has a \"to do (quickly!!)\" list: all its jobs, including the last one,",
     "After the end one page, \"to do (quickly!!)\", holds four timed challenges, one per area: all the jobs of that area's list, including the last one,")
r(f, "PowerPyx, a trophy guide, rates the difficulty 3.5 of 10;",
     "PowerPyx, a trophy guide, puts its \"estimated trophy difficulty\" at 3.5 of 10 (how hard the full set of trophies is, not the game itself);")

f = "02-content.md"
r(f, "If she finds the basket she empties it and the line is no longer crossed (N83)",
     "If the shopkeeper takes things out of the basket again, the line is no longer crossed (N81)")
r(f, "the timed lists 2.3%, 2.2%, 1.8% and 1.7%", "the timed challenges 2.3%, 2.2%, 1.8% and 1.7%")
r(f, "flower basket, miniature goose hidden in a bush of the model village.", "flower basket.")
r(f, "castle with beam, golden bell.", "castle with beam, golden bell, miniature goose hidden in a bush.")
r(f, "| Vehicles | 1 parked yellow van (scenery) |",
     "| Vehicles | 1 parked yellow van (scenery) |\n"
     "| Modes | 2: one player, or two on one shared picture (free update, September 2020); no online play |\n"
     "| Looks of the goose | first goose and second goose (knob on the beak, redder beak and feet); ribbon and crown to wear |")

f = "03-progression-and-economy.md"
r(f, "(4 timed lists)", "(4 timed challenges)")
r(f, "| Four timed lists |", "| Four timed challenges |")
r(f, "- The timed lists are repetition by design", "- The timed challenges are repetition by design")

f = "04-art-and-look.md"
r(f, "| Fright | Wings up, thing drops, short panic run |",
     "| Fright | Wings up, thing drops, short panic run (as shown in pre-release previews: PC Gamer, GamesRadar) |")
r(f, "The team, all from Melbourne, had never been to England (4Gamer report on the GDC 2021 talk \"Google Maps, Not Greyboxes\"). Their way:",
     "Jake Strasser, who did the level design for the Melbourne studio, had never been to England (4Gamer report on his GDC 2021 talk \"Google Maps, Not Greyboxes\"). The way to the village:")

f = "06-sound-and-music.md"
r(f, "Church bells end the timed lists.", "Church bells end the timed challenges.")
r(f, "two people say it is like a live pianist who gets tense, disappointed or silly (P449, P516).",
     "one player compares it to a live show that turns tense, deflated, rousing or comic with the situation (P449, translated), "
     "another says a funny piano tune comes in at the right moment of a prank (P516, translated).")

f = "07-controls-and-interface.md"
r(f, "| Own will | Too near to a person it runs by itself for a moment |",
     "| Own will | Too near to a person it runs by itself for a moment (GamesRadar preview, before release) |")
r(f, "In the twentieth try of a timed list it is only clumsy.", "In the twentieth try of a timed challenge it is only clumsy.")
r(f, "| Timed list only |", "| Timed challenges only |")
r(f, "- First words of the game: \"Press Y to honk\", over a bush.",
     "- First words of the game, over a bush: \"Press Y to honk\" on Switch (Tom's Guide, entertainment.ie); PC Gamer quotes \"press X to honk\".")
r(f, "- **Weak:** the use of the wings is never shown (N651);",
     "- **Weak:** what the wings are good for is hardly taught: only the two pub patrons act the move out for the goose to copy (GamesRadar, Screen Rant), "
     "and one player did not know \"what spreading your wings is good for\" (N651);")
r(f, "- No choice against the clock for the timed lists.", "- No choice against the clock for the timed challenges.")

f = "08-what-players-liked.md"
r(f, "**In their words:** \"a simple comedy game like this doesn't need to overstay its welcome.\"",
     "**Reason:** players write that the joke stops before it gets tired (\"never overstays its welcome\", P770); something this small can be put down "
     "whenever, without feeling committed to it (P928), and its few buttons let people who hardly play join in (P990).\n"
     "**In their words:** \"a simple comedy game like this doesn't need to overstay its welcome.\"")
r(f, "the four lists against the clock divide people sharply", "the four challenges against the clock divide people sharply")

f = "09-what-players-disliked.md"
r(f, "about 115 of 920; the highest value in proportion of all wishes.", "about 115 of 920, and about 85 of the friendly texts.")
r(f, "two reviewers pointed at 43.5% already in September and October 2021 (N249, N253).",
     "two reviewers pointed at this already in September and October 2021: N249 gave 43.5%, N253 asked why not even half of the players had the first-level achievement.")
r(f, "| 10 | Lists against the clock, football goal |", "| 10 | Challenges against the clock, football goal |")
r(f, "### 10. Lists against the clock, football goal", "### 10. Challenges against the clock, football goal")
r(f, "**What exactly:** four lists, about 6 minutes each", "**What exactly:** four timed challenges, about 6 minutes each")
r(f, "| After the credits | clock lists |", "| After the credits | clock challenges |")
r(f, "**For a new game:** test with old pads",
     "**Reason:** a cause is stated for one trouble only: the hang in the menu came from Unity, the game's engine, failing to read the time-zone data of some "
     "Windows PCs (goose.game/history, 1.1.2). For the rest the writers name none; (guess) pads, Macs and streaming set-ups got less testing than the main "
     "systems, and the goose or loose things can end up in places the physics does not let them out of.\n\n"
     "**For a new game:** test with old pads")
r(f, "a big city, other animals or a second part.\n",
     "a big city, other animals or a second part.\n"
     "**Reason:** the small studio (four people when the goose was made) turned to its next game: it made a first prototype of Big Walk in the pandemic "
     "lockdowns, and that game took six years, out in August 2026 (Wikipedia \"House House\" and \"Big Walk\"); that this is why the goose got no more is "
     "our guess. Players ask for more because they liked it and it ends early: \"Thank you for making it, we only wish there was more.\" (P364)\n")
r(f, "**How to read it:** nothing in the game changed.",
     "**Reason:** (a) some still hold the year as an Epic-only game against it: \"Can never recommend games that do this\" (N355). (b) In December many write "
     "that a game should be a way out of politics and an award stage is the wrong place (\"Gaming should be an escape\", N880); others reject the stance "
     "itself (N877).\n"
     "**How to read it:** nothing in the game changed.")

f = "10-similar-games.md"
r(f, "| Big Walk | 2026, House House, Panic | not checked | PC 91 |", "| Big Walk | 2026, House House, Panic | 93% of 41,614 | PC 91 |")

f = "11-how-ours-could-be-better.md"
r(f, "| Timed lists as the only way to the final reward |", "| Timed challenges as the only way to the final reward |")

f = "12-sources.md"
r(f, "All job solutions, timed lists, reward", "All job solutions, timed challenges, reward")
GR = "https://www.gamesradar.com/uk/untitled-goose-game-"
r(f, GR + "get-thrown-over-the-fence/, .../-crown/, .../-make-the-old-man-fall-on-his-bum/, .../-two-player-mode-split-screen-multiplayer/",
     GR + "get-thrown-over-the-fence/, " + GR + "crown/, " + GR + "make-the-old-man-fall-on-his-bum/, " + GR + "two-player-mode-split-screen-multiplayer/")
PG = "https://www.polygon.com/guides/2019/9/24/"
r(f, "| https://www.polygon.com/guides/2019/9/24/ (five pages: garden, high street, back gardens, pub, model village and as-well list) | Job solutions per area, one picture each |",
     "| " + PG + "20880640/untitled-goose-game-garden-to-do-list-walkthrough/ | Job solutions, garden; one picture |\n"
     "| " + PG + "20881601/untitled-goose-game-the-high-street-to-do-list-walkthrough/ | Job solutions, high street |\n"
     "| " + PG + "20882036/untitled-goose-game-back-gardens-to-do-list-walkthrough/ | Job solutions, back gardens |\n"
     "| " + PG + "20882149/untitled-goose-game-pub-to-do-list-walkthrough/ | Job solutions, pub |\n"
     "| " + PG + "20882265/untitled-goose-game-guide-the-model-village-to-do-as-well-list-walkthrough-pc-ps4/ | Job solutions, model village and as-well list |")
SR = "https://screenrant.com/untitled-goose-game-"
r(f, "| " + SR + "garden-walkthrough/ and the high-street, back-gardens, pub and model-village pages |",
     "| " + SR + "garden-walkthrough/, " + SR + "high-street-walkthrough/, " + SR + "back-gardens-walkthrough/, " + SR + "pub-walkthrough/, " + SR + "model-village-walkthrough/ |")
r(f, "848350 (Katamari) |", "848350 (Katamari), 1478500 (Big Walk) |")

f = "_work/notes.md"
r(f, "N83 basket item gets uncrossed", "N81 basket item gets uncrossed")

# apply: first check everything, then write
out = {}
bad = []
for f, reps in E.items():
    with io.open(BASE + f, encoding="utf-8", newline="") as fh:
        t = fh.read()
    nl = "\r\n" if "\r\n" in t else "\n"
    for old, new, n in reps:
        o, w = old.replace("\n", nl), new.replace("\n", nl)
        c = t.count(o)
        if c != n:
            bad.append((f, old[:80], c))
            continue
        t = t.replace(o, w)
    out[f] = t
if bad:
    print("NOT WRITTEN, mismatches:")
    for b in bad:
        print(b)
    sys.exit(1)
for f, t in out.items():
    with io.open(BASE + f, "w", encoding="utf-8", newline="") as fh:
        fh.write(t)
    print("written", f, len(E[f]))
