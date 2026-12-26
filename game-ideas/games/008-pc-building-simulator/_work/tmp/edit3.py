import glob
def load(n):
    p=glob.glob(n+'-*.md')[0]; return p, open(p,encoding='utf-8',newline='').read()
def save(p,t): open(p,'w',encoding='utf-8',newline='').write(t)
def block(t,start,end,new):
    i=t.index(start); j=t.index(end,i)
    return t[:i]+new+t[j:]
def line(t,startswith,new):
    ls=t.split('\n'); k=[i for i,l in enumerate(ls) if l.startswith(startswith)]
    assert len(k)==1,(startswith,len(k)); ls[k[0]]=new; return '\n'.join(ls)

# ---- 01
p,t=load('01')
t=line(t,'| Power | sum of watts','| Power | sum of watts against the supply; too little gives blue screens or no start. The players\' calculator counts 30 W plus the processor plus the card or cards |')
t=line(t,'| Speed | 3DMark points','| Speed | 3DMark total = 1 / (0.85 / graphics points + 0.15 / processor points), rounded down (program text of the players\' calculator, see 12; picture `097-3dmark-result-with-both-scores.jpg`: 7,984 and 8,391 give 8,042). The often told sum graphics x 0.85 + processor x 0.15 (PCWorld 2018-03-31, Namuwiki) is wrong by up to about 1,000 points when the two parts are far apart: card 6,896 with processor 2,129 gives 5,162, not 6,181. Memory counts through speed and number of sticks, not size (calculator; Namuwiki) |')
t=t.replace('\n**Not simulated:**','''
**Worked examples** (our own calculation with the calculator's formulas and part data of version 1.15.3):

| Change | Result |
|---|---|
| Ryzen 5 1400, one memory stick at 2,133 MHz | 3,273 processor points |
| the same with two sticks (second memory channel) | 3,543 |
| two sticks at 2,666 / at 3,200 MHz | 3,716 / 3,890 |
| ASUS Strix GTX 1070 OC as delivered | 5,749 graphics points |
| the same with +100 MHz core / +100 MHz memory | 6,001 / 5,839 |
| two equal cards (205 cards that allow it: 131 SLI, 74 CrossFire) | 1.84 times the graphics points on average (0.83 to 2.21) |

A player cannot see these formulas. The game shows the result, a list that ranks parts, and "Will it run?".

**Not simulated:**''',1)
save(p,t)

# ---- 02
p,t=load('02')
new='''## 7. PC parts

"Over 1,000 parts" (Windows Central, August 2019). The data of the last version (1.15.3), taken from a players' calculator (see 12), hold in six groups alone **1,395 parts**: 126 processors, 316 graphics cards, 145 mainboards, 341 memory sets, 340 cases and 127 drives (without the 1,714 parts of the unofficial mod). Coolers, fans, power supplies, water loop parts, cables and peripherals come on top; their number was not found. Shop prices: processors 40 to 3,990 $, graphics cards 75 to 2,000, mainboards 85 to 2,000, memory 20 to 840, cases up to 700, drives 20 to 750. A used part is worth about one third of its price.

Below: every group, its rule, and examples with the level at which the career unlocks them. Levels for cases, processors, mainboards, memory, drives and graphics cards are from the data of 1.15.3; the others are from the patch note that brought the part and may have moved in a later balance pass.

| Group | What decides the choice | Examples (level) |
|---|---|---|
| **Cases** (micro, cube, mid, full, super tower, open frame) | board size, cooler height, card length, radiator places; number of screws decides the work | NZXT S340 (5; Razer design 6), In Win A1 (6), CORSAIR 1000D (8), MSI SEKIRA 500X (8), Open Benchtable (9), Kolink Observatory (12), Lian Li O11D XL (14), Fractal Define R5 (19), NZXT H500 (26), be quiet! Dark Base Pro 900 (26), EVGA DG-77 (28), Raijintek ENYO (30), GamerStorm Tristellar with three arms (30; 038), Cooler Master NR200P (32) |
| **Processors** | socket and generation, watts, points | Intel Celeron G3900 (1), Core i7-6700K (2), Ryzen 7 1800X (7), Intel 7th generation (12), i7-8700K (15), i9-9900K (20), Threadripper 1950X (22), Core X for socket 2066 (24 to 26), Threadripper 2990WX (28), Ryzen 3000 (30), Intel 10th generation (31), Ryzen 9 5950X (33), Intel 11th generation (34) |
| **Mainboards** | socket, size (Mini-ITX to E-ATX), slots, two-card support | GA-AB350M-Gaming 3 (7), first Z270 boards (7), ASUS TUF Z370-PRO (15), GA-Z270X-Gaming 8 (19), ROG Rampage VI Extreme (25), X570 AORUS PRO and MASTER (30), ASRock TRX40 Taichi (31) |
| **Memory** | speed; all sticks alike | DFL MOTIV8OR (1), G.Skill FORTIS and ADATA Premier (2), Ripjaws V (7), first lit sticks HyperX Fury RGB (12), Trident Z RGB (13), Patriot Viper LED (21), SPECTRIX D80 (23) |
| **Drives** (hard disk, SSD, M.2) | size asked for; M.2 makes PCs start and install fastest | Mortoni hard disk (1), ADATA SU650 SSD (4), XPG SX6000 M.2 (12), Patriot VPN100 (17), AORUS Gen4 (22), CORSAIR MP500 (29) |
| **Graphics cards** | points, length, watts, SLI or CrossFire | GTX 1050 Ti (1), GTX 1060 (6), GTX 1070 (11), GTX 1080 (13), RX 580 (14), Vega 64 (17), GTX 1080 Ti (21), RTX 2060 (22), RTX 2070 (23), RTX 2080 (25), RTX 2080 Ti (27), RTX 3060 to 3080 (31), RTX 3090 (32), RX 6800 and 6900 XT (33) |
| **Case fans** | size 120 or 140 mm, light | CRYORIG (2), ARCTIC F12 (11), Raijintek MACULA (12), CORSAIR LL (18), In Win CROWN (24), be quiet! Silent Wings 3 (27) |
| **Processor coolers, air** | height | ARCTIC Freezer 34 (7), be quiet! Dark Rock Pro 4 (28), Cooler Master Hyper 212, CRYORIG C7 |
| **All-in-one water coolers** | radiator 120 to 420 mm must fit the case | NZXT Kraken Z73 (12), CORSAIR H150i PRO (25), Raijintek ORCUS 360 (29), ARCTIC Liquid Freezer II 420 (2021) |
| **Power supplies** (ATX, SFX; fixed, half or fully removable cables) | watts, length; only removable cables can be coloured | FSP Dagger PRO (6), EVGA T2 1600 (12), SilverStone SX500-G (12), FSP Hydro G (13), CORSAIR RM850 (21) |
| **Water loop parts** | radiator space | EKWB Supremacy block and XRES tank (10), Alphacool radiators (19), CORSAIR Hydro X (25), Raijintek ANTILA (26), cards with factory block (11 to 29); fittings, soft and stiff tubes, coloured liquid |
| **Peripherals** | looks | Razer Huntsman, DFL monitors white and blue (5), pink (8), silver (15), gold (30), SteelSeries, HyperX, BenQ, Acer Predator |

'''
t=block(t,'## 7. PC parts','**Newest generation reached:**',new)
save(p,t)

# ---- 03
p,t=load('03')
new='''## 3. What opens at which level

Part levels below are from the data of the last version (1.15.3, see 12); stories and rights are from Namuwiki and the patch notes. Balance passes moved parts between versions, so a player of 2018 saw other levels.

| Level | Jobs, stories, rights | Parts and tools |
|---|---|---|
| 1 | virus, paste; Dr Waterman | GTX 1050 Ti, Celeron, parts of the invented makers |
| 2 | | Core i7-6700K, CRYORIG fans, simple memory, **Auto-Connect Tool** (patch note; 009) |
| 3 | film fan; Bongle page | first hard disks of real makers; **second bench** (search text of a lost guide) |
| 4 | novelist | ADATA solid state drives |
| 5 | prince | own keyboard, mouse, monitor |
| 6 | **processor overclocking**; healer; **share 1** (5,000 $, 10 %) | GTX 1060, Razer case designs, storage cupboard |
| 7 | | Ryzen 7 1800X, faster memory (3,200 MHz) |
| 8 | esports boy | **third bench**; giant cases (CORSAIR 1000D) |
| 9 | role-play guild | Open Benchtable |
| 10 | **Hard Mode**; gossip blogger; **share 2** (7,500 $, 10 %) | **water loop shop** |
| 11 | grandfather | GTX 1070 |
| 12 | rude streamer | first M.2 drives, first lit memory, NZXT Kraken Z (patch note) |
| 13 | **graphics overclocking**; physicist; developer | GTX 1080 |
| 14 | IT manager | RX 580 |
| 15 | airline captain; **share 3** (10,000 $, 10 %) | i7-8700K, Z370 boards |
| 17 | | first PCIe 4.0 drive (Patriot VP4100), Vega 64 |
| 18 | | CORSAIR light fans |
| 20 | loop jobs in numbers (P969); **share 4** (15,000 $, 21 %) | Intel 9th generation |
| 21 to 23 | FSS Bold (22) | GTX 1080 Ti, RTX 2060 and 2070, Threadripper 1950X |
| 24 to 27 | **share 5** (25; 20,000 $, 24 %); Project Neptune (26) | Core X and X299 boards, RTX 2080 and 2080 Ti |
| 28 to 30 | **share 6** (30; 30,000 $, 25 %), credits | Threadripper 2, Ryzen 3000, X570 boards, gold set |
| 31 to 34 | | Intel 10th and 11th generation, RTX 30, RX 6000, Ryzen 9 5950X |
| 34 | highest level with parts (P394 also saw 34) | everything |

**How the parts are spread** (six groups of 02, our own count from the same data): 353 of 1,395 parts open in levels 1 to 12, 241 in 13 to 20, 257 in 21 to 27 and **542 (39 %) in the last seven levels**, 144 of them at level 28 alone.

**The best machine at each level** (best processor and best single card unlocked so far, calculator formula, 3DMark points): level 1 about 3,190; level 4 5,370; level 11 6,100; level 13 7,750; level 21 9,310; level 27 12,600; level 33 17,760. So the top score grows about 5.6 times over the career, and price grows almost in step: a graphics point costs 0.079 $ in the cheapest band and 0.100 $ in the dearest. No card is a real bargain and none is a trap.

'''
t=block(t,'## 3. What opens at which level','**The trouble with this ladder:**',new)
save(p,t)
print('done')
