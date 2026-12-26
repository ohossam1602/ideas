def rep(f, old, new):
    s = open(f, encoding='utf-8').read()
    n = s.count(old)
    if n != 1:
        print('NOT DONE (found %d): %s | %s' % (n, f, old[:60])); return
    open(f, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print('ok', f, old[:40])
f = '00-overview.md'
rep(f, "| Camera | Free third-person camera behind the goat; first person only in the space ship cockpit |", "| Camera | Free third-person camera behind the goat; the Waste of Space ship is flown from a cockpit view |\n| Length | No ending. Players write of 2 to 10 hours for the fun part and 18 to 40 hours for all 127 achievements with the add-ons; median playtime when writing a review 1.8 hours (bad) and 5.6 hours (good), from 1,099 and 1,000 Steam reviews (2026-12-25) |")
f = '01-gameplay.md'
rep(f, "| Golden goat trophies | Small golden statues, 30 on each of the first two maps, walked over to collect them | New goat forms at 5, 10, 20 and 30 |", "| Golden goat trophies | Small golden statues, 30 on each of the first two maps, walked over to collect them | New goat forms: GoatVille at 5, 10, 20 and 30; City Bay at 10, 20 and 30 |")
rep(f, "see `09-what-players-disliked.md`, point 12.", "see `09-what-players-disliked.md`, point 8.")
rep(f, "Task: \"Jump over an obstacle\" (`images/001-goatville-start-remastered.jpg`)", "Task: \"Jump over an obstacle\" (the start spot as the Remastered version draws it: `images/001-goatville-start-remastered.jpg`)")
