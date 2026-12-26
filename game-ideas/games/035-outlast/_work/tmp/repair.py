import io, sys

root = sys.argv[1]

def fix(name, pairs):
    p = root + "/" + name
    with io.open(p, encoding="utf-8", newline="") as f:
        s = f.read()
    for old, new in pairs:
        n = s.count(old)
        if n != 1:
            print("FAIL %s: %d x %r" % (name, n, old[:70]))
            continue
        s = s.replace(old, new)
    with io.open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)
    print("done", name, len(pairs))

fix("00-overview.md", [
 ("| Writer, music, audio | J. T. Petty; Samuel Laflamme; Francis Brus | Wikipedia; gamemusic.net, 2017 |",
  "| Writer, music, audio | J. T. Petty; Samuel Laflamme; sound design and dialogue recording by Game On Audio (Francis Brus joined the studio only after release) | Wikipedia; gamemusic.net, 2017; Game Developer postmortem |"),
 ("Europe: PEGI number not found (pegi.info does not allow programs) | |",
  "Europe: PEGI 18 for Outlast: Bundle of Terror on Switch, the game with its add-on (strong language, nudity, extreme violence) | Metacritic; Nintendo UK store page |"),
])

fix("01-gameplay.md", [
 ("you don't see what is in front; the button is not named in the sources read, probably the lean buttons (guess) |",
  "you don't see what is in front; on PC press Q or E, the lean keys, while running (Steam review P217); the pad button was not found |"),
])

fix("02-content.md", [
 ("the hero is caught by story and loses two fingers;",
  "the hero is caught by story and loses two fingers (left ring finger and right index finger, TV Tropes);"),
 ("No women: papers explain why.",
  "No women here: in the story the project's machine, the Morphogenic Engine, gave female patients and staff deadly phantom pregnancies, a lawsuit followed, and all women were removed from the project (papers in the game; TV Tropes VideoGame page; its NightmareFuel page counts at least seven female employees). Outside the story, female patients were planned at first and dropped because the budget could not pay for their models (TV Tropes Trivia)."),
])

fix("03-progression-and-economy.md", [
 ("| Add-on | 2.99 USD now, on sale 0.44 USD; price at the start: not found (Steam, PlayStation Blog, PC Gamer looked at) | Steam, 2026-12-25 |",
  "| Add-on | at the start 8.99 USD (PS4 Store, announced 30 Apr 2014); now 2.99 USD on Steam, on sale 0.44 USD | Stevivor, 30 Apr 2014; Steam, 2026-12-25 |"),
 ("for the full price of 20 dollars; about half of them were written before spring 2017.",
  "for the full price of 20 dollars."),
])

fix("04-art-and-look.md", [
 ("No cut away from first person in the base game except nearly at the end (`071-walrider-takes-the-hero.jpg` shows the hero's whole body).",
  "The game never leaves the hero's eyes, cutscenes included, in the base game and in the add-on (TV Tropes: \"Unbroken First-Person Perspective\"); his body model shows in only two moments, the one-hit kills by Walker and by Trager (TV Tropes, Characters page). `071-walrider-takes-the-hero.jpg` looks like a third-person cut but is not one: a wide letterboxed still (960x432) with the hero's head out of the frame, origin not stated (probably promotional art, guess). Do not build such a cut from it."),
])

fix("05-story-and-characters.md", [
 ("- **Model:** the writer names a real hospital two miles from the studio in Montreal, the Allan Memorial Institute, where experiments of the CIA programme MKUltra took place (Engadget).",
  "- **Model:** Engadget's journalist calls Mount Massive \"an even-more-twisted stand-in for the McGill hospital\": McGill University's Allan Memorial Institute, two miles from the studio in Montreal, where experiments of the CIA programme MKUltra took place. That sentence is the journalist's, not the makers'; the writer J. T. Petty says only that the name of the Sleep Room in The Outlast Trials was taken from McGill hospital (Engadget, 14 Aug 2024)."),
 ("and cuts off two fingers.",
  "and cuts off two fingers (left ring finger, right index finger; TV Tropes)."),
 ("5. In the workshops Eddie Gluskin searches for a \"perfect bride\"",
  "5. In the workshops Eddie Gluskin, the patient who begged Waylon for help at the start before he was put into the machine (TV Tropes), searches for a \"perfect bride\""),
 ("The writer sees the three hunters of the base game as three powers of the 20th century: the soldier (Walker), the businessman (Trager), the priest (Martin), with one question behind them: who made money getting us here? (Engadget, 14 Aug 2024).",
  "The writer J. T. Petty says that the first game has much about \"the archetypes of 20th century history\": one character is a soldier, one a businessman, one a priest. Behind it, he says, is what Outlast is always about: \"Who made money getting us here?\" (Engadget, 14 Aug 2024). He names no character there and does not speak of hunters; by their jobs they are Walker, Trager and Father Martin (guess; Martin never hunts you)."),
])

fix("06-sound-and-music.md", [
 ("| Head of sound in the studio | Francis Brus | gameranx; Game Developer postmortem |\n| Sounds and voices | Game On Audio, partly paid later by a share of the sales | Game Developer postmortem |\n",
  "| Sound design and dialogue recording of the base game | Game On Audio, partly paid later by a share of the sales | Game Developer postmortem |\n| Sound inside the studio, only after release (add-on and later games) | Francis Brus, hired after Outlast shipped; lead audio director by Outlast 2 | Game Developer postmortem; gameranx |\n"),
 ("**How they worked** (Laflamme, gameranx, on the second game with the same people): the head of sound shows a level and says what the player should feel; both talk; the music is tried inside the game and changed. Composer, head of sound and Philippe Morin decide together where music starts. The rule: music must tell the story and show what the hero feels (gamemusic.net, 1 Jun 2017).",
  "**How they worked** (Laflamme, gameranx, on Outlast 2, with Brus as lead audio director; not said of the first game): the audio director shows a level and says what the player should feel; both talk; the music is tried inside the game and changed. Composer, audio director and Philippe Morin decide together where the music comes. For the first game the agreed task of the music was to tell the story and reflect the hero's feelings (gamemusic.net, 1 Jun 2017)."),
 ("Music is a \"subconscious narrator\" that tells the player to hide or to run (Laflamme).",
  "Of Outlast 2 Laflamme later said that the music was meant as a \"subconscious narrator\" that tells the player to hide or to run (gameranx)."),
])

fix("07-controls-and-interface.md", [
 ("| Lean left, right | Q, E | L2, R2 |\n",
  "| Lean left, right | Q, E | L2, R2 |\n| Look back over the shoulder while running | Q or E, pressed while running (Steam review P217) | not found |\n"),
 ("controller layout, vibration, texts for speech, one volume slider.",
  "controller layout, vibration, subtitles (\"Show Subtitles\"), one volume slider."),
])

fix("10-similar-games.md", [
 ("|\n### 1. Amnesia: The Dark Descent", "|\n\n### 1. Amnesia: The Dark Descent"),
])

fix("12-sources.md", [
 ("| European age number (PEGI) | pegi.info (refuses), Wikipedia, Metacritic, Red Barrels site |\n", ""),
 ("| First price of the add-on | Steam, PlayStation Blog, PC Gamer |\n", ""),
 ("| Which button looks back over the shoulder | PCGamingWiki, gamepressure, Polygon |",
  "| Pad button that looks back over the shoulder (PC: Q or E while running, Steam review P217) | PCGamingWiki, ludo.guide, gamepressure, Polygon, a web search, one Steam discussion (only a content gate shows) |"),
 ("| pegi.info | robots.txt | the European age number |",
  "| pegi.info | robots.txt | the European age number (taken from the Nintendo UK page instead) |"),
 ("| PS4 price and date, free for PlayStation Plus members |\n",
  "| PS4 price and date, free for PlayStation Plus members |\n| Nintendo UK (store page of Outlast: Bundle of Terror) | https://nintendo.co.uk/Games/Nintendo-Switch-download-software/Outlast-Bundle-of-Terror-1343538.html | European age rating PEGI 18 with its reasons, release date on Switch |\n"),
 ("| announcement of the add-on |\n",
  "| announcement of the add-on |\n| Stevivor (30 Apr 2014) | https://stevivor.com/news/watch-outlasts-whistleblower-dlc-release-date-price-announced | first price of the add-on (8.99 USD, PS4 Store) and its release dates |\n"),
 ("| hardly any text for programs |\n",
  "| hardly any text for programs |\n| https://steamcommunity.com/app/238320/discussions/0/133256240742342982 | looked at for the pad button that looks back; only a content gate shows |\n"),
])

fix("images/index.md", [
 ("| 071-walrider-takes-the-hero.jpg | late | The Walrider throws the hero through the air in a blood-splashed lab. | A rare look at the hero's whole body at the turning point. |",
  "| 071-walrider-takes-the-hero.jpg | art | A wide letterboxed still, not a game view (origin not stated): the Walrider, a black skeleton-like figure, beside the hero, who is flung through the air in a blood-splashed lab, his head out of the frame. | The Walrider's outline: a black, thin skeleton against a pale wall. Not a camera angle for play: the game never leaves the hero's eyes. |"),
 ("one round table in the middle gives a path for walking round it.",
  "one rectangular autopsy table in the middle, with free floor round it, gives a path for walking round it."),
 ("| 061-walker-portrait.jpg | character | Portrait of Chris Walker from below: huge back and arms, chains on the wrists, small head. |",
  "| 061-walker-portrait.jpg | art | Portrait render with his name lettered on it, seen from the front and below: huge chest, belly and shoulders, long arms, chains wound round the wrists, small head. |"),
 ("| 039-trager-shears-and-wheelchair.jpg | character | Portrait of Richard Trager",
  "| 039-trager-shears-and-wheelchair.jpg | art | Portrait render with his name lettered on it: Richard Trager"),
 ("| 057-father-martin-portrait.jpg | character | Portrait of Father Martin,",
  "| 057-father-martin-portrait.jpg | art | Portrait render with his name lettered on it: Father Martin,"),
])
