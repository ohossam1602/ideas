import io
base = 'D:/Omar Games/games/054-granny/'
def edit(fn, pairs):
    p = base + fn
    s = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (fn, s.count(a), a)
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
edit('01-gameplay.md', [('a line says "Granny is now gone for about 1 minute"', 'a line says how long she is gone, for example "Granny is now gone for 1 minute." (`122`)')])
edit('02-content.md', [('"Places 1 to 5" are the five item sets of version 1.8 in order.', 'Places 1 to 5 are the five item sets of version 1.8 in order.')])
edit('03-progression-and-economy.md', [('- Keep it "free or one honest price".', '- Keep it free, or one honest price.')])
edit('08-what-players-liked.md', [('(February 2019, Brazil, 68 helpful votes)', '(February 2019, Brazil, translated, 68 helpful votes)')])
edit('09-what-players-disliked.md', [('grow by choices ("small house / whole house"), not by weight.', 'grow by choices (a switch: small house or whole house), not by weight.')])
edit('10-similar-games.md', [('That solves "the house is too big".', 'That answers the complaint that the house grew too big.'), ('"see through the enemy\'s eyes" is a strong tool against waiting blind.', 'seeing through the enemy\'s eyes for a moment is a strong tool against waiting blind.')])
edit('11-how-ours-could-be-better.md', [('the hero mumbles one hint ("This has four pins. I saw a round socket upstairs.").', 'the hero mumbles one hint, for example: *This has four pins, and I saw a round socket upstairs.*')])
print('ok')
