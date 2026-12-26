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


edit('07-controls-and-interface.md', [(
    "| Esports and IT Expansions | the difficulty settings, to be changed at any time; for IT also extra tutorials for newcomers | 2021-10-28 |",
    "| Esports and IT Expansions | difficulty settings (timers, hidden goals and more), to be changed at any time; the note of 2021 puts them in this menu; for IT also extra tutorials for newcomers | 2020-10-29 (Esports), 2021-10-28 (IT) |")])

rows_old = ("| Virtual reality | 1 / 9 (N378; P15, P33, P39, P68, P174, P215, P243, P463, P784) |\n"
            "| Laptops to repair or build | 4 / 8 |\n"
            "| Integrated graphics | 13 / 15 |\n"
            "| Playing together | 2 / 8 |\n"
            "| Helpers and staff | 2 / 6 |\n"
            "| Rescue or moving of the customer's data | 3 / 1 (N7, N162, N571; P37) |\n"
            "| Mods | 4 / 7; the makers refused mod support (Namuwiki) |\n"
            "| A shop front or bigger shop, with customers or staff | N371, P174, P199 |\n"
            "| Decorating the first workshop | 3 / 6; came with IT Expansion only for its rooms |\n")
rows_new = ("| Integrated graphics | 13 / 15 |\n"
            "| Laptops to repair or build | 4 / 8 |\n"
            "| Mods | 4 / 7; the makers refused mod support (Namuwiki) |\n"
            "| Virtual reality | 1 / 9 (N378; P15, P33, P39, P68, P174, P215, P243, P463, P784) |\n"
            "| Playing together | 2 / 8 |\n"
            "| Decorating the first workshop | 3 / 6; came with IT Expansion only for its rooms |\n"
            "| Helpers and staff | 2 / 6 |\n"
            "| Rescue or moving of the customer's data | 3 / 1 (N7, N162, N571; P37) |\n"
            "| A shop front or bigger shop, with customers or staff | N371, P174, P199 |\n")
edit('09-what-players-disliked.md', [
    (rows_old, rows_new),
    ("small for most players, a wall for a few.\n",
     "small for most players, a wall for a few. That switches would have spared these players is our guess.\n"),
])

edit('08-what-players-liked.md', [(
    "62 of the positive texts mention thermal paste, many as a joke.",
    "about 69 of the positive texts mention thermal paste (counted by the word in several languages), many as a joke.")])
