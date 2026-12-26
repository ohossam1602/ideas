def rep(f, old, new):
    s = open(f, encoding='utf-8').read()
    n = s.count(old)
    if n != 1:
        print('NOT DONE (found %d): %s | %s' % (n, f, old[:60])); return
    open(f, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print('ok', f, old[:40])
f = '02-content.md'
rep(f, "six stacks of money for the mafia, hats,", "six stacks of money for the hat shop, hats,")
rep(f, "| Waste of Space | Blue and other ore, money crates, foil machine, shredder, two light swords, tether gun, 3D printer, 36 alien eggs |", "| Waste of Space | Blue and other ore, money crates, foil machine, shredder, two light swords, tether gun, 3D printer, alien eggs to break |")
rep(f, "Red cave with cages and 36 green eggs", "Red cave with cages and green eggs")
rep(f, "34 single parts are needed for all 17. The strongest gun, the \"minifun\", cannot be made, only found in crates.", "The \"minifun\" machine gun is not among the recipes; it is found, mostly in supply crates.")
