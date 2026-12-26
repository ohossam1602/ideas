def edit(name, pairs):
    s = open(name, encoding='utf-8').read()
    for a, b in pairs:
        n = s.count(a)
        if n != 1:
            print('!! %s: %d times: %s' % (name, n, a[:80]))
            continue
        s = s.replace(a, b)
    open(name, 'w', encoding='utf-8', newline='\n').write(s)
s = open('10-similar-games.md', encoding='utf-8').read()
i = s.index('**What players themselves compare it with**')
j = s.index('\n', i)
s = s[:i] + ('**What players themselves name** (word search over the 1,919 Steam reviews read, every hit then read in context; these are mentions, most of them comparisons): Neighbours from Hell 16 texts (10 unhappy, 6 happy; mostly as the older game of the same kind), Goat Simulator 14, Hitman 10, Metal Gear 5, Tom and Jerry or Looney Tunes 5, It Takes Two or Moving Out 4 (in talk about two players). The studio\'s own Big Walk is named 5 times, twice only in December 2026 anger.') + s[j:]
s = s.replace('For scale: Untitled Goose Game has 95% positive of about 25,900 Steam reviews and Metacritic 79 on PC, 81 on Switch.',
              'For scale: Untitled Goose Game has 95% positive of about 25,900 Steam reviews in all languages (the figures above count English reviews only) and Metacritic 79 on PC, 81 on Switch.')
open('10-similar-games.md', 'w', encoding='utf-8', newline='\n').write(s)
