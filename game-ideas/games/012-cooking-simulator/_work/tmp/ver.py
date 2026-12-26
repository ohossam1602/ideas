def edit(p,pairs):
    s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        if s.count(a)!=1: print('MISMATCH',p,s.count(a),a[:60]); continue
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8',newline='').write(s); print('ok',p)
edit('02-content.md',[("(game versions 5.1 to 6.0, read 2026-12-25)","(game versions 4.0.49 to 6.0.14, read 2026-12-25; the game has stood at 7.7.0 since 2026-11-05, so what is newer comes from the patch notes on Steam and may be incomplete)")])
edit('01-gameplay.md',[
 ("(game versions 4.0 to 5.2)","(game versions 4.0 to 6.0)"),
 ("Each food has a smallest piece (strawberry 3 g, red pepper 10 g, beef chuck 25 g): aim below it and the food rolls out from under the knife (fan wiki) |",
  "Each food has a smallest piece: aim below it and the food rolls out from under the knife (fan wiki; older versions: red pepper 10 g, beef chuck 25 g). On 2026-03-27 cutting was rebuilt so that a piece weighs what its shape shows; soon after, the smallest piece went down for strawberry and scallion greens (4 to 2 g) and garlic (4 to 3 g) (Steam news, April 2026) |"),
])
edit('07-controls-and-interface.md',[
 ("All keys can be changed: first version 2019-07-25, seven weeks after release; complete set with side buttons of the mouse since 2026-08-13.",
  "The table shows the keys as the fan wiki and the key hints in the pictures gave them; most of these are older than patch 7.5.0 of 2026-08-13, which overhauled the PC controls, and the new default layout was not found (Steam news). All keys can be changed: first version 2019-07-25, seven weeks after release; complete set with side buttons of the mouse since 2026-08-13."),
 ("(read from Switch and Xbox pictures; the full list was not found). Steam marks it as partial support",
  "(read from Switch and Xbox pictures, older than the rework of 2026-08-13; the full list was not found). Steam marks it as partial support"),
])
