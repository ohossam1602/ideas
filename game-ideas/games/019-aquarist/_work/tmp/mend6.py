import io
p='D:/Omar Games/games/019-aquarist/12-sources.md'
s=io.open(p,encoding='utf-8').read()
def rep(old,new):
    global s
    assert s.count(old)==1,old[:70]
    s=s.replace(old,new)
rep('| https://www.metacritic.com/game/aquarist/critic-reviews/?platform=playstation-4 | 2026-12-25 | PS4: one test, 28 |\n',
'''| https://www.metacritic.com/game/aquarist/critic-reviews/?platform=playstation-4 | 2026-12-25 | PS4: one test, 28 |
| https://www.metacritic.com/game/aquarist/critic-reviews/?platform=nintendo-switch | 2026-12-25 | Switch: five tests, extracts |
| https://moviesgamesandtech.com/2023/05/26/review-aquarist/ | 2026-12-25 | Xbox test in full, 6 of 10: controls, time before opening, music, looks |
| https://moviesgamesandtech.com/2024/04/07/review-aquarist-2/ | 2026-12-25 | PC test in full, 9 of 10: the loop, uneven loudness, who fights whom is not explained |
| https://www.tech-gaming.com/indiego-30/ | 2026-12-25 | Xbox test in full (70): wiping algae, badly marked items, easy jazz, over eighty kinds of fish at that time; the writer met developers at Digital Dragons 2023 |
| https://www.xboxaddict.com/Staff-Review/14859/Aquarist.html | 2026-12-25 | only the farewell page of the closed site |
''')
rep('| https://store.steampowered.com/app/703080/?cc=us&l=english | 2026-12-25 | Planet Zoo: marks, price (for comparison only) |\n',
'''| https://store.steampowered.com/app/703080/?cc=us&l=english | 2026-12-25 | Planet Zoo: marks, price (for comparison only) |
| https://store.steampowered.com/app/1425780/?cc=us&l=english | 2026-12-25 | Fishkeeper, not yet out: features, languages |
| https://www.moddb.com/games/fishkeeper | 2026-12-25 | Fishkeeper: Kickstarter trailer of April 2021, plans |
| https://play.google.com/store/apps/details?id=com.idleif.abyssrium&hl=en&gl=US | 2026-12-25 | Tap Tap Fish AbyssRium: downloads, mark, description |
| https://play.google.com/store/apps/details?id=com.ldw.fishtycoon2&hl=en&gl=US | 2026-12-25 | Fish Tycoon 2: downloads, mark, description, one player review |
| https://play.google.com/store/apps/details?id=com.playrix.fishdomdd.gplay&hl=en&gl=US | 2026-12-25 | Fishdom: downloads, mark, description |
''')
rep('| missing | Xbox test in full (address was guessed); extract on Metacritic was read |','| missing | nothing: the test was found later under another address (tech-gaming.com/indiego-30) |')
rep('| missing | PC test in full (address was guessed); extract on Metacritic was read |','| missing | nothing: the test was found later under another address (review-aquarist-2) |')
rep('| Interviews with the makers | press and search; only answers to reviews and news posts were found |','| Interviews with the makers | press and search; only answers to reviews and news posts were found (a Tech-Gaming writer met developers at Digital Dragons 2023 but printed no interview) |')
i=s.index('**Search engine:**'); 
s=s[:i]+'**Search engine:** the search budget shared by all teams was used up for part of the work. No search and no page gave the size of the team, the Kickstarter sum or an interview with the makers. We also went on with addresses named on the pages themselves. A few tests in small magazines may exist that we have not seen.\n'
io.open(p,'w',encoding='utf-8',newline='\n').write(s)
