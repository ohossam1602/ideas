BASE = 'D:/Omar Games/games/007-fast-food-simulator/'
def load(f):
    raw = open(BASE + f, 'rb').read()
    bom = raw.startswith(b'\xef\xbb\xbf')
    return raw.decode('utf-8-sig').replace('\r\n', '\n'), bom
def save(f, t, bom):
    open(BASE + f, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + t.replace('\n', '\r\n').encode('utf-8'))
def rep(t, old, new, f):
    assert t.count(old) == 1, (f, old, t.count(old))
    return t.replace(old, new)

K = 'keyword hits, not read'
f9 = '09-what-players-disliked.md'
t, bom = load(f9)
for old, new in [
    ('- **How often:** 167 negative, 102 positive texts.', '- **How often:** 167 negative, 102 positive texts (word search: %s).' % K),
    ('further ones have 182 (a request for a real artist for the thumbnails), 174 (a side remark in a long text), 135, 115 and 107.', 'further ones have 182 (a request for a real artist for the thumbnails), 174 (a side remark in a long text), 135, 115 and 107. The 60 is a word search (%s).' % K),
    ('- **How often:** 104 negative texts talk about levels or unlocks.', '- **How often:** 104 negative texts contain a word for level or unlock (%s).' % K),
    ('- **How often:** 152 negative texts mention price or value.', '- **How often:** 152 negative texts contain a word for price or value (%s).' % K),
    ('- **How often:** 43 negative and 30 positive texts, in every language;', '- **How often:** 43 negative and 30 positive texts (word search: %s), in several languages;' % K),
    ('- **How often:** 28 negative, 45 positive texts mention the menu;', '- **How often:** 28 negative, 45 positive texts contain a word for the menu (%s);' % K),
    ('- **How often:** 22 negative and 27 positive texts;', '- **How often:** 22 negative and 27 positive texts (word search: %s);' % K),
    ('- **How often:** 19 negative, 13 positive texts.', '- **How often:** 19 negative, 13 positive texts (word search: %s).' % K),
    ('- **How often:** 13 negative, 10 positive texts;', '- **How often:** 13 negative, 10 positive texts (word search: %s);' % K),
    ('- **How often:** 32 negative, 21 positive texts.', '- **How often:** 32 negative, 21 positive texts (word search: %s).\n- **Why:** in a public lobby strangers can order, throw things away and spend the money, and hosts answer by kicking at once (players).' % K),
    ('- **How often:** 9 negative and 16 positive texts are about music, about ten more about voices or a "dead" silent world.', '- **How often:** 9 negative and 16 positive texts contain a word for music (%s); about ten more are about voices or a "dead" silent world.' % K),
    ('- **How often:** 24 negative, 21 positive texts.', '- **How often:** 24 negative, 21 positive texts (word search: %s).' % K),
    ('- **How often:** 14 negative texts mention the open world.', '- **How often:** 14 negative texts mention the open world (word search: %s).' % K),
    ('- **How often:** 10 negative, 9 positive texts.', '- **How often:** 10 negative, 9 positive texts (word search: %s).' % K),
    ('- **How often:** about 30 negative texts contain words like lifeless, generic or asset.', '- **How often:** about 30 negative texts contain words like lifeless, generic or asset (%s).' % K),
    ('the monitors are the only list of open orders in the kitchen, and they show few cards at once.', 'in the kitchen the monitors are the list of open orders, and they show only a few cards at once.'),
    ('the tutorial covers only the start; machines that come with later levels get no lesson in play.', 'the tutorial covers only the start; machines that come with later levels get nothing beyond a yellow note with a film.'),
]:
    t = rep(t, old, new, f9)
# table note
i = t.index('| 10 to 20 | see below | under 5 % each |')
j = t.index('\n', i)
t = t[:j+1] + '\nFigures are word-search hits (keyword hits, not read) unless marked "by reading".\n' + t[j+1:]
t = t.replace('- **Reason:**', '- **Why:**').replace('- **Reason (partly guess):**', '- **Why (partly guess):**')
save(f9, t, bom)

f8 = '08-what-players-liked.md'
t, bom = load(f8)
t = rep(t, '139 positive texts talk about levels or unlocks; about 15 praise the steady supply outright.', '139 positive texts contain a word for level or unlock (keyword hits, not read); about 15 praise the steady supply outright.', f8)
t = t.replace('- **Reason:**', '- **Why:**').replace('- **Reason (partly guess):**', '- **Why (partly guess):**')
save(f8, t, bom)
print('ok')
