import io, os, sys

G = r"D:\Omar Games\games\037-five-nights-at-freddys"
E = {}


def rep(f, old, new):
    E.setdefault(f, []).append((old, new))


# --- gap 1: picture 049 out
rep("02-content.md", ", `049-freddy-attack-red-eyes.jpg`", "")
rep("04-art-and-look.md", "; in one attack frame red shining eyes (`049-freddy-attack-red-eyes.jpg`)", "")
rep("04-art-and-look.md", "as a Steam guide says his eyes light up only then; `049-freddy-attack-red-eyes.jpg`, with lit red eyes, is very likely the same: guess).",
    "as a Steam guide says his eyes light up only then).")

# --- gap 2: warning screen
rep("01-gameplay.md", "| 0:00 | Title screen: grey static, half a bear face that twitches. Two words: New Game, Continue |",
    "| 0:00 | A warning screen as the game starts (review P78: \"There's a warning at the start of this game.\"; its exact words: not found). Then the title screen: grey static, half a bear face that twitches. Two words: New Game, Continue |")
rep("02-content.md", "| Newspaper | New Game |",
    "| Warning | as the game starts, before anything else is done | A warning screen: \"There's a warning at the start of this game. Take it seriously.\" (review P78). Its exact words: not found (saved wiki and press pages, Wikiquote, three web searches) |\n| Newspaper | New Game |")
rep("07-controls-and-interface.md", "| Light flashes | no switch; several players warn people with epilepsy (P390, P481) |",
    "| Light flashes | no switch; the game itself shows a warning as it starts (P78; wording not found); several players warn people with epilepsy (P390, P481) |")

# --- gap 3: window mode
rep("07-controls-and-interface.md", "5. **Fixed 1280x720**, forced full screen, cut-off or stretched picture on some machines (N916, P221, P243).",
    "5. **Fixed 1280x720** and no window setting in the game. Alt+Enter or the start option /NOF give a window (PCGamingWiki), but pulling that window larger leaves the picture small (N458). The picture is cut off or stretched on some machines (N916, P221, P243).")
rep("09-what-players-disliked.md", "no brightness, no window option, no subtitles on PC",
    "no brightness, no window setting in the game (only Alt+Enter or the start option /NOF), no subtitles on PC")

# --- gap 4: magazine composites 052-054 replaced by game pictures
rep("04-art-and-look.md", "| `052-bonnie-whole-figure.jpg`, `043-show-stage-brightened.jpg` |",
    "| `042-band-in-stage-light.jpg`, `043-show-stage-brightened.jpg` |")
rep("04-art-and-look.md", "Bonnie's arms reach twice as wide as his head; his ears add 60% of its height (measured by eye) | `042-band-in-stage-light.jpg`, `052-bonnie-whole-figure.jpg` |",
    "Bonnie's ears add about three quarters of his head's height (measured by eye) | `042-band-in-stage-light.jpg` |")
rep("04-art-and-look.md", "| `052-bonnie-whole-figure.jpg`, `053-chica-with-cupcake.jpg`, `054-foxy-whole-figure.jpg`, `041-key-art-freddy.jpg` |",
    "| `042-band-in-stage-light.jpg`, `043-show-stage-brightened.jpg` (cupcake), `063-pirate-cove-foxy-stepping-out.jpg` (hook), `017-foxy-attack-clean-picture.jpg` (eye patch, torn shell), `041-key-art-freddy.jpg` |")
rep("04-art-and-look.md", "Torn shell with holes, bare metal hand and shins, hook for a right hand, sharp teeth, some of gold, yellow eyes, eye patch up or down (`054-foxy-whole-figure.jpg`, `017-foxy-attack-clean-picture.jpg`) |",
    "Torn chest, arms and shoulders that show the skeleton, bare metal left hand, bare upper thighs, hook for a right hand (`063-pirate-cove-foxy-stepping-out.jpg`), sharp teeth, some of gold, yellow eyes, eye patch above or over the left eye (Pocket Tactics; flipped up in `017-foxy-attack-clean-picture.jpg`) |")
rep("05-story-and-characters.md", "- **Looks:** blue-violet, red bow tie, guitar, eyes set too deep (`052-bonnie-whole-figure.jpg`).",
    "- **Looks:** blue-violet, red bow tie, guitar (`042-band-in-stage-light.jpg`), eyes set too deep (`046-bonnie-attack-sharp.jpg`).")
rep("05-story-and-characters.md", "- **Looks:** yellow, big bib \"LET'S EAT!!!\", cupcake with eyes, beak that hangs open with teeth inside (`053-chica-with-cupcake.jpg`).",
    "- **Looks:** yellow, big bib \"LET'S EAT!!!\" (`042-band-in-stage-light.jpg`), a cupcake she carries (`043-show-stage-brightened.jpg`), beak that hangs open with teeth inside (`073-chica-attack.jpg`).")
rep("05-story-and-characters.md", "- **Looks:** red, torn, half skeleton, eye patch, hook for a right hand (`054-foxy-whole-figure.jpg`).",
    "- **Looks:** red, torn, half skeleton, eye patch (`017-foxy-attack-clean-picture.jpg`), hook for a right hand (`063-pirate-cove-foxy-stepping-out.jpg`).")
rep("12-sources.md", "| Three large pictures of whole figures; Foxy's hook and gold teeth |",
    "| Foxy's hook, gold teeth, eye patch and torn places. Its figure pictures are magazine composites and are not kept |")

# --- gap 5
rep("03-progression-and-economy.md", "(N514, N809)", "(N809)")

# --- gap 6
rep("02-content.md", "| Removed photos | Early versions | Hidden real photos of robots from the pizza chain ShowBiz; the maker took them out when players recognised them (Screen Rant) |",
    "| Removed photos | the source names no game or version | The maker says he took out hidden pictures when players traced them to the pizza chain ShowBiz (Screen Rant, which speaks of the series as a whole) |")

# --- 6 AM screen
rep("02-content.md", "| 6 AM | win | 5 rolls over to 6, bell, cheer (`009-morning-fade-over-foxy.jpg` shows the moment before) |",
    "| 6 AM | win | The screen turns black and in the middle 5 AM rolls over to 6 AM; bell, cheer (`009-morning-fade-over-foxy.jpg` shows the moment before, `075-six-am-screen.jpg` the screen itself) |")
rep("01-gameplay.md", "| 9:15 | 6 AM. Bell, cheering children, relief.",
    "| 9:15 | 6 AM. A black screen with the big \"6 AM\" (`075-six-am-screen.jpg`), bell, cheering children, relief.")
rep("12-sources.md", "- Pictures of Foxy running down the hall and of the 6 AM screen.",
    "- A picture of Foxy running down the hall.\n- The exact words of the warning screen at the start of the game (not in any saved wiki or press page, not on Wikiquote, not found by three web searches).")

# --- small things
rep("01-gameplay.md", "- **By labels.** DOOR, LIGHT, MUTE CALL, CAM 1A. No other text.",
    "- **By labels.** DOOR, LIGHT, MUTE CALL and the camera boxes (CAM 1A and so on), and on screen the hour, the night, \"Power left\", \"Usage\" and the room name (`063-pirate-cove-foxy-stepping-out.jpg`). No written help explains them.")
rep("01-gameplay.md", "What it does **not** teach: what a usage bar costs, that any camera holds Foxy, that Freddy's rule flips at 4B, what killed you when Freddy did. ",
    "What it does **not** teach: what a usage bar costs, that Freddy's rule flips at 4B, what killed you when Freddy did. About Foxy it only hints: right after naming the curtain, the night 2 call says he \"becomes more active if the cameras remain off for long periods of time\" (Genius transcript), but not that any camera will hold him. ")
rep("01-gameplay.md", "| 3 | Freddy leaves the stage; robot voices at the corners; Chica strong | Middle |",
    "| 3 | Freddy leaves the stage; robot voices at the corners (research notes; a Steam guide says from night 4); Chica strong | Middle |")
rep("02-content.md", "| Freddy walks; robot voices |", "| Freddy walks; robot voices (research notes; a Steam guide says from night 4) |")
rep("06-sound-and-music.md", "| Robot voices, broken speech | At both corners, from night 3 | Mood |",
    "| Robot voices, broken speech | Bonnie or Chica twitching at a corner (2B, 4B): from night 3 (research notes), from night 4 (Steam guide) | Mood; by the guide also a warning that one of them is near |")
rep("06-sound-and-music.md", "| Complete silence | Between the tune and the scream |",
    "| Silence (complete by the research notes; TV Tropes hears footsteps coming nearer) | Between the tune and the scream |")
rep("06-sound-and-music.md", "- PC: English only, no subtitles. Phones and consoles: subtitles in eleven languages.",
    "- PC: English only, no subtitles. Phones: subtitles in eleven languages (Google Play, App Store). Consoles: the Xbox store lists eleven supported languages; Nintendo names only English for the Switch; PlayStation: not found.")
rep("00-overview.md", "Phone and console versions: English voice, subtitles in 11 languages (Google Play, Xbox) |",
    "Phones: English voice, subtitles in 11 languages (Google Play, App Store). Consoles: the Xbox store lists 11 supported languages; Nintendo lists only British and American English for the Switch; PlayStation: not found |")
rep("07-controls-and-interface.md", "| Subtitles | none | 11 languages |",
    "| Subtitles | none | phones: 11 languages; Xbox: 11 supported languages listed; Switch (Nintendo lists only English) and PlayStation: none found |")
rep("02-content.md", "| Night card | every night | \"12:00 AM 1st Night\" |",
    "| Night card | every night | \"12:00 AM\" and the number of the night; on night 1 \"12:00 AM 1st Night\" (`004-title-card-first-night.jpg`) |")
rep("04-art-and-look.md", "an orange lamp `#E07020` and red-lit walls", "an orange lamp `#E07020` *(guess)* and red-lit walls")
rep("images/index.md", "(2000 pixels wide, from an article; probably cleaned and enlarged there: guess)",
    "(1920 pixels wide, from an article; probably cleaned and enlarged there: guess)")

# --- sources: the one new page
rep("12-sources.md", "| https://genius.com/Phone-guy-five-nights-at-freddys-1-phone-calls-annotated | Text of the five calls |",
    "| https://genius.com/Phone-guy-five-nights-at-freddys-1-phone-calls-annotated | Text of the five calls |\n| https://en.wikiquote.org/wiki/Five_Nights_at_Freddy%27s | Read for the wording of the warning screen: not there |")

bad = 0
new_texts = {}
for f, pairs in E.items():
    p = os.path.join(G, *f.split("/"))
    t = io.open(p, encoding="utf-8", newline="").read()
    crlf = "\r\n" in t
    for old, new in pairs:
        if crlf:
            old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
        n = t.count(old)
        if n != 1:
            print("PROBLEM", f, n, old[:90])
            bad += 1
            continue
        t = t.replace(old, new)
    new_texts[p] = t
if bad:
    print(bad, "problems, nothing written")
    sys.exit(1)
for p, t in new_texts.items():
    io.open(p, "w", encoding="utf-8", newline="").write(t)
print("written", len(new_texts), "files,", sum(len(v) for v in E.values()), "changes")
