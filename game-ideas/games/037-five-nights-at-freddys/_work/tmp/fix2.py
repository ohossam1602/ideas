import io, sys
sys.stdout.reconfigure(encoding="utf-8")
BASE = "D:/Omar Games/games/037-five-nights-at-freddys/"
E = []
def e(f, old, new):
    E.append((f, old, new))

f = "02-content.md"
e(f, "| Demo (PC, older) | - | Nights 1 and 2 only", "| Demo (PC, older) | - | Nights 1 and 2 only")
e(f, "Set Freddy, Bonnie, Chica and Foxy from 0 to 20 each (`005-customize-night-menu.jpg`)", "Set Freddy, Bonnie, Chica and Foxy from 0 to 20 each (`060-custom-night-menu-pc.jpg`; phone: `005-customize-night-menu.jpg`)")
e(f, "First look of each night: who is missing? In late nights only: is Freddy still there? |", "First look of each night: who is missing? In late nights only: is Freddy still there? (`066-freddy-alone-on-stage.jpg`) |")
e(f, 'Tall purple curtain with stars, sign "SORRY! OUT OF ORDER" | Foxy only | A gauge: how far the curtain is open shows how close the attack is |', 'Tall purple curtain with stars, sign "SORRY! OUT OF ORDER" (closed `062`, peeping `027`, stepping out `063`, gone `064`) | Foxy only | A gauge: how far the curtain is open shows how close the attack is |')
e(f, "| 4A | East Hall | Posters and drawings that change (TV Tropes); no picture found |", "| 4A | East Hall | Lit hall with stars; posters and drawings that change (TV Tropes; `067-east-hall-with-eyes.jpg`) |")
e(f, "| 4B | East Hall Corner | Rules poster, silver stars |", "| 4B | East Hall Corner | Rules poster, silver stars (`068-freddy-eyes-in-east-corner.jpg`) |")
e(f, "| Chica, hen with bib and cupcake | right | night 1, 3 AM | Betrays herself by kitchen noise | not found as a clean picture |", "| Chica, hen with bib and cupcake | right | night 1, 3 AM | Betrays herself by kitchen noise | `073-chica-attack.jpg` |")
e(f, "`055-freddy-attack-blue-eyes.jpg`, `049-freddy-attack-red-eyes.jpg`", "`069-freddy-attack-in-office.jpg`, `071-freddy-blackout-attack-frame.jpg`, `049-freddy-attack-red-eyes.jpg`")
e(f, "| Poster of Freddy tearing off his own head | 2B | Only a picture |", "| Poster of Freddy tearing off his own head | 2B | Only a picture (`072-poster-freddy-tearing-head.jpg`) |")
e(f, '| "IT\'S ME" | 4A walls, Pirate Cove sign | Words; never explained here |', '| "IT\'S ME" | 4A walls, Pirate Cove sign | Words; never explained here (`065-its-me-sign.jpg`) |')
e(f, '| Pay check | after night 5 | $120, "Good job, sport!" (TV Tropes) |', '| Pay check | after night 5 | "Good job, sport! (see you next week)", $120.00 to Mike Schmidt from Fazbear Entertainment, dated 11-12-xx (`074-pay-check-after-night-five.jpg`) |')

f = "01-gameplay.md"
e(f, "gone (`027-pirate-cove-foxy-peeking.jpg`).", "gone (`062-pirate-cove-closed.jpg`, `027`, `063-pirate-cove-foxy-stepping-out.jpg`, `064-pirate-cove-empty.jpg`).")
e(f, "2. Freddy's face lights up in the left door, blinking to a tinny music box version of the Toreador song, for up to 20 seconds.\n3. Full black: complete silence in the research notes, soft steps coming nearer in TV Tropes. Then the scream.", "2. Freddy's face lights up in the left door, blinking to a tinny music box version of the Toreador song, for up to 20 seconds (`070-blackout-face-in-door.jpg`).\n3. Full black: complete silence in the research notes, soft steps coming nearer in TV Tropes. Then the scream (`071-freddy-blackout-attack-frame.jpg`).")

f = "04-art-and-look.md"
e(f, "`049-freddy-attack-red-eyes.jpg`, `055-freddy-attack-blue-eyes.jpg`; very likely the blackout attack: guess", "`049-freddy-attack-red-eyes.jpg`, `071-freddy-blackout-attack-frame.jpg`; very likely the blackout attack: guess")
e(f, "- **Power failure turns warm into blue.** The same room, lamp dead, only faint blue edges, interface gone (`021-blackout-office.jpg`).", "- **Power failure turns warm into blue.** The same room, lamp dead, only faint blue edges, interface gone (`021-blackout-office.jpg`); then one lit face appears in the left door (`070-blackout-face-in-door.jpg`).")
e(f, "- **Signal colours are kept for controls:** red and green door buttons, white light button, green-yellow-red bars, green-yellow for the chosen camera. Nothing in the room competes with them.", "- **Signal colours are kept for controls:** red and green door buttons, white light button, green-yellow-red bars, green-yellow for the chosen camera (`061-right-door-shut-light-on.jpg`). Nothing in the room competes with them.")
e(f, "| Pirate Cove | A wall of purple cloth, one dark slit, a crooked sign | `027-pirate-cove-foxy-peeking.jpg` |", "| Pirate Cove | A wall of purple cloth, one dark slit, a crooked sign | `062-pirate-cove-closed.jpg`, `027-pirate-cove-foxy-peeking.jpg` |\n| East hall | Plain corridor under one bright lamp, stars and cables | `067-east-hall-with-eyes.jpg` |")
e(f, "- **Eyes turned on you.** In a rare backstage picture", "- **Eyes alone.** A whole robot can be two white points in the dark (`067-east-hall-with-eyes.jpg`, `068-freddy-eyes-in-east-corner.jpg`).\n- **Eyes turned on you.** In a rare backstage picture")

f = "05-story-and-characters.md"
e(f, "He avoids being seen: on camera there are only two points of light in the dark.", "He avoids being seen: on camera there are only two points of light in the dark (`068-freddy-eyes-in-east-corner.jpg`).")

f = "07-controls-and-interface.md"
e(f, "a scale \"[0-2]easy [3-6]med [7-12]hard [13-20]extreme\", Ready (`005-customize-night-menu.jpg`)", "a scale \"[0-2]easy [3-6]med [7-12]hard [13-20]extreme\", Ready (`060-custom-night-menu-pc.jpg` on PC, `005-customize-night-menu.jpg` on phones)")
e(f, "| Usage | under it | One to four bars: green, green, yellow, red |", "| Usage | under it | One to four bars: green, green, yellow, red (`061-right-door-shut-light-on.jpg`) |")

f = "12-sources.md"
e(f, "| https://steamcommunity.com/app/319510/guides/?browsefilter=toprated | Only the list of guides |", "| https://steamcommunity.com/app/319510/guides/?browsefilter=toprated | Only the list of guides |\n| https://steamcommunity.com/sharedfiles/filedetails/?id=1438217374 | 15 screenshots: cove stages, attacks, blackout, pay check, hidden posters |")
e(f, "| steamcommunity.com guides | long pause asked | Guide pictures |\n", "")
e(f, "- Clean pictures of the closed Pirate Cove, the East Hall (4A), Foxy running, the pay check, the 6 AM screen.", "- Pictures of Foxy running down the hall and of the 6 AM screen.")

f = "images/index.md"
e(f, "Camera 4A East Hall, night 7: a lit hall with a lamp at the top, stars and posters; a red circle drawn by the guide's author marks two tiny eyes in the dark", "Camera 4A East Hall, night 7: a hall under a bright lamp with stars and cables; a red circle drawn by the guide's author marks two tiny eyes in the dark")

ok = True
texts = {}
for fn, old, new in E:
    t = texts.get(fn)
    if t is None:
        t = io.open(BASE + fn, encoding="utf-8", newline="").read()
    n = t.count(old)
    if n != 1:
        ok = False
        print("FAIL", fn, n, old[:100])
        texts[fn] = t
        continue
    texts[fn] = t.replace(old, new)
for fn, t in texts.items():
    io.open(BASE + fn, "w", encoding="utf-8", newline="").write(t)
print("done", len(E), "edits, all ok" if ok else "SOME FAILED")
