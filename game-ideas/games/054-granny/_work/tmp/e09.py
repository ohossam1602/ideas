p = r'D:/Omar Games/games/054-granny/09-what-players-disliked.md'
s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
rep('| Walls missing after the Halloween update | 1 critic, with picture `095` | not known |',
    '| Walls missing after the Halloween update | 1 critic, with picture `095` | not known |\n| Single reports: remote control dead on Extreme, wheel crank lost under a wooden part of the cellar, freeze trap freezing from on top of a table, cogwheel gone through the lift floor | 1 each (October 2024 to July 2026) | open |')
rep('So this "bug" may in part be a missing button (our reading).', 'So this "bug" may in part be a missing button (our reading). One player says it happens only when VSync is on (May 2026).')
rep('On phones the maker mended this in version 1.8 (November 2022); on PC three reviews of 2026 still report it.', 'On phones the maker mended this in version 1.8 (November 2022); on PC three reviews of 2026 still report it. One more says she knows the hiding place without having seen the player get in, mostly on Extreme (October 2024).')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
