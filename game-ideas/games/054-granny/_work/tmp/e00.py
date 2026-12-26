p = r'D:/Omar Games/games/054-granny/00-overview.md'
s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
rep('| 1.0 | 25 Nov 2017 | house, door escape; 43 MB |\n| 1.1, 1.2 | 3 Jan and 12 Feb 2018 | no list of changes found |\n| 1.3 | 30 Mar 2018 |',
    '| 1.0 | 25 Nov 2017 | house, door escape; 43 MB |\n| 1.1 | 3 Jan 2018 | bigger house, a way to defend yourself (the crossbow, our reading), Easy level |\n| 1.2 | 12 Feb 2018 | Hard level, bonus day, bear traps can be disarmed with dropped items |\n| 1.3 | 30 Mar 2018 |')
rep('(APKPure version pages; content of 1.3 to 1.7 from Newsweek; the iPhone counts differently, its newest is 1.8.6 of 28 November 2026.)',
    '(APKPure version pages with the maker\'s change notes; named rooms of 1.3 to 1.7 from Newsweek; the iPhone counts differently, its newest is 1.8.6 of 28 November 2026.)')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
