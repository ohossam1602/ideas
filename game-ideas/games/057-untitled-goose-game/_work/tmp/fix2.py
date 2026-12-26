def edit(name, pairs):
    s = open(name, encoding='utf-8').read()
    for a, b in pairs:
        n = s.count(a)
        if n != 1:
            print('!! %s: %d times: %s' % (name, n, a[:80]))
            continue
        s = s.replace(a, b)
    open(name, 'w', encoding='utf-8', newline='\n').write(s)
edit('02-content.md', [('"a bit like a fortress" (maker\'s slide, `082-sketch-of-the-pub-with-notes.jpg`)', '"a bit like a fortress" (Jake Strasser in his talk, caption in `082-sketch-of-the-pub-with-notes.jpg`)')])
edit('11-how-ours-could-be-better.md', [
 ('"The baker is soaked" counts whether by hose', 'A goal such as *the baker is soaked* counts whether by hose'),
 ('A slider "camera follows people: off to full" offered at the first start', 'A slider for how much the camera follows people, from not at all to fully, offered at the first start'),
 ('becomes "a fox in a coat"', 'becomes a fox in a coat'),
])
edit('12-sources.md', [('"What came from it" names the main use.', 'The last column names the main use.')])
