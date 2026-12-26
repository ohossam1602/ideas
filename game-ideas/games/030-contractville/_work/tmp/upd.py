import sys
sys.stdout.reconfigure(encoding="utf-8")
p="02-content.md"
s=open(p,encoding="utf-8",newline="").read()
a=s.index("## 6. Vehicles"); b=s.index("## 7. Food and drink")
new="""## 6. Vehicles

19 vehicles can be bought in three shops: the small shop in Port Town, "Lowell auto gallery" in the north of the city and "Regal drives" in the south. Price, fuel and load (places in the trunk) come from a player guide on Steam, updated October 2025; the taxi bonus from the announcement of October 2024.

| Vehicle | Shop | Price | Fuel | Load | Taxi bonus | Also known |
|---|---|---|---|---|---|---|
| Siggo Glide | Port Town | 1,800 | unleaded | 6 | not listed | the red three-wheeler you also get free; tips over |
| Eselante Tennis 84 | Port Town | 9,900 | diesel | 4 | 20 % | |
| Deaxio Louvk | Port Town | 17,000 | diesel | 2 | 20 % | |
| Eselante Tennis 21 | Port Town | 24,000 | diesel | 2 | 40 % | |
| TLO Mango | Port Town | 34,000 | diesel | 36 | 0 % | small truck, colour can be chosen |
| Alba Baboi | Port Town | 36,000 | diesel | 22 | 0 % | "compact and capable" |
| Pulse Cruiser | Lowell | 41,000 | diesel | 14 | 20 % | |
| Lord T3 | Lowell | 64,000 | diesel | 48 | 0 % | transporter |
| E-Car-Go | Lowell | 75,000 | electric | 48 | 0 % | van with 3 levels of 8 shelves |
| Eselante Master Buster | Lowell | 87,000 | diesel | 30 | 60 % | |
| Lord T5 | Lowell | 104,000 | diesel | 112 | 0 % | upper row of boxes |
| Nexus Hatch | Lowell | 122,000 | diesel | 160 | 0 % | big van you can walk into; a player gives top speed 160 and acceleration 100 (October 2025) |
| Kasvorraj-B | Regal | 34,000 | unleaded | 4 | 40 % | |
| Hexawing Ex84 | Regal | 102,000 | electric | 8 | 80 % | first electric car, also the Go Green prize |
| Classport Nimo | Regal | 107,500 | diesel | 4 | 80 % | elegant van |
| Chameleon Runner | Regal | 115,000 | unleaded | 8 | 60 % | |
| Hexawing Mx60 | Regal | 135,000 | unleaded | 8 | 80 % | "elegance meets power" |
| Apex Titan X6 | Regal | 148,000 | unleaded | 18 | 80 % | six wheels |
| Ozen | Regal | 200,000 | unleaded | 1 | 100 % | the fastest |

Cars can be painted and get a number plate text (500 dollars); nothing else can be changed (review, 2026). A car can be sold again, for less than it cost: park it on the yellow area by a car shop and use the screen. Company names on vans are a wish.

"""
s=s[:a]+new+s[b:]
pairs=[
("| Vehicles with a known name | 19 + trailers + hand trolley | announcements |","| Vehicles | 19 in three shops, plus trailers and a hand trolley | announcements, player guide |"),
("| Achievements | 77, of which 74 are listed below | Steam, 2026-12-25 |","| Achievements | 77, all named below | Steam, player guide, 2026-12-25 |"),
("| Car dealers | Port Town open air / city by the beach / north of the city | Alba Baboi / Ozen, Ex84, Titan X6, Mx60 / Nexus Hatch | trailers in two shops, new stock every 2 game days |","| Car dealers | Port Town open air / Regal drives (south of the city, by the beach) / Lowell auto gallery (north of the city) | 19 vehicles (section 6) | trailers in two shops, new stock every 2 game days |"),
("Achievements ask for 10 plots and for all plots; the full number was not found.","There are 21 plots in all (player guide, October 2025); achievements ask for 10 and for all of them."),
("Rewards on the path: tool skins, gemstones, sculptures, tool cabinet, trophy cabinet, T-shirt, trolley, trailer, and as the grand prize a trophy and the electric car Hexawing Ex84.","Rewards on the path: tool skins, gemstones, sculptures, tool cabinet, trophy cabinet, T-shirt, trolley, trailer, and as the grand prize a trophy and the electric car Hexawing Ex84. The path has 14,100 Go Green points and six rewards, one every 2,820; a new mission appears five minutes after one is done (player guide, October 2025)."),
("| Campaign Contract / Propaganda Master | 10 / 250 posters | 8.0 / - |","| Campaign Contract / Propaganda Pro / Propaganda Master | 10 / 100 / 250 posters | 8.0 / - / - |\n| Awareness Advocate | 10 Public Awareness Campaign missions | - |\n| E-Car-Go | buy the electric cargo van | - |"),
("A review names one more condition, \"Complete 10 Public Awareness Campaign mission\"; its title is one of the three we miss.","The names Propaganda Pro, Awareness Advocate and E-Car-Go come from a player guide, not from the Steam page."),
("- The complete skill tree with costs, prices of cars, price and number of all plots.","- The complete skill tree with costs; the price of every plot."),
("- Two of nine names of rental houses; three of 77 achievement names.","- Two of nine names of rental houses."),
("| Tool skills, 5 levels each | bigger area, more speed or less material: brush, mop, glass cleaner, plaster, shovel, demolition, trash bag |","| Tool skills, 5 levels each | bigger area, more speed or less material: brush, mop, glass cleaner, plaster, shovel, demolition, trash bag (at level 5 a bag takes 35 pieces; player guide) |"),
]
for o,n in pairs:
    c=s.count(o)
    if c!=1: print("PROBLEM",p,c,o[:70]); continue
    s=s.replace(o,n)
open(p,"w",encoding="utf-8",newline="").write(s)
print("02 done")
