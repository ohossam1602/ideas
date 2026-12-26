import io, sys
EDITS = {
'03-progression-and-economy.md': [
 ('- About 95 of the positive and 8 of the negative texts say: too short for the full price, wait for a sale (own rough count).',
  '- About 65 of the positive and 12 of the negative texts say that the full price is too high (often for the length), or advise to buy on sale (hits of price and sale words read one by one; all 64 negative texts read).'),
 ('A price of about 20 dollars for six to seven hours is accepted, but many players call it a clear bargain only at half of that.',
  'A price of about 20 dollars for six to seven hours is accepted by many, but a good number of players would rather pay the sale price (see above).'),
],
'09-what-players-disliked.md': [
 ('| Technical trouble | about 10 |\n| Price too high, too short | about 9 |\n', '| Price too high, too short | about 12 |\n| Technical trouble | about 10 |\n'),
 ('price or sale named in 109 / 10 (11 of 12 read meant the price),', 'price or sale named in 109 / 10; read one by one, about 65 positive and 12 negative texts call the full price too high or advise to buy on sale;'),
 ('| Film scenes black or crashing | P262, P888 (Linux); N5 |', '| Film scenes black or crashing | P262; P888 (on Linux); N5 |'),
],
'07-controls-and-interface.md': [
 ('- On Linux some film scenes stay black without extra steps (P262, P888).', '- Some film scenes show only black (P262); on Linux they do not play without a workaround, which costs other things (P888).'),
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
