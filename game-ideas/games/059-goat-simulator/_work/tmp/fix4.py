def rep(f, old, new):
    s = open(f, encoding='utf-8').read()
    n = s.count(old)
    if n != 1:
        print('NOT DONE (found %d): %s | %s' % (n, f, old[:60])); return
    open(f, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print('ok', f, old[:40])
f = '04-art-and-look.md'
rep(f, "torches and coloured windows in the throne hall (`102`)", "torches, tall windows and a red carpet in the throne hall (`102`)")
rep(f, "| Night | Only in add-on or event maps (`048`, `060`, `059-church-at-sunset.jpg`) |", "| Dusk and night | Only in add-on or event maps: winter night (`048`), Halloween night (`060`), GoatZ sunset (`059-church-at-sunset.jpg`) |")
rep(f, "- **Scale:** a compact toy town: from one roof the whole map is visible (`016-view-down-from-the-crane.jpg`).", "- **Scale:** a compact town: from the crane you look straight down on roofs, the road and the trees (`016-view-down-from-the-crane.jpg`).")
rep(f, "- First person only in the space ship cockpit (`077-space-ship-cockpit.jpg`).", "- The Waste of Space ship is flown from a cockpit view (`077-space-ship-cockpit.jpg`).")
rep(f, "- **Characters** are mostly one skeleton with swapped looks. The 15 townspeople reuse a few bodies with other clothes; goat forms swap the whole mesh (penguin, giraffe, microwave on legs, baguette, flamingo, `095`) or add a prop (halo, horns, jetpack, shopping cart).", "- **Characters:** the townspeople come in 15 named models (see `05`). Goat forms swap the whole body (dinosaur, giraffe, elephant, microwave on legs, baguette, flamingo, cow, egg: `095`) or add a prop (halo, horns, jetpack, shopping cart).")
rep(f, "| The goat | Simple walk and jump cycles; several players call the animation weak or odd when she runs sideways, yet say it works |", "| The goat | Plain walk and jump. One player finds the animation clunky and annoying (Steam, 2019), another calls it awkward by design and part of the fun (Steam, 2025) |")
rep(f, "| Vehicles and props | Cars drive fixed routes; parked ones burst at a touch |", "| Vehicles and props | Some cars drive around town; a hit can blow a car up |")
