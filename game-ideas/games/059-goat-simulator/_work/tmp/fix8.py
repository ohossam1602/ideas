def rep(f, old, new):
    s = open(f, encoding='utf-8').read()
    n = s.count(old)
    if n != 1:
        print('NOT DONE (found %d): %s | %s' % (n, f, old[:60])); return
    open(f, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print('ok', f, old[:40])
f = '08-what-players-liked.md'
rep(f, "\"It's a game that praises you for being a jackass!\" (2019) / \"you never know what to expect around the corner\" style remarks from long-time players.", "\"It's a game that praises you for being a jackass!\" (2019) / \"You will never know what to expect around the corner\" (2015, 12.7 hours played)")
rep(f, "Music is praised now and then (about 20 reviews): the tune \"is simple and sticks in the head\" (translated from Portuguese).", "Music is praised now and then (about 20 reviews): the soundtrack is simple and addictive, you hardly notice it until you are humming it in the shower (translated from Portuguese, 2022).")
rep(f, "| Den of Geek | 4/5 | enjoys licking, towing and tricks |", "| Den of Geek | 4/5 | \"you can lick anything and even pull things around with your tongue, which is hilarious\" |")
