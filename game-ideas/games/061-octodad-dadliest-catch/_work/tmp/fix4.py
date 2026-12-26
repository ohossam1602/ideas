import io
def edit(p, a, b):
    s=io.open(p,encoding="utf-8",newline="").read()
    n=s.count(a); print(n, p, a[:60])
    if n==1:
        s=s.replace(a,b); io.open(p,"w",encoding="utf-8",newline="").write(s)
edit("02-content.md",
 "The exact order of tasks and the names of the six ties were not found in text form (looked at Gamer Walkthroughs, Cheat Code Central, PlayStation LifeStyle, PC Gamer news, makers' blog).",
 "The six ties, from a Steam guide (which calls the first Short \"Date Night\"): in Dad Romance Brick House (stuck to the side of the stove), Cheesey Checker (under the family's table, behind Scarlet) and Pizza Pie (in the pot, once stirring has thrown the spoon out); in Medical Mess Lime Time (bottom drawer of the filing cabinet at the nurses' station), Boo Boo (at the back of a cupboard with drips and bandages in the prep room) and Bones (lie down under the switched-on X-ray machine). The exact order of tasks was not found in text form (looked at Gamer Walkthroughs, Cheat Code Central, PlayStation LifeStyle, PC Gamer news, makers' blog).")
edit("02-content.md",
 "| Shorts | 3 + 3 ties | names not found |",
 "| Shorts | Brick House, Cheesey Checker, Pizza Pie; Lime Time, Boo Boo, Bones | first three in Dad Romance, last three in Medical Mess (Steam guide) |")
edit("02-content.md",
 "The list puts it between two wedding achievements, so guess: knock over a row there | 1 (guess) |",
 "knock down a whole row of pillars from its start with a pillar that is already down; reload the checkpoint if it fails (Steam guide) | 1 |")
edit("07-controls-and-interface.md",
 "The tie list shows the chosen tie large (`101-menu-ties-list.jpg`);",
 "The tie list shows the chosen tie large (`101-menu-ties-list.jpg`), and picking one puts it on; the worn one is written in red (Steam guide);")
edit("12-sources.md",
 "| https://www.148apps.com/octodad-dadliest-catch/octodad-dadliest-catch-tips-and-tricks-to-keep-up-the-ruse/ | touch controls |",
 "| https://www.148apps.com/octodad-dadliest-catch/octodad-dadliest-catch-tips-and-tricks-to-keep-up-the-ruse/ | touch controls |\n| https://steamcommunity.com/sharedfiles/filedetails/?id=3391390233 (Steam guide \"All Octodad Achievements & Ties\", by a player) | the six ties of the two Shorts, how to get Domino Dynamo, wearing ties |")
edit("12-sources.md",
 "| venturebeat.com, steamcommunity.com (single guides and threads) | asked us to pause each time they were tried | the VentureBeat review and Steam guides on ties and achievements, which may name the ties of the two Shorts |",
 "| venturebeat.com, steamcommunity.com (single guides and threads) | asked us to pause, on the Steam side all but once | the VentureBeat review, further Steam guides and the discussion threads |")
