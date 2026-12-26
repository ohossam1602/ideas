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

edit("03-progression-and-economy.md", [
 ("| Reputation | Green medal | Jobs of one company | Levels with this company up to \"Partner\", gifts, one commercial slot |",
  "| Reputation | Green medal | Jobs of one company | Levels with this company: Unknown, Friend, Colleague, Partner. Gifts on the way; from Colleague on, one commercial slot (073; player guide on Steam, October 2022) |"),
 ("**Ranks seen:** Novice, Homebrewer, Artisan, Brewmaster (pictures 035, 036, 037, 038, 040). There may be more between them; the full ladder was not found. One player counted",
  "**Ranks seen:** Novice, Homebrewer, Artisan, Expert, Brewmaster (pictures 035, 036, 037, 038, 040, 072). The guide calls the top one Master Brewer and says that about 25 finished jobs bring a player to Expert. Whether there are more steps was not found. One player counted"),
 ("| Letter from Rosa | none | none | none | 1 vessel (043) |",
  "| Letter from Rosa | none | none | none | 1 vessel (043) |\n| Contest of the company Home & Hearth (pale ales), places 1 / 2 / 3 | 4 / 2 / 1 | none shown | 50 / 30 / 20 | first place also 1 glass and 1 trophy (072) |\n| Reaching the level Friend with Home & Hearth | none | 65 | none | 1 giant bottle cap (073) |"),
 ("Sources: magazine pages 036 and 037, contest card 044, letter 043.",
  "Sources: magazine pages 036 and 037, contest page 072, contest card 044, reputation card 073, letter 043."),
 ("**Prices in the Catalogue:** no picture or list was found. One reviewer speaks of 100 for an electric kettle (Steam review, 2026-10-17).",
  "**Prices in the Catalogue:** no picture or list was found. One reviewer speaks of 100 for an electric kettle (Steam review, 2026-10-17). The guide says that the full set of hops, yeasts and malts that three achievements ask for (50, 30 and 50 kinds) is on sale from about the fourth rank and costs about 500 tokens together."),
 ("| Second year | First company, its adverts and jobs, medium vessels, coolers | 5 to 10 hours (guess) |\n| Later | Companies 2 to 4, letters from Pat, Mei and Kristoff, large vessels, oak barrels, kegs with gas | 10 to 30 hours (guess) |",
  "| Second year | First company (through Rosa's letters), its adverts and jobs, medium vessels and second company (through Pat's), coolers | 5 to 10 hours (guess) |\n| Later | Large vessels and third company (through Mei's letters), fourth company and Very Difficult jobs (through Kristoff's), oak barrels, kegs with gas | 10 to 30 hours (guess) |"),
 ("Each season brings two new jobs and two new recipes. The player ends the season himself.",
  "What each chain of letters opens comes from a player's guide on Steam (October 2022); the list of chains is in 05. The guide also says that there are seven contests, that a contest in which one comes second returns until it is won, and that very hard contests appear after about 35 finished barrels.\n\nEach season brings two new jobs and two new recipes. The player ends the season himself."),
 ("- **Idle income** exists only through the commercial slots.",
  "- **Idle income** exists only through the commercial slots. A product handed into a slot gets a public rating and \"royalties\" in the next season. What the rating depends on is never said; the guide's author got 4.57 at the first try."),
 ("| One price, no extra sales | Hard limits of a job are visible only after the product is finished |",
  "| One price, no extra sales | Hard limits of a job are visible only after the product is finished; what the public rating depends on is never said |"),
])

edit("02-content.md", [
 ("| Letter writers | 5 | Steam post, 2022-08-25 |",
  "| Letter writers | 5 | Steam post, 2022-08-25 |\n| Letter tasks (story) | 26, then one last job | Player guide on Steam, October 2022 (chains in 05) |"),
 ("| Contests | At least 6 | Same |",
  "| Contests | 7 | Player guide on Steam, October 2022 |\n| Families of the product | 10 | Same guide |"),
 ("| Fridge magnets | At least 10 | Achievement \"Magnificent\" |",
  "| Fridge magnets | At least 12 | Player guide: 4 as gifts of the companies, 8 in the catalogue, more from jobs |"),
 ("and one job whose Russian title means \"Song of foam and malt\" |",
  "and one job whose Russian title means \"Song of foam and malt\" (translated) |"),
 ("The titles are nearly all puns. This gives each job a face and a mood with two or three words.",
  "The titles are nearly all puns. This gives each job a face and a mood with two or three words. \"The Joy of Brewing\" is the last job of the story: Jeff offers it when all five letter chains are done, and it accepts any product (player guide)."),
 ("| A contest sponsored by the real company Moor Beer | Amber style. First prize 4 mastery, 200 tokens, a glass and a trophy (044) |",
  "| A contest sponsored by the real company Moor Beer | Amber style. First prize 4 mastery, 200 tokens, a glass and a trophy (044) |\n| A contest of Home & Hearth (title in Chinese only) | Any style of the pale ale family; the judge wants it pale and dislikes biscuit taste; difficulty Average; hand in by winter; prizes for three places (072) |"),
 ("Real partners give their name to some of them: Moor Beer, Hop Culture and BeerAdvocate (Auroch Digital blog, 2022-09-29).",
  "Real partners give their name to some of them: Moor Beer, Hop Culture and BeerAdvocate (Auroch Digital blog, 2022-09-29).\n\n**Rules (player guide on Steam, October 2022):** there are seven contests in all, each decided at the end of winter. Who comes second meets the same contest again later, until it is won. Very hard contests appear after about 35 finished barrels.\n\n**The hardest one**, as the guide describes it under its Russian name (probably \"Wheat from the Chaff\", guess): a pale wheat product (colour below 10) with more than 3.5 volumes of bubbles; the tastes horse blanket, the yeast Brettanomyces, earth and hay, at most 3 points apart; at least 6 notes, none above 5. The author still needed spoilage below 3.5 % and a style match of about 90 %, and searched for more than four hours."),
 ("**Not in the game:** scale, measuring cup,",
  "A keg and a special yeast are handed out by the story (player guide).\n\n**Not in the game:** scale, measuring cup,"),
 ("Flaked Wheat, Floor-malted Kladsko Pilsner, German Pale Ale, Maris Lutra, Munich, Pale Chocolate, Roasted Barley, Smoked Malted Wheat, Ultra Pale Crystal (22 of at least 50)",
  "Flaked Wheat, Floor-malted Kladsko Pilsner, German Pale Ale, Maris Lutra, Munich, Pale Chocolate, Roasted Barley, Smoked Malted Wheat, Ultra Pale Crystal, Vienna Crystal (005) (23 of at least 50)"),
 ("Cluster, Halcyon One, Holledau, Holledauer Tradition, Ingot, Kaiteriteri, Marauder, Nisqually Yakama, Pacific Emerald, Pride of Abingdon, Ruggle, Ruggle Green, Saxenburc, Skanadario, Strisselspalt, Tesserae, Troeh, Wenatchi, Wightman (21 of at least 50)",
  "Cluster, Gintoki Ace (spelled back from Russian), Halcyon One, Hersbrucker, Holledau, Holledauer Tradition, Huntsman's Flight, Ingot, Kaiteriteri, Marauder, Nisqually Yakama, Pacific Emerald, Pride of Abingdon, Ruggle, Ruggle Green, Saxenburc, Skanadario, Strisselspalt, Tesserae, Troeh, Wenatchi, Wightman (24 of at least 50)"),
 ("Sixtus Ale I, So-Cal Ale I, Valei Ale, Wilder Ale (10 of at least 30) | Turn sugar into alcohol. Each has its own working temperature and taste |",
  "Sixtus Ale I, So-Cal Ale I, Valei Ale, Wilder Ale, Newton (given by the story, stands 25 % alcohol), a lactic acid blend (12 of at least 30) | Turn sugar into alcohol. Each has its own working temperature and taste |"),
 ("| Fruit and spice | Orange, strawberry, peach, passion fruit, black peppercorns, coffee powder,",
  "| Fruit and spice | Orange, lemon, strawberry, peach, passion fruit, black peppercorns, coffee powder,"),
 ("| Sugars and syrups | Corn sugar, honey, brewer's caramel, several fruit syrups in glass bottles |",
  "| Sugars and syrups | Corn sugar, honey, molasses, burnt sugar, brewer's caramel, several fruit syrups in glass bottles |"),
 ("**What a recipe page holds (039, 041):**",
  "Three more style names from the guide: Berliner Weisse, Roggenbier, Scottish Light Ale.\n\n**The ten families (player guide):** IPA, Specialty, Brown Ale, Hybrid, Strong Ale, Pale Ale, Porter, Wheat Beer, Stout, Amber Ale. The family Specialty holds Contemporary Gose, Piwo Grodziskie, Roggenbier and Sahti.\n\n**What a recipe page holds (039, 041):**"),
 ("| Fridge | Magnets |",
  "| Fridge | Magnets: 4 as gifts for reputation, 8 in the catalogue (Decorative Items), more from jobs. Giant bottle caps come as rewards and can also be bought in build mode (player guide) |"),
])
