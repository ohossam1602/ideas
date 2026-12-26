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
    print(fn, "ok")

edit("00-overview.md", [
 ('| Highest rank ("Master") |', '| Highest rank (Brewmaster; a reviewer writes "master", translated) |'),
])

edit("01-gameplay.md", [
 ("The first tun is an orange picnic tub (013, 016).",
  "The first tun is a picnic cooler (player guide, 2023); the pictures 013, 016 and 017 show a ribbed orange tub, which the screen of 017 calls Basic Mash Tun."),
 ('**Cleaning is almost nothing.** The larger vessels have a "clean" action at the sink (Steam review, 2025-01-05), and a dirty tub',
  '**Cleaning is almost nothing.** Some of the larger equipment has a "clean" action at the sink (Steam review, 2025-01-05), the last patch made the picnic cooler clean properly (Steam news, 2022-12-15), and a dirty tub'),
 ("- A batch cannot be destroyed. Only a wrong yeast temperature leaves it without alcohol, and then it is not accepted.",
  "- A batch cannot be destroyed. Only a wrong yeast temperature leaves it without alcohol, and then it is not accepted. (The second guide below names one more way: grain soaked too hot.)"),
 ("Grain heated to 80 °C or more is lost: the batch is porridge. The soak is finished when the \"undissolved\" value stops falling.",
  "While the soak lasts, 80 °C or more ruins it for good: what is left is porridge. The soak is finished when the \"undissolved\" value stops falling. The boiling water of step 5 comes after that and lifts the tun only to about 80 to 82 °C, which does no harm."),
 ("In the maturing barrel it rests, falls (often below 1 %), rests and rises.",
  "In the maturing barrel it rests, falls, rests and rises; with care it can end below 1 %."),
])

edit("02-content.md", [
 ("and one a player calls Bold Decision (all tastes between 1 and 4)",
  "and one a player calls Bold Decision (translated; all tastes between 1 and 4)"),
])

edit("03-progression-and-economy.md", [
 ("The guide calls the top one Master Brewer and says that about 25 finished jobs bring a player to Expert.",
  "Brewmaster is the top one (038 shows it in the free mode before release; a Russian guide names the same word as the goal of an achievement). The guide says that about 25 finished jobs bring a player to Expert."),
 ("The sale of November 2024 brought 230, the one of June 2023 brought 229.",
  "The sale of November 2024 brought 230; June 2023 had a peak of 229."),
 ("more for a clean product in the style it likes", "more for a better product in the style it likes"),
])

edit("04-art-and-look.md", [
 ("orange ribbed picnic tub", "orange ribbed tub"),
])

edit("05-story-and-characters.md", [
 ("First product with the short method (003). Probably also: finish a job, one of the IPA family, contamination below 10 % (guess)",
  "First product with the short method (003). Probably also: finish a job, one of the IPA family (005), spoilage below 10 % (030); which letter asks for these is a guess"),
 ('"Enter a Competition" (her first letter, 043)',
  '"Enter a Competition" (her first letter, 043); probably also an all-grain batch with a mash tun (070)'),
 ("Own a medium set of vessels (guess, from what the chain opens).",
  "Probably: get a medium mash tun, fermentation and conditioning container (the goal stands on 030; that it is Pat's is a guess)"),
 ("One goal asks for a modern wort cooler. It counts only when no pump is in the line; one player was stuck until another told him so (Steam review, 2026-10-15).",
  "One goal asks for the basic wort plate chiller (translated). It counts only when no pump is in the line; one player was stuck on it until the author of a guide told him so (comments under that Steam guide, January 2026, and the player's own review, 2026-10-15)."),
])

edit("07-controls-and-interface.md", [
 ("data sheet: up to 13 values, each with the current number and the speed of change.",
  "data sheet: 9 to 12 values at a time in the pictures (010, 017, 019, 071), 13 different ones in all, each with the current number and the speed of change."),
])

edit("08-what-players-liked.md", [
 ("1,298 reviews counting those of only a word or a sign; Steam, 2026-12-25)",
  "the other 113 of the 1,298 reviews hold only one or two words or a sign; Steam, 2026-12-25)"),
 ("| Rank | Point | About how often (of 884 positive texts) |",
  "| No. | Point | About how often (of 884 positive texts) |"),
 ("most of them enjoyed the game all the same (point 4).",
  "most of them enjoyed the game all the same (point 4). The points are ordered by weight for a new game, not strictly by count; file 11 refers to these numbers."),
])

edit("09-what-players-disliked.md", [
 ("The press stands apart at the end.",
  "The press stands apart at the end. The order is by weight (how much a fault spoils the game), not strictly by count; file 11 refers to these numbers."),
 ("| Rank | Point | Negative texts (of 301) |", "| No. | Point | Negative texts (of 301) |"),
 ("| 19 | Only British and American ales |", "| 19 | Classics from home are missing |"),
 ("### 19. Only British and American ales", "### 19. Classics from home are missing"),
 ("**What exactly:** No lagers, no March beer, no bock. German, Czech and Belgian fans miss their own classics.",
  "**What exactly:** No cold-fermented lager, no March beer, no bock. German, Czech and Belgian fans miss their own classics, although a few such names exist (Kellerbier, Dunkles Weissbier, Berliner Weisse, Belgian ales)."),
 ("the guide's author kept to the simplest one.",
  "the guide's author kept to the simplest one. In January 2026 a player could not pass a story goal with the basic wort plate chiller until he took the pump out of the line (comments under a Steam guide, translated)."),
 ("One job of this kind, Bold Decision, wants", "One job of this kind, Bold Decision (translated), wants"),
])

edit("11-how-ours-could-be-better.md", [
 ("In Brewmaster the data panel lists up to 13 values,", "In Brewmaster the data panel lists up to 12 values at once (13 different ones in all),"),
 ("**Answers 09-19.** Not two countries but twenty:", "**Answers 09-19.** Drinks from twenty countries, so that nearly everyone finds one from home:"),
])

edit("images/index.md", [
 ("(in English: Bold Decision)", "(translated: Bold Decision)"),
])
