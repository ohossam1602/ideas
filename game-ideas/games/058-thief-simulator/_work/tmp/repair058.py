# Repair of the gaps in checks/058-1.md. Every old text must stand exactly once.
import io, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
problems = []


def read(name):
    with io.open(os.path.join(ROOT, name), encoding="utf-8", newline="") as f:
        return f.read()


def write(name, text):
    with io.open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="") as f:
        f.write(text)


def sub(name, pairs):
    text = read(name)
    for old, new in pairs:
        n = text.count(old)
        if n != 1:
            problems.append(f"{name}: {n} x {old[:70]!r}")
            continue
        text = text.replace(old, new)
    write(name, text)


def after(name, point, marker, line):
    """Put a line after the line that starts with marker inside point ### point."""
    lines = read(name).split("\n")
    head = [i for i, l in enumerate(lines) if l.startswith(f"### {point}. ")]
    if len(head) != 1:
        problems.append(f"{name}: point {point} found {len(head)} times")
        return
    i = head[0] + 1
    while i < len(lines) and not lines[i].startswith("### ") and not lines[i].startswith("## "):
        if lines[i].startswith(marker):
            lines.insert(i + 1, line)
            write(name, "\n".join(lines))
            return
        i += 1
    problems.append(f"{name}: no {marker} in point {point}")


# ---------------- gaps 1, 3 and small things: story
sub("05-story-and-characters.md", [
    ("then goes into the best-watched house, the Adams (208), and gets the real one.",
     "then goes into a house that is never empty, the Adams (208), and gets the real one."),
    ("| **The mansion** | House 304 belongs to the Lombardis: four people, all armed, always there. He hides the evidence in the garage and the explosives in the office on the first floor | reviews, Mar 2025 and Nov 2026 |",
     "| **The mansion** | House 304 belongs to the Lombardis (two reviews call it Vinny's house): four people, all armed, always there. He hides the evidence in the garage and the explosives in the office | Wikipedia; reviews, Sep and Nov 2026 |"),
    ("| **End** | He drives to a marked place, presses the button, the mansion blows up with Vinny inside, credits. If you go back later, Vinny is gone and only three guards are left | reviews, Jan 2023 and Nov 2026; achievements list |",
     "| **End** | He drives to a marked place, presses the button, the mansion blows up with Vinny inside, credits. A player who went to look afterwards found Vinny gone and only three guards left | Wikipedia; TV Tropes; review, Nov 2026; the visit afterwards: a review of Jan 2023, written in Chinese; pictures 110, 111 |"),
    ("in the newest add-on calls from \"the Archivist\", who wants every piece of four private museums (Dec 2026) | patch notes |",
     "in the newest add-on calls from \"the Archivist\", who wants every piece of four private museums (Dec 2026) | patch notes |\n| **Outside the story: Prison Simulator** (patch of 4 to 5 Nov 2021) | \"a special mission from Prison Simulator\", as the patch note calls it. One player tells of an ending that fits: he took a stolen painting to the pawn shop, an unknown cutscene started, police arrested him, and an advertisement for Prison Simulator stood as the \"game over\" screen. That this was the mission is our reading (guess) | news, 5 Nov 2021; review, Jun 2022 |"),
    ("After the explosion of the first home players still find it at the top of the travel list.",
     "After the first home has been blown up, the button that leads back to it stays for good, and one player keeps pressing it by mistake (review, Mar 2024, in Chinese)."),
    ("3. Give the traitor a face-to-face moment. Here the player never meets the man he hunts.",
     "3. Give the traitor a face-to-face moment. Here he waits somewhere in the house that goes up, but no source describes a scene with him."),
])

# ---------------- gap 2: prices (read on the store pages with US prices)
sub("03-progression-and-economy.md", [
    ("| Shopping Center | 3.99 | 10 Dec 2024 | 53% of 95 |",
     "| Shopping Center | 6.99, 2.09 in the sale of 25 Dec 2026 (70% off) | 10 Dec 2024 | 53% of 95 |"),
    ("| Private Collection | 5.39 | 14 Dec 2026 | 78% of 14 |",
     "| Private Collection | 6.99, 6.29 on 25 Dec 2026 (10% off) | 14 Dec 2026 | 78% of 14 |"),
    ("| Stolen things (first time ten times as much), stealth bonus, letter of the trip |",
     "| Stolen things (first time ten times as much), stealth bonus (about a quarter more at five stars) |"),
    ("- Advertising stands in the main menu (picture 093: two add-ons, part 2 and \"FOLLOW PlayWay\"), in the news (about 34 of the 95 posts are about other games, bundles or sales, in 2021 and 2022 nearly all; our count) and once as a game-over screen for Prison Simulator (review, Jun 2022). It annoys paying customers.",
     "- Advertising stands in the main menu (picture 093: two add-ons, part 2 and \"FOLLOW PlayWay\"), comes up when a player quits (review, Jan 2026), fills the news (about 34 of the 95 posts are about other games, bundles or sales, in 2021 and 2022 nearly all; our count) and once served as the \"game over\" screen of a Prison Simulator crossover (patch of Nov 2021; review, Jun 2022). It annoys paying customers (reviews, Jan 2021 and Jan 2026)."),
])

# ---------------- gaps 3, 8: content
sub("02-content.md", [
    ("| Own house | Buy furniture and wallpaper; put stolen things on shelves; a complete collection of the newest add-on gives a permanent bonus |",
     "| Own house | Buy furniture and wallpaper; put stolen things on shelves; a complete collection of the newest add-on gives a permanent bonus |\n| Prison Simulator crossover (patch of 4 to 5 Nov 2021) | \"a special mission from Prison Simulator\" (patch note); no pay or place is given. One player reports the trigger and the end: a stolen painting brought to the pawn shop starts a cutscene, police arrest the thief, and an advertisement for Prison Simulator serves as \"game over\" screen (review, Jun 2022; that this is the mission of the patch note is our reading, guess) |"),
    ("Look at the \"Empty\" column: always, always, six hours, five, three, eight but shut, five, three, never. **That column is the real difficulty curve of the game.**",
     "Look at the \"Empty\" column: always, always, six hours, five, three, eight but with the blinds down, five, three, never, three, never, seven, never. The empty time shrinks over the first houses and then stops falling: 101, one of the last three, is empty for seven hours again, but everything there is electric and one resident is armed. **Late houses are made harder by their defences as well as by shorter empty hours.**"),
    ("| 29 | 304: put the evidence into the garage and the explosives into the office on the first floor | level 34, 7,615 |",
     "| 29 | 304: put the evidence into the garage (the goal seen in a picture), then the explosives into the office (Wikipedia; review, Nov 2026) | level 34, 7,615 |"),
])

# ---------------- gaps 3, 6, 9 and small things: gameplay
sub("01-gameplay.md", [
    ("There is no prison, no fine and no game over for good |",
     "There is no prison and no fine. The one \"game over\" screen that a player reports belongs to an advertisement, the Prison Simulator crossover of Nov 2021 (02, section 11) |"),
    ("Items that are *thrown* make no noise (review, Jul 2019), which nobody expects.",
     "Items that are *thrown* make no noise (review, Jul 2019), which nobody expects. Noise can also be used: the guide says that bricks can be thrown to distract people, and a resident comes to look when doors or drawers are loud. Players disagree on how far this works (06, section 3)."),
    ("| No talk, no lunch, no way to lure them |",
     "| No talk, no lunch; several players say that nothing lures them (06, section 3) |"),
    ("then one person who never leaves, at last three armed people who are always there.",
     "then one person who never leaves, then three who never leave (208), at last four armed people who are always there (304)."),
    ("The guide says that the letter multiplies the experience. Example: the first real job gave 70 points for things plus 17 stealth bonus, total 87, letter S! (picture 034). A thing",
     "The Gamepressure guide of 2018 says \"the higher the score (up to S), the more points you will get\". The summaries in our pictures do not show this between A and S!: each adds a stealth bonus of a quarter of the item experience, rounded down, at five stars, and nothing else (70 + 17 = 87 with S!, picture 034; 30 + 7 = 37 with A, picture 092). What a B or D does to the sum was not seen. A thing"),
    ("| S! | Never seen, good loot |",
     "| S! | Never seen; probably also needs a good haul (guess from pictures 034 and 092) |"),
    ("| S, A | Not seen; A also with five stars if little was taken (picture 092: three things, 37 points, A) |",
     "| S, A | Not seen; A also came with five stars when little was taken (picture 092: three things, 37 points; that the small haul is the reason is a guess) |"),
    ("| Console (~) | Official cheats, for example `freemoney` (10,000), `freeexp` (100), `iknowall` (all tips), `solazy` (skips a stuck story step) (reviews, Jan 2024 and Dec 2024) |",
     "| Console (~) | Cheat codes built into the game, for example `freemoney` (10,000), `freeexp` (100), `iknowall` (all tips), `solazy` (skips a stuck story step) (player reviews, Jan 2024 and Dec 2024; one calls them official, nothing from the studio was found) |"),
])

# ---------------- gaps 4, 5, 7 and small things: art
sub("04-art-and-look.md", [
    ("| Home without lamp | indigo `#110a27`, `#181836`, petrol `#294b65` | Moonlight, only shapes | `055-teapot-in-the-dark-110.jpg` |",
     "| Unlit room by day (10:31am) | indigo `#110a27`, `#181836`, petrol `#294b65` | Blue base light, only shapes | `055-teapot-in-the-dark-110.jpg` |"),
    ("Weather in the base game is dry; clouds and time of day change. Rain with wet, mirroring ground is seen in the shopping add-on (`079-petrol-station-in-the-rain.jpg`, `077-mall-street-in-the-evening.jpg`).",
     "Clouds and time of day change. No rain falls in any picture, and no source we read mentions rain. The ground is drawn wet and mirroring all the same, for example in the shopping add-on (`079-petrol-station-wet-ground-at-dusk.jpg`, `077-mall-street-in-the-evening.jpg`)."),
    ("| Poor | Grey boards, bare table, old television | `010-house-109-first-job.jpg` |",
     "| Poor | Seen from outside: pale grey boards, a white board fence, a low roof (none of our pictures is cited for a poor room) | `010-house-109-first-job.jpg` |"),
    ("5 GB. Still frame drops in the last quarter and in the Halloween house |",
     "5 GB. Even so, a player reports the frame rate collapsing on Industrial St (review, Apr 2023) |"),
])

# ---------------- gap 9: sound
sub("06-sound-and-music.md", [
    ("- What is missing: noise as a *tool*. Nobody can be lured with a radio, a coin or a ringing phone. Thrown loot makes no noise at all (Jul 2019).",
     "- **Noise as a tool exists, but is thin and easy to miss.** The Gamepressure guide says that with Agility 1 \"you can throw bricks to distract NPCs, and to break windows\", and that a person who hears a door or drawer runs towards the sound. Some players use door and drawer noise on purpose to draw people away (reviews, Mar 2020 and Jun 2025). Others say flatly that nobody can be distracted, mostly meaning guards (reviews, Jan 2019, Jul 2021, Jul 2024, Nov 2024, May 2025), and one late-game player saw the brick in only one place (Sep 2026).\n- What is missing: a lure that is plain to see and works on guards, such as a radio, a coin or a ringing phone. Thrown loot makes no noise at all (Jul 2019)."),
])

# ---------------- small things: controls
sub("07-controls-and-interface.md", [
    ("| Console | ~ | ~ | Official cheats |",
     "| Console | ~ | ~ | Built-in cheat codes (01, section 11) |"),
    ("- No real pause while the game world runs on in some windows; the game also takes input while it is in the background (Jul 2023).",
     "- No proper pause: a player says that after he switched to another program the game still took his typing and threw things out of the bag, which cost him progress and two save files (review, Jul 2023)."),
])

# ---------------- small things: overview, similar games, improvements
sub("00-overview.md", [
    ("Two things carried it: videos by streamers (the developers balanced the game after \"watching countless videos\", post of 7 Nov 2018) and very deep sales with new free content next to them.",
     "Two things probably carried it (guess): videos of it (the developers already balanced the launch after \"watching countless videos\", post of 7 Nov 2018, and many players later say they knew it from videos; 08, point 18) and very deep sales with new free content next to them."),
    ("| Thief Simulator 2 (4 Oct 2023, by CookieDev, not by Noble Muffins) |",
     "| Thief Simulator 2 (4 Oct 2023, by CookieDev and Ultimate Games, published by PlayWay; not by Noble Muffins) |"),
])
sub("10-similar-games.md", [
    ("| 2023, CookieDev with PlayWay |", "| 2023, CookieDev and Ultimate Games, publisher PlayWay |"),
])
sub("11-how-ours-could-be-better.md", [
    ("| Adverts for add-ons in the main menu and pop-ups in play (09-9) |",
     "| Adverts in the main menu, on quitting and as a \"game over\" screen (03, section 7; reviews, Jan 2021, Jun 2022, Jan 2026) |"),
])

# ---------------- reasons in 08 and 09 (gm check), from the reviews
after("08-what-players-liked.md", 17, "**How often.**",
      "**Why it works.** The voice that ordered every theft becomes the target (guess), and one player names the \"betrayal and the revenge between the thief and Vinny\" as what makes the storyline interesting (Jul 2022).")
sub("08-what-players-liked.md", [
    ("**Why it works.** Viewers shout advice: he is behind you, take the clock, drop it. Even a critic says it \"fits way better for watching streams\" (May 2026, 44 votes).",
     "**Why it works.** A burglary can be read from outside: danger and loot are plain to see, so watching is fun and makes people want to try it (guess).\n**In their words.** \"now that I'm old enough to have bought and played it on my own, I can say it is loads of fun\" (Nov 2025, a player who first saw it in videos as a child). A player who gave a thumbs-down says it \"fits way better for watching streams instead of playing solo\" (May 2026, 44 votes), and means it as a complaint."),
])

why = {
    8: "**Why.** The game saves only at its own moments, so every other fault, such as a stray passer-by or a car caught on a stone, costs the whole trip again (reviews, Oct 2021 and Oct 2023). One player writes that without a manual save all design faults are magnified (Dec 2021, translated from Chinese).",
    10: "**Why.** The story reaches the player only through Vinny's calls, so there is little to follow (\"it's mostly just him telling you what to do\", Feb 2026), and after some hours the calls only tell him to buy things (Feb 2024).",
    12: "**Why.** The story doubles as the lesson: each new order brings the next tool or skill, which feels like being led by the hand for hours (Nov 2019, May 2022), while what stops a player, such as how a new tool works or which laptop a job needs, is left out (Dec 2023, Jul 2025).",
    13: "**Why.** Money mainly buys tools, then a home and its furniture; once the kit is complete there is nothing left to save for (reviews, Dec 2018, Jan 2020, Apr 2022).",
    14: "**Why.** Without bought tips or a camera, the hours of a family are learnt only by standing and marking, and a resident or guard must move before the way is free. Little happens meanwhile (guess), so players call it \"a grind and a waiting game\" (Oct 2023; also Jul and Dec 2026).",
    15: "**Why.** Night should give cover, but as many people walk at 3 a.m. as at noon, so waiting for dark buys nothing, and even a player who only blocks someone's way gets the police (reviews, Nov 2018, Dec 2018, Apr 2019).",
    16: "**Why.** Every new tool takes weight from a limit that ends at 35, so a rich house means many walks to the car: \"The carrying capacity is way too low\" (Nov 2026; also Jun 2025 and Aug 2026).",
    17: "**Why.** People buy on the tag in order to play together (\"Purchased the game because it has Co-op tag on it thinking i'd be able to play it with my cousins\", Jun 2026), and alone the work grows dull (Feb 2020).",
    18: "**Why.** The tone sits in the ambient noise, which has no slider of its own, so the player can only turn the whole game down: \"I have to set it to 1% in the windows application audio settings\" (Oct 2026).",
}
for point, line in why.items():
    after("09-what-players-disliked.md", point, "**How often.**", line)
after("09-what-players-disliked.md", 19, "**What.**",
      "**How often.** Few, but loud after patch 1.7.\n**Why.** A patch lands on an old game and on running saves, and players meet new faults in things that worked before, at worst with their progress gone (reviews, Jan 2019, Apr 2023, Dec 2026).")

# ---------------- gap 9 in 09
sub("09-what-players-disliked.md", [
    ("| A way to distract, lure or silence people | Reviews of Jan 2019 and Nov 2024; Gamereactor |",
     "| A dependable way to distract, lure or silence people (a thrown brick and door noise exist, see 06, section 3) | Reviews of Jan 2019, Nov 2024 and May 2025; Gamereactor |"),
])

# ---------------- sources
sub("12-sources.md", [
    ("| The four add-ons: content, price, rating, pictures |",
     "| The four add-ons: content, price, rating, pictures. Prices of /704850/, /2518240/ and /4874500/ read again as US prices on 2026-12-25 |"),
])

# ---------------- gaps 4 and 7: picture captions, and the file name that claimed rain
OLD, NEW = "079-petrol-station-in-the-rain.jpg", "079-petrol-station-wet-ground-at-dusk.jpg"
old055 = "| The kitchen of 110 without flashlight: blue moonlight, teapot outlined in green among plates and cups. | Night without a lamp is still readable: blue base light, green outline, brown wood."
new055 = "| The kitchen of 110 at 10:31am without flashlight: an unlit room in blue base light, teapot outlined in green among plates, a glass and a box. | A room without a lamp stays readable, even when it is dim by day: blue base light, green outline, brown wood."
old079 = "| Petrol station at dusk in the rain: green and yellow roof, wet ground, orange barriers, cars. |"
new079 = "| Petrol station at 06:24pm: green and yellow roof, wet ground that mirrors the lamps, orange barriers, cars. |"
sub("images/index.md", [(old055, new055), (old079, new079), ("| " + OLD + " |", "| " + NEW + " |")])
sub("_work/keep.txt", [(old055, new055), (old079, new079), ("| petrol-station-in-the-rain |", "| petrol-station-wet-ground-at-dusk |")])
if not problems:
    os.rename(os.path.join(ROOT, "images", OLD), os.path.join(ROOT, "images", NEW))
    sub("_work/cand.json", [(f'"kept": "{OLD}"', f'"kept": "{NEW}"')])

print("problems:", len(problems))
for p in problems:
    print(" -", p)
