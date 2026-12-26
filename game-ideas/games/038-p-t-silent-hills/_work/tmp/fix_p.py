# Fixes after the advisor: US list prices, uncounted "many/most", the news report, fresh ideas, picture 033.
base = "D:/Omar Games/games/038-p-t-silent-hills/"
E = []
def r(f, old, new): E.append((f, old, new))

# prices
f = "03-progression-and-economy.md"
r(f, "### Prices of games of the same family (Steam, read 2026-12-25)", "### Prices of games of the same family (Steam, US list price, read 2026-12-25; sales ran that day)")
r(f, "| The Exit 8 | 2.49 dollars |", "| The Exit 8 | 3.99 dollars (sale 2.79) |")
r(f, "| MADiSON | 17.99 dollars |", "| MADiSON | 34.99 dollars (sale 22.74) |")
r(f, "| Visage | 34.99 dollars |", "| Visage | 34.99 dollars (sale 20.99) |")
r(f, "between 3 and 10 dollars, no purchases inside. (Guess, drawn from the table above.)", "between 3 and 10 dollars, no purchases inside. (Guess: The Exit 8, a very small loop game, lists at 3.99 dollars, the long games at 34.99.)")
r(f, "walk down, again. This is where players gave up.", "walk down, again. Here some players gave up (see `09-what-players-disliked.md`, point 1).")

f = "10-similar-games.md"
r(f, "Steam shares count English reviews; prices are what the shop showed on our computer, and the shop shows other prices in other countries.",
  "Steam shares count English reviews; prices are Steam's US list prices from its price service (sales ran that day, so buyers paid less; other countries pay other prices).")
r(f, "| 6 to 8 hours, 17.99 USD |", "| 6 to 8 hours, 34.99 USD |")
r(f, "| 15 to 60 minutes, 2.49 USD |", "| 15 to 60 minutes, 3.99 USD |")
r(f, "| 86 % of 5,208 | 10.19 USD |", "| 86 % of 5,208 | 19.99 USD |")
r(f, "| 94 % of 34,630 | 14.99 USD |", "| 94 % of 34,630 | 19.99 USD |")
r(f, "| 84 % of 1,291 | 10.49 USD |", "| 84 % of 1,291 | 19.99 USD |")
r(f, "| 80 % of 850 | 10.49 USD |", "| 80 % of 850 | 19.99 USD |")
r(f, "middle value 1.6 hours, about 10 USD |", "middle value 1.6 hours, 9.79 USD |")
r(f, "| 1 to 2 hours, 7.29 USD |", "| 1 to 2 hours, 12.99 USD |")

f = "12-sources.md"
r(f, "| review shares, prices shown, shop text (each under https://store.steampowered.com/app/) |",
  "| review shares, shop text (each under https://store.steampowered.com/app/) |\n| https://store.steampowered.com/api/appdetails?appids=NUMBER&cc=us&filters=price_overview (NUMBER = 594330, 1670870, 2653790, 391720, 418370, 1729740, 692100, 402020) | US list prices and sale prices in files 03 and 10 (POOLS from manual 048) |")

# the news report
r("02-content.md", "neighbours had heard him chant numbers; two more families in the same state died in the same way, always by the father |",
  "neighbours had heard him chant numbers; the report adds another family shot in the same state last month and a man who killed his family with a rifle and a meat cleaver in December; in each case the father did it |")

# counts instead of "many" and "most"
r("06-sound-and-music.md", "Many players say that the sound frightens them more than the picture. 9 of the 46 Metacritic reviews read and more than 10 posts in the forums praise it, one forum player",
  "The sound is praised by 9 of the 46 Metacritic reviews read and by more than 10 posts in the forums. One forum player")
r("06-sound-and-music.md", "It gives **feedback**, but late or soft: many players did not notice the chime.", "It gives **feedback**, but late and soft: a chime 3 seconds after a solution is easy to miss (our reading).")
r("06-sound-and-music.md", "calm and friendly at first, then a sermon; most players do not understand it, which is the point", "calm and friendly at first, then a sermon; in Swedish, so that few players follow the words (our reading)")
r("01-gameplay.md", "walking to and fro is not needed but many did it in terror", "walking to and fro is not needed (one forum player ran back to the phone for every letter, 2014)")
r("01-gameplay.md", "That is where most people got stuck (see `09-what-players-disliked.md`).", "The last riddle, which joins them, is the most named fault (see `09-what-players-disliked.md`, point 1).")
r("07-controls-and-interface.md", "- Nothing helps the very scared. Several stopped for good.", "- Nothing helps the very scared: 3 of 46 reviews and 5 or more forum posts say that it was too much (see `09-what-players-disliked.md`, point 6).")
r("08-what-players-liked.md", "the blog and many posts retell \"their\" changes.", "the blog and forum posts retell \"their\" changes.")
r("08-what-players-liked.md", "4 of 46 reviews, most early forum posts.", "4 of 46 reviews; the first forum posts of August 2014 speak of it too (not counted).")
r("09-what-players-disliked.md", "7 of 46 reviews, at least 8 forum posts, nearly every press text.", "7 of 46 reviews, at least 8 forum posts, and the press pieces in point 16.")
r("09-what-players-disliked.md", "- **What:** many stop in the middle, some never return. No way to make it softer.", "- **What:** players write that they stopped in the middle or could not finish. No way to make it softer.")
r("09-what-players-disliked.md", "feeling repeated in most later posts.", "the posts of 2015 that mourn it are counted in point 10.")

# picture 033
r("images/index.md", "A broken picture frame on the floor with \"R3\" written on it: the only button help in the game.",
  "A broken picture frame on the floor that carries the button name \"R3\" (GamesRadar guide and port tests); the letters cannot be read at this size. It is the only button help in the game.")

# every fresh idea names its point
f = "11-how-ours-could-be-better.md"
r(f, "you know at once: that is not where I put it.", "you know at once: that is not where I put it. *Keeps 08-5, answers 09-7.*")
r(f, "Good players plan their fear one round ahead.", "Good players plan their fear one round ahead. *Keeps 08-3, answers 09-3.*")
r(f, "A horror game about kindness.", "A horror game about kindness. *Answers 09-11 and 09-17.*")
r(f, "Planning, guilt and fear in one small place.", "Planning, guilt and fear in one small place. *Answers 09-8 and 09-9.*")
r(f, "Fear shared, not halved.", "Fear shared, not halved. *Keeps 08-8 and 08-10, answers 09-5.*")

files = {}
bad = 0
for f, old, new in E:
    if f not in files:
        files[f] = open(base + f, encoding="utf-8", newline="").read()
    t = files[f]
    n = t.count(old)
    if n != 1:
        bad += 1
        print("MISSING" if n == 0 else "TWICE(%d)" % n, f, "::", old[:90])
        continue
    files[f] = t.replace(old, new)
for f, t in files.items():
    open(base + f, "w", encoding="utf-8", newline="").write(t)
print(len(E), "replacements planned,", bad, "failed,", len(files), "files written")
