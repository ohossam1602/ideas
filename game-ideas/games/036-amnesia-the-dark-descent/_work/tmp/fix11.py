import pathlib, re
def rep(f, old, new, n=1):
    p = pathlib.Path(f); s = p.read_text("utf-8")
    assert s.count(old) == n, (f, old[:40], s.count(old))
    p.write_text(s.replace(old, new), "utf-8", newline="\n")
F = "02-content.md"
p = pathlib.Path(F); s = p.read_text("utf-8")
a = s.index("## 6. Achievements"); b = s.index("## 7. Modes and extras")
new = """## 6. Achievements

18 on Steam. Steam's public page shows three with their rates (2026-12-25) and hides the other 15; a Russian games site (vgtimes.ru) lists all 18 with their descriptions, and the names match the script names in the wiki and the fan note on "NOPE".

| Achievement | Unlocked by | Kind |
|---|---|---|
| Alchemist | removing the Shadow's residue in the Entrance Hall | story |
| Escape Artist | escaping the creature in the water | story |
| Descendant | a rough ride on an elevator | story |
| Pipeworker | lowering the water in the cistern so that a new way out appears | story |
| Restorer | collecting the orb pieces and rebuilding the orb | story |
| Survivor | killing Alexander and escaping the castle | ending |
| Sacrifice | letting Alexander escape | ending |
| Benefactor | rescuing Agrippa | ending |
| Quitter | failing to escape the cells and being taken by the Shadow | the secret ending |
| Illuminatus | picking up every tinderbox (2.6% of owners) | collecting |
| Master Archivist | reading all notes in all games (2.6%) | collecting |
| Insanity | all other achievements (2.5%) | collecting |
| Masochist | finishing Hard Mode | mode |
| NOPE | leaving the game in the harmless opening ("Left when things were getting interesting") | joke |
| Egotist | Justine: no prisoner survived | Justine |
| Altruist | Justine: no prisoner died | Justine |
| Vacillator | Justine: some died, some lived | Justine |
| Still Alive | Justine: learning about the "Span-space Device" of A.S. Inc., a nod to Portal 2 | Justine |

A review from 2022 says that every achievement after the elevator is held by fewer than 10% of owners (N705).

"""
p.write_text(s[:a] + new + s[b:], "utf-8", newline="\n")
rep(F, "Of the 18 achievements only 3 are public.", "All 18 achievements are listed.")
rep(F, "| Names of 15 hidden achievements | Steam; Exophase, TrueAchievements, PSNProfiles and others refuse |\n", "")
F = "01-gameplay.md"
rep(F, "Leaving the game here gives a mocking achievement (\"Left when things were getting interesting\", review N527).",
"Leaving the game here gives the mocking achievement \"NOPE\" (\"Left when things were getting interesting\", review N527).")
F = "12-sources.md"
rep(F, "| https://medium.com/@jk-armstrong/psychoanalyzing-amnesia-justine-de02f2dace6d | a reader's essay (15 May 2020): Justine's people, first and last room (02, 05) |",
"| https://medium.com/@jk-armstrong/psychoanalyzing-amnesia-justine-de02f2dace6d | a reader's essay (15 May 2020): Justine's people, first and last room (02, 05) |\n| https://vgtimes.ru/games/amnesia-the-dark-descent/achievements-and-trophies/ | all 18 achievements with descriptions (Russian games site, English texts for 15) (02) |")
rep(F, "| Names and conditions of 15 hidden achievements | Steam hides them from visitors; trackers refuse |\n", "| Unlock rates of the 15 hidden achievements | Steam hides them; its open percentage address is closed to programs by robots.txt |\n")
rep(F, "| github.com (tree and search pages; the raw files are open), moddb.com mod lists sorted by rating or visits | convenience pages |",
"| github.com (tree and search pages; the raw files are open), moddb.com mod lists sorted by rating or visits | convenience pages |\n| api.steampowered.com achievement percentages (robots.txt does not allow it) | rates of hidden achievements |")
