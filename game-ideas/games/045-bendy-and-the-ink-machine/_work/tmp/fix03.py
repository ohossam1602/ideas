p = r'D:/Omar Games/games/045-bendy-and-the-ink-machine/03-progression-and-economy.md'
s = open(p, encoding='utf-8').read()
pairs = [
 ("The toys paid for the game: in July 2017 the founders said that all income went into wages, legal costs and causes they support (Player.One).",
  "Money from sales and toys went back into the work: in July 2017 the founders said that everything from Steam sales or merchandise paid their staff, legal fees and causes they support, and that they themselves made little to none (Player.One)."),
 ("A nine-year-old single-player game that sells **more each year** is rare.",
  "A nine-year-old single-player game that gets **more Steam reviews than the year before** in every year but 2023 (2017 to 25 December 2026, Steam history) is rare; sales probably grew with them (guess: no sales figures were found)."),
]
for a, b in pairs:
    n = s.count(a)
    print(n, a[:50])
    if n == 1:
        s = s.replace(a, b)
open(p, 'w', encoding='utf-8', newline='\n').write(s)
