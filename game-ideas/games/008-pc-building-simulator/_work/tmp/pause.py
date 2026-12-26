import re, sys
sys.stdout.reconfigure(encoding='utf-8')
G = 'D:/Omar Games/games/008-pc-building-simulator/'
R = 'D:/Omar Games/checks/008-1.md'
def rd(p): return open(p, encoding='utf-8', newline='').read()
def wr(p, s): open(p, 'w', encoding='utf-8', newline='').write(s)
done, miss = [], []
def note(ok, label): (done if ok else miss).append(label)
def sub(f, old, new, label):
    s = rd(G + f); ok = old in s
    if ok: wr(G + f, s.replace(old, new))
    note(ok, label)
sub('01-gameplay.md', '10 $ over cost him', '10 $ over got him a one-star rating', 'N102 (10 $ over = a one-star rating) in 01')
sub('03-progression-and-economy.md', 'cost one player a star', 'got one player a one-star rating', 'N102 in 03')
sub('09-what-players-disliked.md', 'one player lost one', 'one player got a one-star rating for it', 'N102 in 09')
sub('09-what-players-disliked.md', 'first small board', 'first Mini-ITX board', 'first Mini-ITX board wording (09 point 3)')
sub('08-what-players-liked.md', '- **How often:** about 117;', '- **How often:** about 90 (an estimate from samples);', 'dream PC figure 117 to about 90 (08 point 2)')
for f in ['00-overview.md', '11-how-ours-could-be-better.md']:
    s = rd(G + f); t = re.sub(r'(?:about )?117(?= (?:of 993|texts|positive))', 'about 90', s)
    if t != s: wr(G + f, t); note(True, 'dream figure repeated in ' + f[:2])
s = rd(G + '09-what-players-disliked.md')
m = re.search(r'^### 4\..*?(?=^### |\Z)', s, re.M | re.S)
ok = False
if m:
    sec = m.group(0)
    r = re.search(r'^- \*\*Reason:\*\*[^\r\n]*', sec, re.M)
    if r and 'PC Games Insider' in r.group(0):
        sec = sec[:r.end()] + ' That this remark explains the complaint is our guess.' + sec[r.end():]
        s = s[:m.start()] + sec + s[m.end():]; ok = True
note(ok, 'guess mark on the reason of 09 point 4')
i = s.find('third bench'); ok = False
if i >= 0:
    e = re.compile(r'\.(?=\s)|$', re.M).search(s, i)
    s = s[:e.end()] + ' A third bench is bought by choice, so its share does not show how far players came.' + s[e.end():]; ok = True
wr(G + '09-what-players-disliked.md', s)
note(ok, 'third-bench share marked as no measure of progress (09)')
n = 0
for f in ['07-controls-and-interface.md', '09-what-players-disliked.md', '12-sources.md']:
    s = rd(G + f); t = s
    t = re.sub(r'[Tt]here is no anti-?aliasing (?:setting|option)', 'PCGamingWiki shows only workarounds for anti-aliasing', t)
    t = re.sub(r'\b([Nn])o (?:setting|option) for anti-?aliasing|\b([Nn])o anti-?aliasing(?: setting| option)?', lambda m: ('Only' if 'N' in (m.group(1), m.group(2)) else 'only') + ' workarounds for anti-aliasing', t)
    if t != s: wr(G + f, t); n += 1
note(n > 0, 'anti-aliasing wording (workarounds only, not "no setting")')
s = rd(G + '12-sources.md')
m = re.search(r'^## 7\b.*?(?=^## |\Z)', s, re.M | re.S); c = 0
if m:
    lines = m.group(0).split('\n')
    for k, L in enumerate(lines):
        if L.startswith('|') and re.search(r'trueachievements|exophase|epic|steamhunters', L, re.I):
            lines[k], x = re.subn(r'(?<=\| )(?:(?:the )?names of the later achievements[^|]*?|the same)(?= \|)', 'nothing (found in Steam guide 1794584293)', L)
            c += x
    s = s[:m.start()] + '\n'.join(lines) + s[m.end():]; wr(G + '12-sources.md', s)
note(c > 0, '12 section 7: %d stale "not found" cells for the achievement names corrected' % c)
rep = rd(R)
nl = '\r\n' if '\r\n' in rep else '\n'
head = rep.index('## Repaired')
body = rep[head:].split(nl)
body = [L for L in body if not (L.startswith('-') and 'samples read' in L)]
body = nl.join(body).rstrip()
body += nl + nl.join([
 '- "How often" figures of 08 and 09: hits were read for the word counts (some before, most after the advisor\'s review, 12 each); changed: thermal paste 62 to 69, wish table recounted, dream PC 117 to about 90.',
 '- PAUSE by the owner (48 %, 25.12. 12:33). All 13 gaps and the small things are mended. Done after the advisor\'s review: ' + '; '.join(done) + '. Memory list recounted: 341 of 341; no old wish figures left.',
 '- Not done: ' + ('; '.join(miss) + '; ' if miss else '') + 'figures that a 12-hit sample puts in doubt were not re-counted (lights 8, probably more; crook 64 and runs badly 96, perhaps lower; beginners 27 in 09 and 01, perhaps higher); "abandoned" (48) and the positive-side counts 82 and 20 were not sampled.']) + nl
wr(R, rep[:head] + body)
print('done:', done); print('missed:', miss)
