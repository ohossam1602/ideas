import io, sys
EDITS = {
'09-what-players-disliked.md': [
 ('price or sale named in 109 / 10; read one by one, about 65 positive and 12 negative texts call the full price too high or advise to buy on sale;',
  'price or sale named in 109 / 10. Read one by one, about 65 positive texts call the full price too high or advise to buy on sale; of the negative texts about 11 do (N2, N4, N5, N8, N20, N24, N44, N46, N53, N56, N61; taken from reading the negative texts, not only from the word hits).'),
 ('| Price too high, too short | about 12 |', '| Price too high, too short | about 11 |'),
],
'03-progression-and-economy.md': [
 ('About 65 of the positive and 12 of the negative texts say', 'About 65 of the positive and 11 of the negative texts say'),
 ('(hits of price and sale words read one by one; all 64 negative texts read).', '(hits of price and sale words read one by one, and the negative texts read, long ones only at start and end).'),
],
'01-gameplay.md': [
 ('two more sources call it costly;', 'P46, N3 and Indie Games Devel call it costly too;'),
],
}
bad, out = [], {}
for name, edits in EDITS.items():
    text = io.open(name, encoding='utf-8', newline='').read()
    for old, new in edits:
        n = text.count(old)
        if n != 1:
            bad.append('%s: %d times: %s' % (name, n, old[:80]))
        text = text.replace(old, new)
    out[name] = text
if bad:
    print('NOTHING WRITTEN'); print('\n'.join(bad)); sys.exit(1)
for name, text in out.items():
    io.open(name, 'w', encoding='utf-8', newline='').write(text); print('written', name)
