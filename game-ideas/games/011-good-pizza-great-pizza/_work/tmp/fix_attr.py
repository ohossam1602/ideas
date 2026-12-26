import io, sys
sys.stdout.reconfigure(encoding='utf-8')
def rep(f, old, new, count=1):
    s = io.open(f, encoding='utf-8', newline='').read()
    c = s.count(old)
    if c < 1:
        print('MISS', f, old)
        return
    s = s.replace(old, new) if count == 0 else s.replace(old, new, count)
    io.open(f, 'w', encoding='utf-8', newline='').write(s)
    print('ok', f, c)
rep('00-overview.md', '"Just one more day": the next topping', '"Just one more day" (P281): the next topping')
rep('01-gameplay.md', 'has an "undo" for adverts (P420)', 'has an undo upgrade, paid for with adverts (P420)')
rep('07-controls-and-interface.md', '"undo" upgrade, limited by watching adverts', 'undo upgrade, limited by watching adverts')
rep('05-story-and-characters.md', 'the "evil" pizzeria opposite', 'the "evil" pizzeria opposite (translated)')
rep('06-sound-and-music.md', '"shlap shlap shlap" (P516, Turkish)', '"şlap şlap şlap" (P516, Turkish)')
rep('08-what-players-liked.md', 'shlap shlap shlap', 'şlap şlap şlap', 0)
rep('07-controls-and-interface.md', '"a short ad from our sponsor" in the news, sentences', '"a short ad from our sponsor" in the news (P718), sentences')
rep('09-what-players-disliked.md', 'gems and "phone game" (N759', 'gems and a phone-game feel (N759')
rep('11-how-ours-could-be-better.md', 'space for "done"', 'space for finishing')
