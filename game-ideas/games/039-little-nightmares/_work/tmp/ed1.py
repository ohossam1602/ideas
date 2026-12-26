import os, sys
sys.stdout.reconfigure(encoding="utf-8")
D = r"D:\Omar Games\games\039-little-nightmares"
E = {}
def e(f, old, new):
    E.setdefault(f, []).append((old, new))

f = "00-overview.md"
e(f, "Enhanced Edition 10 October 2025 (PlayStation 5, Xbox Series, PC; 9 October on Steam)",
     "Enhanced Edition 10 October 2025 (PlayStation 5, Xbox Series, Nintendo Switch 2, PC; 9 October on Steam)")
e(f, "| Team size | Not found for this game. The whole studio had 65 people when it was sold in December 2019 and 77 in 2022 | Wikipedia (Tarsier Studios) |",
     "| Team size | Not found for the game team itself. The whole studio: about 45 people before the release, 65 when it was sold in December 2019, \"around 70\" on its own page after the sale, 77 in 2022. In 2016 its head said only that it was not a \"small garage band of four people sitting around\" | ModDB company page, Wikipedia (Tarsier Studios), tarsier.se, MCV/DEVELOP 2016 |")
e(f, "HowLongToBeat values shown by GOG: story 3.5 hours", "HowLongToBeat values as quoted on the GOG shop page (seen only as search-result text): story 3.5 hours")
e(f, "| Metacritic | PC 81, PlayStation 4 78, Xbox One 83, Switch 79 |", "| Metacritic (as given by Wikipedia) | PC 81, PlayStation 4 78, Xbox One 83, Switch 79 |")
e(f, "a hunt for 13 Nomes, 10 statues and 20 lamps,", "a hunt for 13 Nomes, 10 statues and the lamps (20 of them are needed for the achievement),")

f = "01-gameplay.md"
e(f, "Enemies do not notice it (guide) |", "Enemies do not notice it (Prima Games; one reviewer felt the opposite: Polygon) |")
e(f, "Seven buttons and two sticks are all there is (`096-pad-map.jpg`).", "Five pad buttons and two sticks give seven actions (`096-pad-map.jpg`; pushing in the right stick is a second way to light the lighter).")
e(f, "- The Enhanced Edition of 2025 promises \"better checkpoint placement\" and \"gameplay helpers\" (Bandai Namco, Steam news, 24 June 2025).",
     "- The Enhanced Edition of 2025 promises \"better checkpoint placement\" and \"gameplay helpers\" (Bandai Namco, Steam news, 24 June 2025). The publisher's Q&A of 23 June 2025 says what they are: \"more checkpoints and tutorials, reduced loading times\".")
e(f, "If the player stands around, the line \"Look around by using R\" appears.", "PowerPyx's picture of this room (walkthrough for the Enhanced Edition) shows a line of help at the bottom: \"Look around by using R\".")
e(f, "Lesson: \"furniture is a ladder\".", "Lesson: furniture is a ladder.")

f = "02-content.md"
e(f, "Source, if nothing else is written: walkthroughs of PowerPyx (2025), GamesRadar (2017) and Gamepressure (2021), compared with each other on 25 December 2026. Where they differ I say so. This file tells the whole story: spoilers.",
     "Source, if nothing else is written: walkthroughs of PowerPyx (2025), GamesRadar (2017) and Gamepressure (2021), compared with each other on 25 December 2026. Where they differ I say so. This file tells the whole story: spoilers. Lamp numbers follow PowerPyx, which counts 21 places up to the start of chapter 4; more follow that it does not number. 20 are needed for the achievement.")
e(f, "| Light Up Your Life | Light 20 lamps or candles | 10.4% |", "| Light Up Your Life | Light 20 lamps or candles (there are more than 20) | 10.4% |")
e(f, "**What collecting gives:** 13 Nomes, 10 statues, lamps and 15 bottles open concept pictures in the main menu (GamesRadar, Destructoid, players) and achievements.",
     "**What collecting gives:** 13 Nomes, 10 statues, lamps and 15 bottles open concept pictures in the main menu (GamesRadar, Destructoid, players) and achievements; in the Enhanced Edition statues and Nomes also unlock the masks (section 11).")
e(f, "- **Masks** (looks only): Scarecrow Sack, Upside-down Teapot, Tengu Mask, Fox Mask. A Taotie lantern mask exists only in the Chinese Android version (Steam news, 3 February 2026).",
     "- **Masks** (looks only): Scarecrow Sack, Upside-down Teapot, Tengu Mask, Fox Mask; sold for the 2017 version. In the Enhanced Edition they are free and unlocked by finds (publisher Q&A, 23 June 2025, written before the release): Fox = smash at least 5 statues; Upside-down Teapot = hug at least 6 Nomes; Scarecrow Sack = hug all 13 Nomes; Tengu = hug all Nomes and smash all 10 statues. A Taotie lantern mask exists only in the Chinese Android version (Steam news, 3 February 2026).")
e(f, "Six Edition with a 10 cm figure, A3 poster, soundtrack CD and stickers (Gamepressure); Enhanced Edition 2025.",
     "Six Edition with a 10 cm figure, A3 poster, soundtrack CD and stickers (Gamepressure); Enhanced Edition 2025. The add-ons are not inside the new edition: on Steam they can be played there only if owned for the original (PCGamingWiki); see file 03, section 6.")

f = "03-progression-and-economy.md"
e(f, "| With a mask bought or given | A different head cover for Six | Purchase or gift; looks only |",
     "| With a mask bought or given | A different head cover for Six | Purchase or gift; looks only |\n| Enhanced Edition only: after 5 statues, 6 Nomes, all Nomes, or all Nomes and statues | The four masks, free | Exploring (publisher Q&A, 23 June 2025) |")
e(f, "| A lit lamp | About 20 in the story | Small warm \"done\" with the save eye |", "| A lit lamp | More than 20 in the story (20 needed for the achievement) | Small warm \"done\" with the save eye |")
e(f, "**What is missing:** apart from the concept pictures, collectibles change neither play nor story.",
     "**What is missing:** apart from the concept pictures (and, in the Enhanced Edition, the masks), collectibles change neither play nor story.")
e(f, "| Each mask (4) | 0.99 | -51% | 100% of 26 (Tengu), 100% of 43 (Fox) |", "| Each mask (4), 2017 version; free by finds in the Enhanced Edition | 0.99 | -51% | 100% of 26 (Tengu), 100% of 43 (Fox) |")
e(f, "1. **One price, once.** No adverts, no paid boxes, no currency. Masks have no effect on play.",
     "1. **One price, once.** No adverts, no paid boxes, no currency. Masks have no effect on play. The Google Play page says \"In-app purchases\"; what is sold inside the app is not stated there.")
e(f, "6. **New platforms late in life:** Switch 2018, Stadia 2020, mobile 2023, new consoles 2025,", "6. **New platforms late in life:** Switch 2018, Stadia 2020, mobile 2023, PlayStation 5, Xbox Series and Switch 2 in 2025,")
e(f, "- Not on Switch, for \"technical constraints\" (publisher).",
     "- Owners of the Switch version get nothing free: the new edition runs on Switch 2 only and must be bought again there, for \"technical constraints\" (publisher Q&A, 23 June 2025).\n- The four masks, sold before at 0.99 USD each, are free in it and unlocked by finds (same Q&A).")
e(f, "- Whether the add-ons are inside is told differently: PowerPyx says yes for PlayStation 5, TheXboxHub says no for Xbox, a Steam player says yes. Steam lists none. A buyer cannot know. That is bad shop text.",
     "- The add-ons are not part of it. On Steam they can be played in the new edition only if owned for the original (PCGamingWiki); the PlayStation store sells \"Enhanced Edition\" plus \"Secrets of the Maw Expansion Pass\" together as the Complete Edition for 29.99 USD; TheXboxHub says the same for Xbox. PowerPyx writes that every old add-on is included on PlayStation 5, and one Steam player says so too. A buyer can easily be misled: say it plainly in the shop text.")

f = "05-story-and-characters.md"
e(f, "Names are never spoken or shown in the game. \"Six\", \"Maw\", \"Nome\", even that Six is a nine-year-old girl, stand only in the shop text, in the names of achievements and on collector cards. At least three reviewers complain about it or wonder; most players never mention it.",
     "Names are never spoken or shown in the game. \"Six\" and \"the Maw\" reach the player from the shop text; \"Nome\" and the titles of the others from the publisher's character page and from guides; her age, nine, from Wikipedia and the press. At least three reviewers complain about it or wonder (for example N897); most players never mention it.")

f = "07-controls-and-interface.md"
e(f, "| \"Additional helpers\" of 2025 | Named by the publisher, not explained. What exactly: not found (looked in store text, Steam news, reviews) | PS Store, Steam |",
     "| Helpers of 2025 (Enhanced Edition) | \"more checkpoints and tutorials, reduced loading times\" | Bandai Namco Q&A, 23 June 2025; PS Store |")
e(f, "so \"straight on\" becomes \"slowly off the beam\" (N277, N300, N448, N764).", "so what the player means as straight on slowly leads off the beam (N277, N300, N448, N764).")
e(f, "| One line of help at the bottom, thin hand-drawn letters | Rarely; e.g. \"Look around by using R\", \"While carrying an object hold X to throw it\", \"Aim the flashlight with R\" | `094-hint-text-flashlight.jpg` |",
     "| One line of help at the bottom, thin hand-drawn letters | Rarely; e.g. \"Look around by using R\", \"While carrying an object hold X to throw it\", \"Aim the flashlight with R\" (read off pictures in PowerPyx's walkthroughs for the Enhanced Edition, which added tutorials) | `094-hint-text-flashlight.jpg` |")
e(f, "Players split here: \"you learn by dying\" is accepted in chases and hated in quiet rooms (file 09, point 8).", "Players split here: learning by dying is accepted in chases and hated in quiet rooms (file 09, point 8).")
e(f, "The Enhanced Edition promises \"better checkpoint placement\" (Steam news). Whether it is enough:", "The Enhanced Edition promises \"better checkpoint placement\" (Steam news) and, in the publisher's Q&A, more checkpoints and tutorials and shorter loading. Whether it is enough:")
e(f, "| Switch | Loved in bed and on trips (P717) | Long loading |", "| Switch | Loved in bed and on trips (P717) | Long loading; no upgrade to the Enhanced Edition |\n| Switch 2 | Enhanced Edition (2025) | Switch owners must buy the game again (publisher Q&A) |")
e(f, "| PC with keyboard | Works; exact 8 directions | Several keys at once cramp the fingers (P558);", "| PC with keyboard | Works; exact 8 directions | Polygon's first try was \"brief, frustrating, and full of clumsy deaths\"; several keys at once cramp the fingers (P558);")
e(f, "| Run and grab both held | Run by pushing the stick fully or by a switch; keep \"hold to hold on\" only for grabbing |", "| Run and grab both held | Run by pushing the stick fully or by a switch; keep a held button only for hanging on |")

f = "08-what-players-liked.md"
e(f, "say it openly on the shop page: \"tense, not cruel, no sudden screams\".", "say it openly on the shop page, in words like: tense, not cruel, no sudden screams.")
e(f, "| Polygon 2017 (text on Wikipedia) | 8.5 | The feeling of being \"a small thing in a dangerous world\" |",
     "| Polygon 2017 (score from Wikipedia) | 8.5 | \"just bright enough, just safe enough to make me let my guard down\"; creak, squelch and silence; tasks that keep changing |")
e(f, "14 magazine reviews in full", "15 magazine reviews in full")

f = "09-what-players-disliked.md"
e(f, "an attentive player must be able to answer \"who, where, what do they want\" from the game alone.", "an attentive player must be able to answer from the game alone: who, where, and what do they want.")
e(f, "(4) \"a video is enough\".", "(4) watching a video seems enough.")
e(f, "- **What:** one way, one end, collectibles that change nothing in the world.", "- **What:** one way, one end, collectibles that change nothing in the world (the Enhanced Edition of 2025 lets finds unlock the masks).")

f = "10-similar-games.md"
e(f, "\"Steam 94% of 3,361\" = share of positive reviews in English, unless \"all\" stands there.", "A Steam figure such as 94% of 3,361 = share of positive reviews in English, unless \"all\" stands there.")

f = "11-how-ours-could-be-better.md"
e(f, "Ours, for example: \"after closing time, somewhere I should not be\"", "Ours, for example: the feeling of being somewhere after closing time where I should not be")
e(f, "**Test:** no more than one of twenty deaths by \"I thought I was in front of it\".", "**Test:** no more than one death in twenty comes from a misjudged depth.")
e(f, "\"This can be used\" always looks the same:", "A thing that can be used always looks the same:")
e(f, "\"Start this room again\" stands in the pause menu.", "The pause menu has an entry that starts the room again.")

total = 0
for f, pairs in E.items():
    p = os.path.join(D, f)
    t = open(p, encoding="utf-8").read()
    bad = 0
    for old, new in pairs:
        n = t.count(old)
        if n != 1:
            print(f, "COUNT", n, ":", old[:100]); bad += 1; continue
        t = t.replace(old, new); total += 1
    open(p + ".tmp", "w", encoding="utf-8", newline="\n").write(t)
    os.replace(p + ".tmp", p)
    print(f, "edits", len(pairs) - bad, "problems", bad)
print("total", total)
