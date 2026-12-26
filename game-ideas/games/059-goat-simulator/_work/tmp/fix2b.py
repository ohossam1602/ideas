def rep(f, old, new):
    s = open(f, encoding='utf-8').read()
    n = s.count(old)
    if n != 1:
        print('NOT DONE (found %d): %s | %s' % (n, f, old[:60])); return
    open(f, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print('ok', f, old[:40])
f = '02-content.md'
rep(f, "| Bodyguards, police | City Bay, PAYDAY | Shoot or throw you into prison |", "| Police | PAYDAY, Waste of Space | Attack when they catch you; in PAYDAY they put you in a cell |\n| Bodyguards | GoatZ | Attack when you enter their area |")
rep(f, "| Eight kinds of zombies | GoatZ | Runner, bone thrower, exploding one, tracker and so on |", "| Eight kinds of zombies | GoatZ | Ordinary ones, spitting ones, zombie goats that charge, animal zombies, naked men who steal weapons, bodyguard zombies, later ghost versions (official wiki) |")
f = '01-gameplay.md'
rep(f, "choose one of five classes (Tank, Rouge, Magician, Hunter, Microwave), and see", "choose one of five classes (Tank, Rouge, Magician, Hunter, Microwave) or none, and see")
