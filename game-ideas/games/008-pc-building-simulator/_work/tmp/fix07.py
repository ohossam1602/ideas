import sys
sys.stdout.reconfigure(encoding='utf-8')
base = r'D:\Omar Games\games\008-pc-building-simulator'
p = base + r'\07-controls-and-interface.md'
s = open(p, encoding='utf-8').read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, (n, old[:90])
    s = s.replace(old, new)


menus = """### The menus

**Main menu** (`001-main-menu-early-access.jpg`, version 0.7.6, spring 2018): the logo with a fan top left; Career (large, with "New Game" under it), How to Build a PC and Free Build; two small square buttons bottom left, gears (options) and a door with an arrow (leave); the version number bottom right; behind the words a finished red and black PC on the desk with monitor, keyboard and mouse. Later changes (Steam news): links to social sites and to the latest news (2018-09-06), a working PC instead of the still picture behind the menu (2018-10-04), a Continue entry (named on 2018-12-12), Hard Mode reached from here (1.0).

**Pause menu** (Esc): no picture of it was found among those collected. The patch notes give these contents:

| Where | What the Esc menu offers | Since |
|---|---|---|
| Free Build | "Freebuild Options": the tool upgrades as switches, and a reset of the Free Build save | 2018-04-12 |
| Career | switches for each bought tool upgrade ("Tool Upgrade Options") | 2018-06-28 |
| Esports Expansion | the same tool switches | 2020-08-13 |
| Esports and IT Expansions | the difficulty settings, to be changed at any time; for IT also extra tutorials for newcomers | 2021-10-28 |

**Options screen** (the gears):

| Part | Contents | Source |
|---|---|---|
| Input and gameplay | sliders Look Sensitivity, Gamepad Cursor Sensitivity, Zoom Sensitivity; tick boxes Enable Razer Chroma, Invert Y axis, Show tool tips, Edge scrolling (the camera moves when the pointer touches the screen edge); button Key Bindings, which opens the table of `093-key-bindings-keyboard-and-gamepad.jpg`; an option to hide the IT tablet (since 2021-10-28) | `101-options-game-and-input-settings.jpg`; Steam news |
| Video | resolution and refresh rate; a picture quality setting from low to high (one player sees no difference between the two ends, N518); PCGamingWiki names a cap of 200 pictures a second and shows this panel only as a small strip, so the full list was not found | Steam news 2018-04-05; N247, N518; PCGamingWiki |
| Audio | volume sliders (they did not work until 2018-10-18); which sliders there are was not found; the loud start sound of a PC has none of its own | Steam news; N320, N358, N699, N869 |
| Credits | a button since 1.3 | Steam news 2019-06-26 |

Other menus are part of the game's own screens: the mode bar at the bench (section 3), the inventory, the in-game PC (section 5) and the choice of workshop (`02-content.md`, section 1).
"""
rep("Settings seen in a picture of the menu: look sensitivity, gamepad pointer speed, zoom sensitivity, invert Y, show tool tips, edge scrolling (camera moves when the pointer touches the screen edge), Razer Chroma lights on or off, key bindings.\n", menus)

rep("| Esports: phone | lower right | time, chat with red number, likes | `059-esports-first-room.jpg` |",
    "| Esports: phone | lower right | time, chat with red number, likes; in the chat the only answers are seven emoji buttons (effect not found) | `059-esports-first-room.jpg`, `066-chat-with-a-player-emoji-answers.jpg` |")
rep("| **E-mail** | coloured edge for open jobs, icons for story, random job and message; labour, budget, stars and level at a glance;",
    "| **E-mail** | coloured edge for open jobs, an icon per mail (wrench or fan on jobs, a person on other letters; what wrench and fan stand for was not found); labour, budget, stars and level at a glance;")
rep("| Difficulty switches | Esports: timer, hidden goals visible (29 October 2020); pause menu: difficulty and tutorials (28 October 2021) | came late: two years and more after the start |",
    "| Difficulty switches | Esports: timer, hidden goals visible (29 October 2020); pause menu: difficulty and tutorials (28 October 2021). Hidden goals are extra wishes outside the task list, such as a certain desktop picture, paid with money and experience (TV Tropes) | came late: two years and more after the start |")

open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s.split()))
