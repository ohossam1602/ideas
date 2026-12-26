# -*- coding: utf-8 -*-
import io

def edit(p, a, b):
    s = io.open(p, encoding='utf-8').read()
    assert s.count(a) == 1, (p, repr(a[:60]))
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s.replace(a, b))

edit('00-overview.md',
     u"| Achievements | 96 on Steam. About 26 belong to the main game, the rest needs add-ons: a player who had finished the main game to 100 % in November 2022 stood at 27 of 73 | Steam; player review N512; list in `02-content.md` |",
     u"| Achievements | 96 on Steam. 23 belong to the main game and 3 to the free Apocalypse add-on, the other 70 to paid add-ons: a player who had finished the main game to 100 % in November 2022 stood at 27 of 73 | Steam; a player's guide (2026); player review N512; list in `02-content.md` |")

edit('03-progression-and-economy.md',
     u"Sources: GP, TG, pictures 015 to 017. Where a cell only says \"faster\", the exact number was not found.",
     u"Sources: GP, TG, pictures 015 to 017. Where a cell only says \"faster\", the exact number was not found. The Dine Out add-on puts recipes into the tree as well: a player's guide (2026) says that 20 of its 31 recipes are opened with skill points and 11 are found hidden in its jobs.")
print('ok')
