# -*- coding: utf-8 -*-
import io
p = 'tmp/mk12.py'
s = io.open(p, encoding='utf-8').read()

def rep(a, b):
    global s
    assert s.count(a) == 1, repr(a[:60])
    s = s.replace(a, b)

rep("        if 'appreviews' in u: return 'review totals: ' + who\n",
    "        if 'appreviews' in u: return 'gave back the store front page instead of totals; nothing used (' + who + ')'\n")
rep("        ('guides', 'list of player guides (titles only; no guide page was read)'),\n",
    "        ('filedetails/?id=3372967144', 'guide of a player (2024): the ten Dine Out achievements and their rules'),\n"
    "        ('filedetails/?id=3710488509', 'guide of a player (2026): all achievements with tasks, the ten Dine Out jobs and their dishes, the 31 recipes'),\n"
    "        ('guides', 'list of player guides (two of them were then read)'),\n")
rep("    '| trueachievements.com, fandomwire.com, store.epicgames.com, exophase.com, keengamer.com, bonusstage.co.uk | refused | the achievement names of the Dine Out add-on, one review each |',\n",
    "    '| trueachievements.com, fandomwire.com, store.epicgames.com, exophase.com, keengamer.com, bonusstage.co.uk | refused | achievement lists (the names were found in other guides), one review each |',\n")
rep("    '| destructoid.com (recipes article) | refused (403) | the names of the 30 dishes of Dine Out |',\n",
    "    '| destructoid.com (recipes article) | refused (403) | about half of the dish names of Dine Out |',\n")
rep("    '| steamcommunity.com guide pages | asked for a pause | the two full achievement guides and the buyer guide |',\n",
    "    '| steamcommunity.com guide pages | asked for a pause at first | the two achievement guides were read later the same day; the buyer guide was not read (limit of two guides) |',\n")
rep("about 30 dish names of Dine Out", "about half of the dish names of Dine Out")
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
