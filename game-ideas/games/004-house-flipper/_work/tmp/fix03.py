# -*- coding: utf-8 -*-
import io

def edit(p, a, b):
    s = io.open(p, encoding='utf-8').read()
    assert s.count(a) == 1, (p, repr(a[:60]))
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s.replace(a, b))

p = '03-progression-and-economy.md'
edit(p, u"| Houses: 22,478 to 626,580 |",
        u"| Houses: 22,478 to 626,580 in the main game; with add-ons from 14,260 (an empty farm plot) to 861,314 (in euros, bloxodes.com) |")
edit(p, u"| Meaning | You could buy a house at once, but then nothing is left for paint. PC Gamer (2018) fell into this trap and had to sell its office furniture | PC Gamer |",
        u"| Meaning | By the wiki's PC prices the Camping Bungalow is just within reach at once, but then nothing is left for paint; on the Switch screen above even the cheapest house shown costs more than the balance. PC Gamer (2018) fell into this trap and had to sell its office furniture | PC Gamer |")
print('ok')
