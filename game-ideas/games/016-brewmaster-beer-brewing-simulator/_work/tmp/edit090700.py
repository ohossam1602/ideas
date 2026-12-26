import io
root = r"D:\Omar Games\games\016-brewmaster-beer-brewing-simulator"

def edit(fn, pairs):
    p = root + "\\" + fn
    t = io.open(p, encoding="utf-8").read()
    for old, new in pairs:
        n = t.count(old)
        assert n == 1, (fn, n, old[:80])
        t = t.replace(old, new)
    io.open(p, "w", encoding="utf-8", newline="\n").write(t)
    print(fn, "ok", len(t.split()))

edit("09-what-players-disliked.md", [
 ("Tubes are drawn only as two end pieces and a dotted line, and they float in the air after loading.",
  "Tubes are drawn only as two end pieces and a dotted line, and they float in the air after loading. In the first weeks the faster coolers also removed all bitterness (repaired on 2022-10-07), and in November 2022 comments under a player's guide said that the counterflow cooler let nothing through; the guide's author kept to the simplest one."),
 ("- **Reason:** The jobs stop asking for a good drink and start asking for numbers that no real drink has.",
  "- **Reason:** The jobs stop asking for a good drink and start asking for numbers that no real drink has. Some of the numbers cannot even be seen: flavours too small to be listed still count against a \"all between\" rule (Steam reviews, 2022 and 2024, translated)."),
 ("- **Reason:** Many expected a small business, as in other simulators. The studio had decided against management on purpose.",
  "- **Reason:** Many expected a small business, as in other simulators. The studio had decided against management on purpose. Even the one sale there is stays dark: a product in a company's slot gets a public rating a season later, and the game never says what it depends on (player guide, 2022)."),
 ("| Shop says \"already owned\", cupboard is empty | Reported by CGMagazine (2022-10-07) and by players |",
  "| Shop says \"already owned\", cupboard is empty | Reported by CGMagazine (2022-10-07) and by players |\n| Flavours close to zero are not shown but count for jobs | Reported in December 2022 and December 2024 |\n| After a contest the job card is blank and takes any product | Reported in December 2024 |\n| Reputation with Wild Vale gave no rewards | Fixed in 1.0.4.7 (2022-10-07) |"),
 ("- **Push Square (7/10, 2022-11-01):** the page refused our tool, so only the score is known (through OpenCritic).",
  "- **Push Square (7/10, 2022-11-01):** the page refused our tool, so only the score is known (through OpenCritic).\n- **derStandard (Austria, 2022):** interesting lessons for friends of the drink, but the play misses its target (only the introduction could be read, own translation)."),
])

edit("00-overview.md", [
 ("| Highest rank (\"Master\") | about 19 seasons with every job done and every contest won | one Steam review |\n\nHowLongToBeat could not be read: its rules do not allow programs on the search page (tried 2026-12-25).",
  "| Highest rank (\"Master\") | about 19 seasons with every job done and every contest won | one Steam review |\n| Main story / everything | 2.5 / 90 hours | HowLongToBeat figures as shown by Deku Deals, 2026-12-25 |"),
 ("**Whole game.** Season after season: read the magazine, choose jobs, buy one or two new things, make two or more batches, enter the yearly contest, climb the ranks Novice, Homebrewer, Artisan and higher, win over four local companies, finish the letters of five friends, and fill the house. After that only free experiments remain.",
  "**Whole game.** Season after season: read the magazine, choose jobs, buy one or two new things, make two or more batches, enter the yearly contest, climb the ranks Novice, Homebrewer, Artisan, Expert and Brewmaster, win over four local companies, finish the 26 letter tasks of five friends and one last job, and fill the house. After that only free experiments remain."),
])

edit("07-controls-and-interface.md", [
 ("| Change tab in menus | Q / E | LB / RB | L1 / R1 | L / R (guess) |\n| Catalogue from the journal | Not seen | Y | Triangle | Not seen |\n| Recipe Creator | Not seen | RT | R2 | ZR |\n| Encyclopaedia | Not seen | Not seen | Touchpad | Not seen |",
  "| Change tab in menus | Q / E | LB / RB | L1 / R1 | L / R |\n| Change the watch speed | Mouse wheel | LB / RB | Not seen | Not seen |\n| Pin or unpin a recipe in the journal | Mouse click | X | Square | Y |\n| Catalogue from the journal | F | Y | Triangle | Not seen |\n| Recipe Creator | Button on screen, no key shown | RT | R2 | ZR |\n| Encyclopaedia | ENTER | View button | Touchpad | Minus |"),
 ("| Pause while the watch is open | V | Not seen | Not seen | Not seen |",
  "| Pause while the watch is open | V | Y | Not seen | Not seen |"),
 ("| Open or close the pinned recipe | C | Not seen | Not seen | Not seen |",
  "| Open or close the pinned recipe | C | View button | Not seen | Not seen |"),
 ("- Free saving at any time and several automatic saves (Steam category \"Save Anytime\"; patch notes). Players use this to test: save, submit, look at the marks, load again.",
  "- Free saving at any time and several automatic saves (Steam category \"Save Anytime\"; patch notes). A tip in the game says so too. Saves can be named; the list shows date, tokens, current job, pinned recipe and last product (074). Players use this to test: save, submit, look at the marks, load again."),
])
