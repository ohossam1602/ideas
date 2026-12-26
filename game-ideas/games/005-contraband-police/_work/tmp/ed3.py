import io
def edit(p,pairs):
    s=io.open(p,encoding="utf-8").read()
    for a,b in pairs:
        assert s.count(a)==1,(p,a[:70],s.count(a))
        s=s.replace(a,b)
    io.open(p,"w",encoding="utf-8",newline="\n").write(s)
edit("01-gameplay.md",[
("| Crowbar, hammer, baton (blunt) | bumpers, crates, plaster animals, batteries |","| Crowbar, baton (blunt) | wings, bumpers, crates, plaster animals, batteries |"),
("| Pitchfork | hay, straw, gravel |","| Pitchfork | hay and gravel (GamesCreed); one player's guide says it is needed only to pierce tyres |"),
("Around ten cars a day when the road is fully improved (P89 to P110).","Around ten cars a day when the road is fully improved (P162)."),
])
edit("02-content.md",[
("| Pitchforks | piercing tyres only |","| Pitchforks | tyres (guide); also hay and gravel (GamesCreed) |"),
("prices of single tools, prices of most upgrades,","prices of most upgrades,"),
("(that these are exactly the ten is a guess).","(that these are exactly the ten is a guess). A part can only be upgraded once a certain rank is reached (P92, translated from Russian)."),
])
edit("03-progression-and-economy.md",[
("| Knife / submachine gun / rifle / biggest lorry | 100 / under 1,400 / 2,800 / about 4,000 | P121, N110, N187 |",
 "| Tools at Vlad's | 8 to 100 each (all listed in `02-content.md`, section 9) | Steam guide 2949105071 |\n| Submachine gun / rifle / sniper rifle / biggest lorry | 1,300 / 2,000 / 2,800 / about 4,000 | Steam guide 2949105071; N110 (the 2,800 gun), N187 |"),
("| Police transport | about 500 (P63, N110) | |","| Police transport | 500 (guide; P63, N110 say about the same) | |"),
("(pictures `078` and `077`.) A fully built post","(pictures `078` and `077`.) A guard upgraded to level 2 costs twice his first wage, to level 3 three times (Steam guide 2949105071). A fully built post"),
("- The same drives every evening: Labor Camp, Police Base, Vlad, home. About 45 of the 960 negative reviews we read name these trips as the main annoyance.",
 "- The same drives every evening: Labor Camp, Police Base, Vlad, home. About 45 of the 960 negative reviews we read name these trips as the main annoyance. Fast travel reached the campaign on 14 December 2023 (Steam news), so the earliest reviews had to drive all of it."),
])
edit("09-what-players-disliked.md",[
("- **For a new game:** let every hired person take one chore off you, visibly and with small mistakes of his own. Leaving the post should be a treat, not a duty.",
 "- **What changed:** since 14 December 2023 the campaign has fast travel (Steam news), which shortens the drives; the wish for a helper who does the errands still comes in 2025 (N755).\n- **For a new game:** let every hired person take one chore off you, visibly and with small mistakes of his own. Leaving the post should be a treat, not a duty."),
])
print("ok")
