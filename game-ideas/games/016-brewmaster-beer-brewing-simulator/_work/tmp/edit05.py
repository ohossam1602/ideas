import io
p = r"D:\Omar Games\games\016-brewmaster-beer-brewing-simulator\05-story-and-characters.md"
t = io.open(p, encoding="utf-8").read()

start = t.index("## 3. Story from beginning to end (spoilers)")
end = t.index("## 4. The characters")
new3 = """## 3. Story from beginning to end (spoilers)

The story is **26 letter tasks from five writers, plus one last job** (a player's achievement guide on Steam, October 2022). The chains run side by side. Which single goal belongs to which letter is only partly known, and the texts of the late letters were not found (looked in: Steam reviews, two Steam guides, press, studio blog, picture searches).

| Writer | Letters | What the chain opens (guide) | Goals or stages found | Players who finish it |
|---|---|---|---|---|
| Jeff | 6 | Starts the story and teaches | First product with the short method (003). Probably also: finish a job, one of the IPA family, contamination below 10 % (guess) | 10.0 % (achievement "Let's Get Brewing!") |
| Rosa | 5 | The long method with grain; the first company | "Enter a Competition" (her first letter, 043) | 4.0 % ("Homebrew Hero") |
| Pat | 5 | Medium batches; the second company | Own a medium set of vessels (guess, from what the chain opens). The end of the chain is called "Outside the Lines" | 2.8 % |
| Mei | 5 | Large batches; the third company; her last task brings the recipe for Sahti, an old farm style | A stage called "Heat Matters", about keeping a vessel warm (that it needs a heat mat is a guess) | about 1 % ("Rye Smile") |
| Kristoff | 5 | The fourth company and the jobs marked "Very Difficult" | Last stage: finish a "Very Difficult" job for the company Ascent (patch of 2022-10-07) | about 1 % ("Did You Know?") |
| Jeff again | 1 job, "The Joy of Brewing" | Nothing: it is the ending | Make any product you like | below 1 % ("Brewer's Journey") |

Shares: the first three from Steam, the other three from users of the tool WeMod (2026-12-25).

**What a player lives through, as far as it is proven:**

1. **Spring of the first year.** Jeff welcomes the beginner: brewing is an art that can take a lifetime, yet anyone can start with a pot. One guided batch.
2. **The magazine.** From the second season it prints requests from readers, and the hobby becomes useful to others.
3. **An autumn.** A story goal asks for a product of the IPA family (005 shows it on "Day 1 of Fall").
4. **Rosa writes.** There will be a competition every year, with results at the end of winter. She gives away that the judge loves caramel.
5. **Growth.** The long method, then companies, then larger vessels. One goal asks for a modern wort cooler. It counts only when no pump is in the line; one player was stuck until another told him so (Steam review, 2026-10-15).
6. **The end.** When all five chains are done, Jeff offers the last job: brew whatever you like. After it the seasons simply go on.

**Is there an ending?** Yes, a quiet one (the last job above). No source shows or describes a final scene. One player with 65 hours writes that after the story there is little left except making more, collecting furniture and own recipes (Steam review, 2025-05).

"""
t = t[:start] + new3 + t[end:]

old = "2. Most players never meet Pat, Mei and Kristoff: only 2.8 % finish Pat's chain and about 1 % the last two (Steam and WeMod, 2026-12-25)."
assert t.count(old) == 1
t = t.replace(old, "2. Few players see the late chains to their end: 2.8 % finish Pat's chain and about 1 % those of Mei and Kristoff (Steam and WeMod, 2026-12-25).")
io.open(p, "w", encoding="utf-8", newline="\n").write(t)
print("ok", len(t.split()))
