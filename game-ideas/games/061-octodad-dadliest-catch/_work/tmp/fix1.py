import re, sys

BASE = "D:/Omar Games/games/061-octodad-dadliest-catch/"

# share per achievement, parsed from the saved Steam page
share = {}
name = None
page = open(BASE + "_work/pages/steamcommunity-com-achievements-224480-b93e9.txt", encoding="utf-8").read()
for line in page.splitlines():
    line = line.strip()
    if line.startswith("# "):
        name = line[2:].strip().lower()
        share.setdefault(name, None)
    elif name and re.fullmatch(r"\d+(\.\d+)?%", line):
        if share[name] is None:
            share[name] = line
print("parsed shares:", sum(1 for v in share.values() if v))

R = []
def r(f, old, new):
    R.append((f, old, new))

# 00 overview
r("00-overview.md", "| Team | 9 core members, most of them unpaid and in the evenings: 2 programmers, 2 artists, 3 designers, 1 sound, 1 press and business (post-mortem part 2, Feb 2015; poster \"Year One Numbers\") |",
  "| Team | 9 core members (poster \"Year One Numbers\"): 2 programmers, 2 artists, 3 designers, 1 sound, 1 press and business. Most also had full-time or part-time jobs and the average week on the game was nearer 20 hours; wages were paid only after the launch (post-mortem part 2, Feb 2015) |")
r("00-overview.md", "PEGI 7 (second-hand, Gamepressure) |", "a PEGI mark was not confirmed by any opened page |")
r("00-overview.md", "texts in 12 to 13 languages on Steam", "texts in 12 languages on Steam")
r("00-overview.md", "all such videos together more than 200 million.\n",
  "all such videos together more than 200 million.\n\nSteam's own achievement page (read 2026-12-25) shows how far owners got: 40.7% have the achievement given after the shark tank (chapter 9 of 11), 36.5% the one for finishing the story, and 49.3% the one for playing with a gamepad.\n")

# 01 gameplay
r("01-gameplay.md", "There is no sign for \"you will be seen if you take one more step\".", "There is no sign that warns one step ahead.")
r("01-gameplay.md", "In the first game a fast whirl of both legs could make him fly (\"octocopter\"); the makers took that out of the story mode (makers' blog, 17 Oct 2012).",
  "In the first game the \"Octocopter\" sometimes made him fly; the makers called that a bug and axed it, \"at least in story mode\" (makers' blog, 17 Oct 2012).")
r("01-gameplay.md", "One player calls it best with four people; others report that nobody can settle into a routine.", "One player calls four people in this mode the best way to play (Steam review).")
r("01-gameplay.md", "| Reception hall: round tables, chairs, a red party button, a pink cake with a tie under it.", "| Reception hall: round tables, chairs, a red button that starts a dance party (`107-party-button-light-show.jpg`), a pink cake with a tie under it.")
r("01-gameplay.md", "| 6 to 8 | \"Find and wear your tux.\" Behind it lies a key. \"Unlock the hall door.\" (`008-carrying-the-hall-key.jpg`) | carrying while walking |",
  "| 6 to 8 | The tux waits behind a side door; behind it lies a key that opens the next door (walkthrough) | carrying while walking |")
r("01-gameplay.md", "(`009-presents-against-stained-glass.jpg`) | throwing, wearing |", "(`009-presents-against-stained-glass.jpg`, `104-church-window-with-bow-tie.jpg`) | throwing, wearing |")

# 02 content
r("02-content.md", "praised once as a moving picture of the family behind glass, blamed often as \"press X or A to win\".",
  "praised once as a moving picture of the family behind glass; others dislike the single button: one complains of \"an entire level dedicated to slowly pushing\" one button \"repeatedly to escape a shark\" (Steam, Feb 2014).")
r("02-content.md", "\"romance boring, medical buggy\"", "\"the romance one is so boring and the medical one is so buggy\"")
r("02-content.md", "Players need about 20 minutes to half an hour for each.", "Two Steam reviews put both together at about an hour or less.")
r("02-content.md", "`079-pillow-feathers-in-the-hospital.jpg`)", "`079-pillow-feathers-in-the-hospital.jpg`, `108-medical-mess-robot-operation.jpg`)")
r("02-content.md", "It has its own music (1:54) and three ties. Only reachable in the story mode; since Oct 2014 the Free Play menu gives a hint. A picture of it was not found.",
  "It has its own music (1:54) and three ties: Zebra Stripes, El Tigre and Pie Tie (`101-menu-ties-list.jpg`). A screenshot shows black shapes against bright blue water, a hanging ladder like a spine, an arrow marked EXIT! and white whales behind (`100-secret-level-ladder-and-exit.jpg`). Only reachable in the story mode; since Oct 2014 the Free Play menu gives a hint.")
r("02-content.md", "| Secret level | 3 ties | names not found |", "| Secret level | Zebra Stripes, El Tigre, Pie Tie | names from the game's tie list (`101-menu-ties-list.jpg`) |")
r("02-content.md", "Free Play appears in the main menu after the story (trophy guide) |",
  "Free Play appears in the main menu after the story (trophy guide). A tie list and a Stats screen are known from pictures (`101-menu-ties-list.jpg`, `102-menu-stats.jpg`); which menu opens them was not found |")

# 03 progression
r("03-progression-and-economy.md", "(own count, agrees with the total named in a TrueAchievements guide seen in a search summary)", "(own count; the game's tie list shows the same 39, `101-menu-ties-list.jpg`)")
r("03-progression-and-economy.md", "Since Oct 2014 holding the right arrow for ten seconds in this menu opens everything (patch 1.2.12729)",
  "Since Oct 2014 holding the right arrow for ten seconds in this menu unlocks all levels (given by the makers as a cure after a fault had wiped some players' unlocks)")
r("03-progression-and-economy.md", "Reported times: 6 to 10 hours for everything (Steam reviews)", "Reported times: 6 to 12 hours for everything (Steam reviews)")
r("03-progression-and-economy.md", "**Sales at events.**", "**Discounts.**")
r("03-progression-and-economy.md", "\n## 5. Grind\n",
  "\n**How far owners got** (Steam's achievement page, read 2026-12-25): 40.7% passed the shark tank of chapter 9, 36.5% finished the story, so about nine in ten of those who got that far also saw the end (our arithmetic).\n\n## 5. Grind\n")

# 04 art
r("04-art-and-look.md", "(`080-shorts-title-card.jpg`, `095-2d-family-with-tablet.jpg`)", "(`080-shorts-title-card.jpg`)")
r("04-art-and-look.md", "\"all characters have the same faces\" (Steam, Russian)", "\"all characters have the same faces\" (Steam, translated from Russian)")
r("04-art-and-look.md", "`014-walking-off-with-the-newspaper.jpg`", "`012-tired-octodad-in-the-kitchen.jpg`")
r("04-art-and-look.md", "| danger, but not ugly | `073-running-over-burning-tables.jpg`, `075-rafters-over-the-fire.jpg` |\n",
  "| danger, but not ugly | `073-running-over-burning-tables.jpg`, `075-rafters-over-the-fire.jpg` |\n| Secret level | one bright blue | black silhouettes, white whales | a flat shadow play | `100-secret-level-ladder-and-exit.jpg` |\n")
r("04-art-and-look.md", "- **Same room, new light.**", "- **One button changes the light.** The red button in the reception hall starts a dance party: the hall goes dark, green and red spots lie on the floor (`107-party-button-light-show.jpg`).\n- **Same room, new light.**")
r("04-art-and-look.md", "Octopus shapes hide everywhere (church windows, water slide, the figure in the kelp hall)", "Octopus shapes hide everywhere (church windows, `104-church-window-with-bow-tie.jpg`; water slide; the figure in the kelp hall)")
r("04-art-and-look.md", "\"colours a bit washed, textures lifeless\" on sharp screens (TouchTapPlay)", "on the iPad's sharp screen \"Colors are a bit washed, textures are lifeless\" (TouchTapPlay)")

# 05 story
r("05-story-and-characters.md", "only Stacy is worried.", "only Stacy is worried (`105-stacy-at-the-shark-tank.jpg`).")
r("05-story-and-characters.md", "Octodad hugs him instead of taking revenge.", "Octodad hugs him instead of taking revenge (`106-family-in-wrecked-cafeteria.jpg`).")

# 06 sound
r("06-sound-and-music.md", "German players call it an earworm.", "A German player calls it an earworm.")

# 07 controls
r("07-controls-and-interface.md", "| Mac trackpad, several fingers | supported | one player loved it on a MacBook, two had trouble, one of them because left and right were mixed up |",
  "| Mac trackpad, several fingers | supported | one player found a MacBook Pro trackpad the most enjoyable way of all; two others advise against a Mac laptop without a mouse |")
r("07-controls-and-interface.md", "| Speedrun clock | optional since Oct 2014 | time of the story | not found |",
  "| Speedrun clock | top left, optional since Oct 2014 | two clocks, orange and blue (our guess: whole story and current level) | `103-speedrun-clocks.jpg` |")
r("07-controls-and-interface.md", "| reward | `017-tie-found-pose.jpg` |", "| reward | `017-tie-found-pose.jpg`; an important item is held up the same way (`109-mango-soda-reward-screen.jpg`) |")
r("07-controls-and-interface.md", "- **Settings known from patch notes and press kit:**",
  "- **Tie list and Stats** (which menu opens them was not found): a panel on the right with a Back button. The tie list shows the chosen tie large (`101-menu-ties-list.jpg`); Stats counts ties, time with arms and with legs, steps, objects grabbed, times caught and tasks (`102-menu-stats.jpg`).\n- **Settings known from patch notes and press kit:**")

# 08 liked
r("08-what-players-liked.md", "free of stress or \"not a rage game\"", "free of stress or never a rage game")

# 09 disliked
r("09-what-players-disliked.md", "should say \"I am getting better\" (own proposal).", "should say they are getting better (own proposal).")
r("09-what-players-disliked.md", "- **Quote:** a Russian player calls it the level where you press one button to win (translated, 5). Others see",
  "- **Quote:** \"an entire level dedicated to slowly pushing\" one button (Steam, 1); a Russian player calls it one-button swimming (translated, 29). Others see")
r("09-what-players-disliked.md", "- **What exactly:** the only villain is an exaggerated Japanese cook, while every other character is white (7); the church window shows a sea monster, which hurt a believer; some feel that disabled people are laughed at; others find the story childish.",
  "- **What exactly:** one review calls the chef \"a pretty terrible caricature of a Japanese chef\" in a cast that is otherwise white and finds the game racist (7); the church window shows a sea monster, which hurt a believer; one player passes on a bystander's view that the game makes fun of paraplegics (bit-tech says it could be read so, but praises how the game carries it off); others find the story childish.")
r("09-what-players-disliked.md", "40 percent of PC players had a pad, so 60 percent had none (makers' figure for the first year).",
  "40 percent of PC players had a pad, so 60 percent had none (makers' figure for the first year; Steam's page shows 49.3% with the gamepad achievement on 2026-12-25).")
r("09-what-players-disliked.md", "Only 37 percent of the players had finished the story after the first year (makers' poster).",
  "Only 37 percent of the players had finished the story after the first year (makers' poster); Steam's page shows 36.5% on 2026-12-25, and 40.7% got past the shark tank.")

# 10 similar
r("10-similar-games.md", "the more it sells (1, 7).", "the more it sells (1, 7; our judgement).")
r("10-similar-games.md", "the better the marks (Octodad, 6, 12).", "the better the marks (Octodad, 6, 12; our judgement).")
r("10-similar-games.md", "Pictures 096 to 100 show it.", "Pictures 096 to 099 show it.")

# 11 ideas
r("11-how-ours-could-be-better.md", "Target: 16 of them say \"my fault, not the game's\".", "Target: 16 of them say that the mistake was their own, not the game's.")
r("11-how-ours-could-be-better.md", "a bystander shows it (\"I always hold it up to my neck first\").", "a bystander shows it, remarking that she always holds it up to her neck first.")
r("11-how-ours-could-be-better.md", "One rule per scene: \"statues\" (freeze when they look), \"shop dummy\" (stand in a pose), \"follow the guide\" (walk like the group).",
  "One rule per scene: *statues* (freeze when they look), *shop dummy* (stand in a pose), *follow the guide* (walk like the group).")
r("11-how-ours-could-be-better.md", "say \"Hm?\" and send", "give a short hm and send")
r("11-how-ours-could-be-better.md", "answers \"no friend beside them\" in 09.", "answers 09, part Why people stopped playing, point 5.")
r("11-how-ours-could-be-better.md", "\"Change after each order\" is one of three rules. Voice signs (\"lift!\", \"stop!\") replace a chat.", "*Change after each order* is one of three rules. Voice signs (*lift*, *stop*) replace a chat.")
r("11-how-ours-could-be-better.md", "On the other side a \"proud\" setting for experts in which every broken plate counts: one player asked for exactly that.",
  "On the other side a harder setting for experts in which every broken plate counts (our proposal; one player wished for a harder ending).")
r("11-how-ours-could-be-better.md", "Octodad's phone version kept the split \"left half, left leg\" and was called less precise", "Octodad's phone version kept the split of left screen half for the left leg and was called less precise")
r("11-how-ours-could-be-better.md", "That solves \"bring enough controllers\".", "That spares buying extra controllers.")
r("11-how-ours-could-be-better.md", "also \"watch and help\": a guest may throw a cushion into the scene.", "also *watch and help*: a guest may throw a cushion into the scene.")
r("11-how-ours-could-be-better.md", "### 1. \"It is meant to be like that!\"", "### 1. It is meant to be like that!")
r("11-how-ours-could-be-better.md", "a small wish of his limb: \"the left foot wants to touch something cold\", \"the right hand wants to wave to everybody\".",
  "a small wish of his limb: *the left foot wants to touch something cold*, *the right hand wants to wave to everybody*.")
r("11-how-ours-could-be-better.md", "the opponent looks for \"the one who walks strangely\", and everybody does.", "the opponent looks for the one who walks strangely, and everybody does.")
r("11-how-ours-could-be-better.md", "and nothing is ever \"lost\".", "and nothing is ever lost.")
r("11-how-ours-could-be-better.md", "Every face is its own: a player noticed that all people had the same face.", "Every face is its own: a player noticed that all but the cook and the father share one face.")

# 12 sources
r("12-sources.md", "| \"4 to 5 months\" |", "| 4 to 5 months |")
r("12-sources.md", "| venturebeat.com, steamcommunity.com (single guides and threads) | asked us to pause | see the state below |",
  "| venturebeat.com, steamcommunity.com (single guides and threads) | asked us to pause each time they were tried | the VentureBeat review and Steam guides on ties and achievements, which may name the ties of the two Shorts |")
r("12-sources.md", "| https://store.steampowered.com/app/296170/ |",
  "| https://steamcommunity.com/achievements/224480 | share of players who have each achievement (read 2026-12-25) |\n| https://steamcommunity.com/app/224480/screenshots/ and the single screenshot pages `https://steamcommunity.com/sharedfiles/filedetails/?id=` (named per picture in `images/index.md`) | players' screenshots: menus, the secret level, the Shorts, late scenes |\n| https://store.steampowered.com/app/296170/ |")
r("12-sources.md", "| Back pay after release | 550,000 dollars (article), 530,000 dollars (poster) | both named |\n",
  "| Back pay after release | 550,000 dollars (article), 530,000 dollars (poster) | both named |\n| Owners who finished the story | 37% (makers' poster, Jan 2015), 36.5% (Steam achievement page, Dec 2026) | both named with their date |\n| Players with a gamepad | 40% of PC players (poster), 49.3% with the gamepad achievement (Steam) | both named |\n")

# apply
texts = {}
def load(f):
    if f not in texts:
        texts[f] = open(BASE + f, encoding="utf-8", newline="").read()
    return texts[f]

bad = []
for f, old, new in R:
    t = load(f)
    nl = "\r\n" if "\r\n" in t else "\n"
    o = old.replace("\n", nl)
    n = new.replace("\n", nl)
    c = t.count(o)
    if c != 1:
        bad.append((f, c, old[:90]))
        continue
    texts[f] = t.replace(o, n)

# achievements table: add the Steam share column
t = load("02-content.md")
nl = "\r\n" if "\r\n" in t else "\n"
lines = t.split(nl)
start = lines.index("| Name | What to do | Chapter | Points |")
lines[start] = "| Name | What to do | Chapter | Points | Steam share |"
lines[start + 1] = "|---|---|---|---|---|"
i = start + 2
missing = []
while i < len(lines) and lines[i].startswith("|"):
    nm = lines[i].split("|")[1].strip().lower()
    if nm not in share:
        missing.append(nm)
        v = "-"
    else:
        v = share[nm] or "-"
    lines[i] = lines[i].rstrip() + " " + v + " |"
    i += 1
print("table rows:", i - start - 2, "names not on the page:", missing)
t = nl.join(lines)
old = "Points are those of the Xbox version (29 achievements, 1,000 points together)."
assert t.count(old) == 1
t = t.replace(old, old + " Steam share is the part of players who have the achievement, from Steam's page read on 2026-12-25; a dash means the page shows no figure.")
texts["02-content.md"] = t

for f, t in texts.items():
    open(BASE + f, "w", encoding="utf-8", newline="").write(t)
print("files written:", len(texts), "replacements:", len(R), "failed:", len(bad))
for b in bad:
    print("FAILED", b)
