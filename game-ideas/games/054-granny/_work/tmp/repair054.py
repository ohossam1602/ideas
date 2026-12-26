import io, sys

ROOT = "D:/Omar Games/games/054-granny/"
edits = {}


def e(f, old, new):
    edits.setdefault(f, []).append((old, new))


# ---- 01 gameplay
f = "01-gameplay.md"
e(f, "being run over by the car (`048-granny-drives-the-car-game-over.jpg`) and others",
  "being run over by the car if she catches you in the garage on the last day in Nightmare (Newsweek on version 1.6; other modes not found; `048-granny-drives-the-car-game-over.jpg`) and others")
e(f, "| Pushing over the boxes, breaking planks |",
  "| Your own steps in Nightmare | your shoes squish through blood (Newsweek on version 1.6) | No |\n| Pushing over the boxes, breaking planks |")
e(f, "so we take every noise as equal (guess).\n",
  "so we take every noise as equal (guess).\n\n"
  "**Your own steps.** The maker names two sounds that bring her, a dropped thing and a creaking floor: \"if you drop something on the floor or walking on a creaking floor she will start running to the place she heard that sound\" (Steam store page). Plain steps are not named, yet guides speak of walking noise. BlueStacks (March 2024) lists \"the amount of noise your character makes by walking\" among the things the level changes and advises \"Walk slowly to prevent attracting Granny's attention\". In Nightmare your shoes squish in blood, which \"makes it pretty hard to keep Granny from hearing you\" (Newsweek). Whether a plain step on a sound floor is ever heard was not found; our reading (guess) is that outside Nightmare it is not, and that the guides mean the creaking boards.\n\n"
  "**What crouching is for.** The little man on phones and `C` on PC switch between standing and crouching (Newsweek, 2018; `07`). Crouching gets you into low openings: the small crank tunnel of the spider cellar is entered that way (fan wiki, search result only), and so, by our reading, are the crawlspaces where she cannot follow (below). Players also crouch by a door while she passes (`013-crouching-behind-door-granny-on-stairs.jpg`); a Chinese player's walkthrough has you crouch behind the sauna door and shut it once she is inside (Steam review, August 2021). Hiding under a bed or in a wardrobe is a separate action (a sign on phones, `R` on PC). No source says that crouching makes you quieter or harder to see; not found.\n")
e(f, "Walk, look, crouch, use, drop.",
  "Walk, look, crouch (into low openings, see the noise section), use, drop.")
e(f, "\"She stands there. Not moving. Just staring\"", "\"Not moving. Just staring\"")
e(f, "how long a bear trap holds, and the full list of game-over scenes. Looked in the press guides,",
  "how long a bear trap holds, whether she ever hears plain steps on a sound floor, whether crouching makes you quieter or harder to see, and the full list of game-over scenes. Looked in the maker's store text, the press guides,")

# ---- 02 content
f = "02-content.md"
e(f, "a screwdriver safe, tunnel for the wheel crank, lift | the spider mother's ground | `060` |",
  "a screwdriver safe, a small tunnel where the wheel crank lifts iron bars to rooms with cupboards (fan wiki, search result only), lift | the spider mother's ground | `060`, `116` |")
e(f, "| Wheel crank | wheel mechanism in the spider cellar | hidden closet / sauna bench / crawlspace / microwave / ventilator |\n", "")
e(f, "| Picture pieces (4) | complete the torn photo in the basement for a bonus day | places not found |",
  "| Picture pieces (4) | complete the torn photo in the basement for a bonus day | random open places such as bathtub, wardrobe, kitchen counter or basement (a weak guide, cypaint.com) |\n"
  "| Wheel crank | put on a stub in the crank tunnel of the spider cellar, it lifts iron bars to rooms with cupboards (fan wiki, search result only); the pipe does not need it | hidden closet / sauna bench / crawlspace / microwave / ventilator |")
e(f, "| Chest puzzle | lift in the spider cellar, probably wheel crank |",
  "| Chest puzzle | lift in the spider cellar; our count below also asks for the wheel crank (guess) |")
e(f, "the chest puzzle needs the wheel crank.) So one set",
  "the chest puzzle needs the wheel crank. The fan wiki gives the crank another job, the bars before the cupboard rooms (search result only); counted that way, with every numbered cellar cupboard behind the bars, no figure moves by more than 1.) So one set")
e(f, "| Run over by the car in the garage (since 1.6) | after the last day | `048` |",
  "| Run over by the car in the garage (since 1.6) | Nightmare: she catches you in the garage on the last day (Newsweek); other modes not found | `048` |")
e(f, "and another in 1.7.3, without saying what they show.",
  "and another in 1.7.3, without saying what they show. Only Newsweek's report on 1.6 ties the car scene to Nightmare; the notes list that version's new game-over scene as a point of its own beside the Nightmare option, so whether it plays in other modes too is not known.")
e(f, "the exact chest puzzle, the places of the picture pieces and the full list of death scenes.",
  "the exact chest puzzle, what the wheel crank opens (only a search summary of the fan wiki), the exact places of the picture pieces (a weak guide says random) and the full list of death scenes.")

# ---- 03 progression
f = "03-progression-and-economy.md"
e(f, "Fans call it tension, critics \"a waiting game\" (June 2026).",
  "Fans call it tension; one unhappy player writes that it \"turns into a waiting game\" (Steam review, June 2026).")
e(f, "A game from 2017 got most of its Steam attention in its ninth year.",
  "A game from 2017 drew more Steam reviews in its ninth year (November 2025 to October 2026: 5,088 of 12,739, 40 %) than in any other year.")

# ---- 05 story
f = "05-story-and-characters.md"
e(f, "Guillotine, run over by your own way out, and others.",
  "Guillotine, run over by your own way out (caught in the garage on the last day in Nightmare, Newsweek; other modes not found), and others.")

# ---- 06 sound
f = "06-sound-and-music.md"
e(f, "## The great weak point: her steps\n\nThree groups contradict each other:",
  "## A weak point: her steps\n\nPress and players do not quite agree:")
e(f, "- Many players of the PC version say there are none: \"the grandma doesn't have any footsteps\" (April 2025); \"you can't hear footsteps if not look at her\" (February 2022); a Korean player complains bitterly that the steps were removed (January 2021).\n- One likes it: \"it catches you off guard\".",
  "- A few players of the PC version miss them. Among about 1,555 reviews with text, our word searches found four that name her steps (January 2021 to July 2025) and three more that say she cannot be heard or located (April 2019 to January 2022): \"you can't hear footsteps if not look at her\" (February 2022); a Korean player complains bitterly that the steps were removed (January 2021).\n- One of the four likes it: \"the grandma doesn't have any footsteps\", so \"it catches you off guard\" (April 2025).")
e(f, "The complaints in our sample date from 2021 to 2025, so the steps may be quiet, or differ between versions (guess).",
  "The complaints in our sample run from April 2019 to July 2025 and the praise from January 2019 to July 2026, so they are not tied to one period; the steps are probably faint rather than gone (guess).")
e(f, "Our reading: on PC the steps are missing or far too quiet, while doors and laughter still give her away. In a game about hearing this is the most costly sound mistake of all.",
  "Our reading: for some PC players the steps are too faint to place her, while doors and laughter still give her away. In a game about hearing that is a costly sound mistake.")

# ---- 07 controls
f = "07-controls-and-interface.md"
e(f, "| Little man | upper left | stand or crouch |",
  "| Little man | upper left | stand or crouch (crouch for low openings, see `01`) |")
e(f, "This is asked for from the first day to today, and it is worst for French keyboards,",
  "Players have asked for one since the first weeks (Ctrl for crouching, December 2018) and still in February 2025 (keys that can be changed); it is worst for French keyboards,")

# ---- 08 liked
f = "08-what-players-liked.md"
e(f, "about 62, a larger share every year; the largest group since 2024.",
  "about 62, almost all of them since 2024 (40 of the 43 review numbers noted); the largest group since 2024.")

# ---- 09 disliked
f = "09-what-players-disliked.md"
e(f, "76 of the 700 had given the game back.",
  "90 of the bad reviews are marked refunded (76 of them among the 579 with text).")
e(f, "in the middle of a wave of videos and without new content.",
  "in the middle of a wave of videos and with little new: only the Halloween theme (28 October 2025) and the Christmas theme (1 December 2025) had come shortly before (Steam news).")
e(f, "- **Why:** every version only added rooms and drawers, while the number of useful things stayed near 31 per run.",
  "- **Why:** almost every version made the house bigger. Things to find were added too (the maker's notes for 1.1, 1.3, 1.4, 1.5 and 1.8), but a run on 1.8 moves only 31 items (own count, `02` section 3) through all of it (guess that the rooms grew faster than the things).")
e(f, "### 11. You cannot hear her steps, but the music shouts", "### 11. Some cannot hear her steps, but the music shouts")
e(f, "- **What exactly:** many PC players hear no steps; chase music",
  "- **What exactly:** a few PC players hear no steps or cannot tell where she is; chase music")
e(f, "drowns the rest.\n- **How often:** about 10.\n",
  "drowns the rest.\n- **How often:** about 10: seven reviews on her steps or on not hearing her (one of them likes it), three asking to switch the chase music off.\n")
e(f, "kept the spider, the trap floor and the spider mother (phones for nearly three years, PC for more than two, until autumn 2025);",
  "kept the spider and the trap floor, which stay (`01`), and also the spider mother (on phones for nearly three years, on PC for more than two, until autumn 2025);")

# ---- 10 similar
f = "10-similar-games.md"
e(f, "- **Better:** light is a real supply: a generator must be fed, the hand-cranked torch is noisy, saving costs fuel, the revolver has hardly any shots; lockers and finds change in each run.",
  "- **Better:** light is a real supply: the generator burns scarce fuel, the hand-cranked torch is noisy, ammunition is very scarce and supplies lie in random places (Wikipedia); in the added Shell Shock and Custom modes even saving costs fuel (Steam page).")

# ---- 12 sources
f = "12-sources.md"
e(f, "| keys, what each opens, 6 pictures |",
  "| keys, what each opens, 6 pictures; what the level changes (light, walking noise, speed) |")
e(f, "| https://gamersvora.com/guides/granny-main-door-escape/ |",
  "| https://cypaint.com/article/what-does-the-piece-of-painting-do-in-granny | a weak guide: where the picture pieces lie |\n| https://gamersvora.com/guides/granny-main-door-escape/ |")
e(f, "| https://store.steampowered.com/app/1944430/Amnesia_The_Bunker/ | Amnesia: The Bunker |",
  "| https://store.steampowered.com/app/1944430/Amnesia_The_Bunker/ | Amnesia: The Bunker |\n| https://en.wikipedia.org/wiki/Amnesia:_The_Bunker | Amnesia: The Bunker: generator, fuel, random supplies |")
e(f, "for https://granny.fandom.com/wiki/Elevator (lift, chest room, spider mother) and",
  "for https://granny.fandom.com/wiki/Elevator (lift, chest room, spider mother), https://granny.fandom.com/wiki/Wheel_Crank_Tunnel (what the crank does, tunnel entered crouching), https://granny.fandom.com/wiki/Crouching (says nothing on noise) and")
e(f, "nothing came of the last two).",
  "nothing came of the last two). The repair after the check used two more (walking and crouching; wheel crank).")

# ---- pictures
f = "images/index.md"
e(f, "The player crouches in the entrance hall while Granny climbs the stairs;",
  "The player crouches by the front door while Granny comes down the stairs;")

# ---- apply, all or nothing
out = {}
problems = []
for name, lst in edits.items():
    s = io.open(ROOT + name, encoding="utf-8", newline="").read()
    crlf = "\r\n" in s
    if crlf:
        s = s.replace("\r\n", "\n")
    for old, new in lst:
        n = s.count(old)
        if n != 1:
            problems.append((name, n, old[:90]))
            continue
        s = s.replace(old, new)
    out[name] = (s, crlf)
if problems:
    for p in problems:
        print("PROBLEM", p)
    sys.exit(1)
for name, (s, crlf) in out.items():
    if crlf:
        s = s.replace("\n", "\r\n")
    io.open(ROOT + name, "w", encoding="utf-8", newline="").write(s)
    print("written", name, len(edits[name]))
