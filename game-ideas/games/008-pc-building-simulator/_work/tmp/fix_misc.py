import sys
sys.stdout.reconfigure(encoding='utf-8')
base = r'D:\Omar Games\games\008-pc-building-simulator'


def edit(fn, pairs):
    p = base + '\\' + fn
    s = open(p, encoding='utf-8').read()
    for old, new in pairs:
        n = s.count(old)
        assert n == 1, (fn, n, old[:90])
        s = s.replace(old, new)
    open(p, 'w', encoding='utf-8').write(s)
    print(fn, 'ok')


edit('04-art-and-look.md', [(
    "| Failure | blue screen or no start; no picture, note or review speaks of smoke, sparks or a visibly burnt part | |",
    "| Failure | blue screen or no start; no picture or patch note shows smoke, sparks or a burnt part; two reviews speak of smoke (N366, \"the magical blue smoke\" after too much core voltage; P641, a joke about smoke and sparks), which may be a manner of speaking | |")])

edit('11-how-ours-could-be-better.md', [
    ("- **Builds on** 08-13; answers 09-16. PC Building Simulator has no place to keep a finished PC in the career.",
     "- **Builds on** 08-13; answers 09-16. PC Building Simulator lets you store finished PCs in a cupboard (patch 0.9.2.5), but gives no place to show them."),
    ("they age (09-3), tie the hands (\"strings attached\", PC Games Insider), feel like an advert",
     "they age (09-3), tie the hands (\"Licences are great but they come with strings\", the producer to PC Games Insider), feel like an advert"),
])

edit('08-what-players-liked.md', [(
    "- **For a new game:** give a place to *keep* the best works: a shelf, a shop window, a photo mode. This game has none.",
    "- **For a new game:** give a place to *show* the best works: a shelf, a shop window, a photo mode. This game only stores finished PCs out of sight, in a cupboard.")])

edit('12-sources.md', [(
    "how the makers of parts were won, \"strings attached\", why there is no slapstick",
    "how the makers of parts were won, \"Licences are great but they come with strings\", why there is no slapstick")])

edit('images\\index.md', [(
    "The only place in the game with a clock in minutes: real pressure, and a break from the quiet workshop.",
    "A countdown over everything: real pressure, and a break from the quiet workshop (the same timer shows in 066 and 068).")])
