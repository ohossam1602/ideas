import sys
def rep(fn, old, new):
    s = open(fn, encoding='utf-8').read()
    if s.count(old) != 1:
        sys.exit("count %d in %s: %s" % (s.count(old), fn, old[:60]))
    open(fn, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print("ok", fn, old[:40])
c = '02-content.md'
rep(c, "Of the notes and diaries both guides mention about 45; the full number and the full texts were not found (the Fandom wiki refuses programs).",
       "The two walkthroughs mention about 45 notes and diary pages; a note list gives 21 notes in the main game and 9 in Justine, diary pages not counted (GamePretty, 2021). The full texts and the number of diary pages were not found (the Fandom wiki refuses programs).")
rep(c, "A player says that the achievement for all tinderboxes needs 151 (review P723), so this route misses about 35.",
       "A full list counts 151 (GamePretty, 2021), the number a player also gives for the achievement (review P723), so this route misses 36. Those of the first Nave visit cannot be taken later (GamePretty).")
rep(c, "Diary pages are always handed out in the right order, whichever paper is picked up first (wiki). Papers lie beside a burning candle, so that they are seen.\n",
       "Diary pages are always handed out in the right order, whichever paper is picked up first (wiki). Papers lie beside a burning candle, so that they are seen.\n\n"
       "**The 21 notes by area** (titles as in the game, GamePretty's list; they show how the reading is spread):\n\n"
       "| Area | Notes |\n|---|---|\n"
       "| Old Archives | Daniel's note to self |\n"
       "| Archives | Wilhelm's Contract; Local Folklore (in a glass case that must be broken); Regarding Closing of the Wine Cellar |\n"
       "| Wine Cellar | Wilhelm's Last Words |\n"
       "| Laboratory | Chemical relocation; Early alchemy experiment |\n"
       "| Storage | Regarding Explosive Mixture; In case of a missing rod |\n"
       "| Study | Letter Regarding the Discovery of an Orb; Animal Experiment; Anatomy Frontiers; Elevator Machine Instructions |\n"
       "| Machine Room | Machine Equipment Memo |\n"
       "| Control Room | Machine |\n"
       "| Morgue | Plague outbreak; Vaccine trials |\n"
       "| Nave | Agrippa Channels Weyer |\n"
       "| Chancel | The Shattered Orb |\n"
       "| Transept | Notes on Torture |\n"
       "| Cells | Last prisoner note |\n")
rep(c, "a machine under time pressure; a slow door and a corridor full of boxes |\n",
       "a machine under time pressure; a slow door and a corridor full of boxes |\n"
       "| The slide puzzle | the numbered slides show men in different poses; clues come from a phonograph and from notes of Justine and her father; a forum answer gives slide 4 (a man facing right), then slide 3 (a kneeling man). Players found the logic unclear, and a wrong choice can only be tried again by starting the side story anew (Steam discussion, 2013-2018). From its place just before the store room it is probably the second rescue (our guess) |\n"
       "| Areas and papers | Cells, Library, Dungeon, Crypt, with 3, 4, 1 and 1 notes (GamePretty, 2021) |\n")
rep(c, "| Not found | exact solutions of rooms two and three |", "| Not found | the full steps of the second and third rescue |")
rep(c, "| Exact number and full texts of notes, diaries, loading texts | two guides, TV Tropes; Fandom, StrategyWiki refuse |",
       "| Full texts of notes, diaries and loading texts; number of diary pages | two guides, TV Tropes, a note list; Fandom, StrategyWiki refuse |")
p = '03-progression-and-economy.md'
rep(p, "Supplies along one full route of guide W, counted by us (115 tinderboxes, 23 oil flasks and 7 barrels, 14 laudanum):",
       "Supplies along one full route of guide W, counted by us (115 tinderboxes, 23 oil flasks and 7 barrels, 14 laudanum), and all tinderboxes on the maps (151, from a full list, GamePretty, 2021):")
rep(p, "| Part | Tinderboxes | Oil (flasks + barrels) | Laudanum |\n|---|---|---|---|\n| 1: halls, laboratory, cellar, refinery | 29 | 10 | 2 |\n| 2: water, Back Hall, Study, Storage, Machine Room | 32 | 5 | 3 |\n| 3: prison, water works, morgue, sewer | 26 | 11 | 6 |\n| 4: Nave, Choir, Transept, Cells, Sanctum | 28 | 4 | 3 |",
       "| Part | Tinderboxes on the route | Tinderboxes in all | Oil (flasks + barrels) | Laudanum |\n|---|---|---|---|---|\n| 1: halls, laboratory, cellar, refinery | 29 | 45 | 10 | 2 |\n| 2: water, Back Hall, Study, Storage, Machine Room | 32 | 40 | 5 | 3 |\n| 3: prison, water works, morgue, sewer | 26 | 27 | 11 | 6 |\n| 4: Nave, Choir, Transept, Cells, Sanctum | 28 | 39 | 4 | 3 |")
rep(p, "The route misses some: a player says that all tinderboxes needed for the achievement are 151 (P723).",
       "The route misses 36 of the 151, the number a player also gives for the achievement (P723).")
rep(p, "| surplus | others finish with 40 or more boxes (N258) |",
       "| surplus | others finish with 40 or more boxes (N258) |\n| missable | the tinderboxes of the first Nave visit cannot be taken later (GamePretty), which catches achievement hunters |")
s = '12-sources.md'
