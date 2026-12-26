base = 'D:/Omar Games/games/054-granny/'
def edit(fn, pairs):
    p = base + fn
    s = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (fn, s.count(a), a)
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
edit('09-what-players-disliked.md', [('- **What exactly:** Steam has no achievements, no playing together, no workshop.', '- **What exactly:** Steam has no achievements (the Android version got sixteen in May 2026), no playing together, no workshop.')])
edit('10-similar-games.md', [('| Goals after the first win | Evil Nun, Scary Teacher | missing |', '| Goals after the first win | Evil Nun, Scary Teacher | missing on PC; sixteen Android achievements since May 2026 |')])
print('ok')
