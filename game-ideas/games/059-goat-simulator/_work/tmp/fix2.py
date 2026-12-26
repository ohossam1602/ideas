def rep(f, old, new):
    s = open(f, encoding='utf-8').read()
    n = s.count(old)
    if n != 1:
        print('NOT DONE (found %d): %s | %s' % (n, f, old[:60])); return
    open(f, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print('ok', f, old[:40])
rep('00-overview.md', "Switch: Nintendo's own store pictures show a second player joining and a two-part screen, while the official wiki says the Switch version has no split screen. No online play |", "2 on Nintendo Switch (Nintendo's store page: \"Up to 2 players in split-screen\"; the wiki's claim that the Switch version has none is wrong). No online play |")
