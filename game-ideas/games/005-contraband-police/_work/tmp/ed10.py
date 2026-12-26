import io
def edit(p,pairs):
    s=io.open(p,encoding="utf-8").read()
    for a,b in pairs:
        assert s.count(a)==1,(p,a[:70],s.count(a))
        s=s.replace(a,b)
    io.open(p,"w",encoding="utf-8",newline="\n").write(s)
edit("03-progression-and-economy.md",[
("| Sale of the game | 19.99 USD at release with 10 to 12 % launch discount, 29.99 USD since February 2024; the reason given was the larger game |",
 "| Sale of the game | 19.99 USD at release with a 12 % launch discount (raised from 8 and 10 % by a wish-list challenge; Steam news, 2023-02-28 to 03-06), 29.99 USD since February 2024; the reason given was the larger game |"),
("| Bundles | with other PlayWay titles: Car Mechanic Simulator, Crime Scene Cleaner, Thief Simulator, Recycling Center Simulator, Laundry Store Simulator (39.99 to 54.99 USD), and Quarantine Zone (P809) |",
 "| Bundles | PS Store: with Car Mechanic Simulator 2021, Crime Scene Cleaner, Thief Simulator, Recycling Center Simulator or Laundry Store Simulator (39.99 to 54.99 USD); Steam: 60 bundles, among them with Cheap Car Repair and with Quarantine Zone: The Last Check, a Devolver Digital game (store pages; P809) |"),
("5. The state lottery in the newspaper (ticket 100 dollars) is **not for ours**. A clean replacement: a public savings fund for a new school, or a raffle without stake among visitors as a story joke only.",
 "5. The state lottery in the newspaper (ticket 100 dollars) is **not for ours**. A clean replacement: a riddle of the week in the newspaper, with no stake (as in `11`)."),
])
print("ok")
