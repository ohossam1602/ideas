import re, sys
sys.stdout.reconfigure(encoding='utf-8')
base = r'D:\Omar Games\games\008-pc-building-simulator'
p = base + r'\02-content.md'
s = open(p, encoding='utf-8').read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, (n, old[:80])
    s = s.replace(old, new)


# section 5: the bank is no program
rep("| Bank (MegaCorp) | only by mail and in the display | from the start |",
    "| Bank (MegaCorp) | no program of its own (no bank icon on the desktop, `035`): the bank writes mails, such as the free overdraft limit of 1,000 $ (`005`), and the balance stands in the plate at the top right | from the start |")

# section 6: unproven levels marked
rep("| Second bench | work in parallel | from level 3 (search text of a guide that no longer opens); 1,500 $ (N26, N421) |",
    "| Second bench | work in parallel | from level 3 (guess: only the search text of a guide that no longer opens says so); 1,500 $ (N26, N421) |")
rep("| Storage cupboard | stores whole PCs and cases | from level 6 (same lost guide) |",
    "| Storage cupboard | stores whole PCs and cases | from level 6 (guess, same lost guide) |")

# section 7: intro
rep("\"Over 1,000 parts\" (Windows Central, August 2019). The data of the last version (1.15.3), taken from a players' calculator (see 12), hold in six groups alone **1,395 parts**: 126 processors, 316 graphics cards, 145 mainboards, 341 memory sets, 340 cases and 127 drives (without the 1,714 parts of the unofficial mod). Coolers, fans, power supplies, water loop parts, cables and peripherals come on top; their number was not found.",
    "\"Over 1,000 parts\" (Windows Central, August 2019). The data of the last version (1.15.3), taken from a players' calculator (see 12), hold in six groups alone **1,395 entries**: 126 processors, 316 graphics cards, 145 mainboards, 341 memory sets, 340 cases (three of them only stand in the menu and have no price) and 127 drives (without the 1,714 parts of the unofficial mod). All 1,395 are listed at the end of this section; none is left out. Coolers, fans, power supplies, water loop parts, cables and peripherals come on top: the patch notes name at least 312 of them (listed below too); their full number was not found.")
rep("Below: every group, its rule, and examples with the level at which the career unlocks them.",
    "First every group with its rule and some examples, with the level at which the career unlocks them.")
rep("Intel Celeron G3900 (1), Core i7-6700K (2), Ryzen 7 1800X (7), Intel 7th generation (12)",
    "Intel Celeron G3900 (1), Core i7-6700K (2), Ryzen 7 1800X (7), Intel Core of the 7th generation (12)")
rep("| **Memory** | speed; all sticks alike | DFL MOTIV8OR (1), G.Skill FORTIS and ADATA Premier (2), Ripjaws V (7), first lit sticks HyperX Fury RGB (12), Trident Z RGB (13), Patriot Viper LED (21), SPECTRIX D80 (23) |",
    "| **Memory** | speed; all sticks alike | DFL MOTIV8OR (1), G.Skill FORTIS and ADATA Premier (2), first lit sticks ADATA XPG Dazzle with red LED (6), Ripjaws V (7), Trident Z Neo and Royal (10), Team Group Night Hawk LED (11), HyperX Fury RGB (12), Trident Z RGB (13), Patriot Viper LED (21), SPECTRIX D80 (23) |")

# the full lists, after the start PC
start = "Pentium G4400, Mortoni H170 board, 2 GB memory, 120 GB hard disk, Shean GTX 970, Powerking 400 W, SilverStone PS14 case (Namuwiki).\n"
full = open(base + r'\_work\tmp\partlist.md', encoding='utf-8').read().strip()
small = open(base + r'\_work\tmp\smalllist.md', encoding='utf-8').read().strip()
block = start + ("\n### The six groups in full: all 1,395 entries (data of version 1.15.3)\n\n"
    "Read an entry as: name (career level that opens it; shop price in game $). Colour and window variants of one case are drawn together in square brackets; for memory, L6 means level 6, followed by size in GB / speed in MHz and price. \"Menu only\" = a case that is scenery, not for sale. Levels and prices are those of the last version.\n\n"
    + full +
    "\n\n### The other groups, as far as the patch notes name them\n\n"
    "Names as the notes write them; the number in brackets is the career level the note gave when the part came (later balance passes may have moved it). Not complete: the data file does not hold these groups, and long notes were read only in part. Cables are sold as coloured sets, more than 100 of them since version 0.8.0.\n\n"
    + small + "\n")
rep(start, block)

# section 11: IT stories named by achievements
rep("**Missing:** a full list of its story jobs and people. Looked at Namuwiki, TV Tropes, the patch notes, TechRaptor, the Steam guide list.",
    "**Stories named by achievements** (Steam guide 1794584293): the HypeReach project, where you play cupid for two sweethearts; a last concert of the band Mangled Cabbage; the launch of a new game, Yoga Simulator.\n**Missing:** a full list of its story jobs and people. Looked at Namuwiki, TV Tropes, the patch notes, TechRaptor and the achievement guides.")

# section 12: all 94 achievements
a = s.index("## 12. Achievements")
b = s.index("## 13. Updates that added content")
ach = """## 12. Achievements

94 on Steam (the community page's own list header says 83). Names and conditions of all 94 from the Steam guide "100% Achievement Guide" (https://steamcommunity.com/sharedfiles/filedetails/?id=1794584293, updated 2022-02-12, read 2026-12-25). Shares of players, where given, are from the Steam page (2026-12-25).

| Group (number) | Achievement: condition (share) |
|---|---|
| Levels (5) | From humble beginnings...: level 6 (28.4 %); Things are under control: 12 (8.6 %); Building momentum: 18; Mr big business: 24; Mister Big: 30 |
| Room (3) | Double trouble: buy the second bench (42.5 %); Triple threat: the third bench (12.0 %); Keeping things neat: the storage cupboard (15.8 %) |
| Jobs (6) | That's what I'm talking about: 10 jobs in one game (59.9 %); Smashing it: 30 (36.8 %); Taking care of business: 100 (11.0 %); Work ethic 101: 200; Wow, you really like PCs: 500; Calling in Sick: skip 7 days in a row |
| Stars (3) | Customer satisfaction: a 4 star rating (30.8 %); Bending over backwards: 4.5 (20.1 %); Customer's ALWAYS right.: 5 |
| Money (4) | Back in the black: 1,000 $ in the bank (63.4 %); Seems you're pretty good at this: 10,000 $ (12.2 %); You rock at this!: 100,000 $ (6.5 %); Maybe you should try something else?: 1,000,000 $ |
| Debt (2) | Building isn't cheap!: get out of a 2,500 $ debt (7.3 %); I'm broke, Uncle!: get into 3,000 $ of debt (9.5 %) |
| Shares (2) | Majority Shareholder: own 51 %; Owner: own all of the shop |
| Own PC (10) | Treat yourself - GPU: a GTX 1080 Ti in the office PC; Treat yourself - CPU: a Threadripper; Treat yourself - RAM: 128 GB; Show off: 5,000 3DMark points on it (6.4 %); Lead by example: 10,000; Blow 'em away: 20,000; Getting your feet wet: a water loop; Stars in your eyes (maybe try squinting): loads of lighting; The Stuart Morton Award for Purpleness: as purple as possible; Overvolted: break your processor with too much voltage (5.9 %) |
| Building (7) | But can it run Crysis?: boot a PC with more than 10,000 $ of parts (27.9 %); Stop it: full tower, all-in-one cooler, an RGB fan, the most memory, a 1080 Ti and a Celeron; If you fail the first time...: 10 blue screens from overclocking (7.8 %); 1920x1080: a Threadripper 1920X with a GTX 1080 or 1080 Ti; The Best of Both Worlds: an AMD processor with an NVIDIA card (59.8 %); Going loopy: a water loop with 5 or more radiators; Easy to forget: forget the thermal paste (65.8 %, the most common of all) |
| Other (6) | Perfection: exactly the wanted 3DMark score (13.8 %); Hoarder: every part in the inventory; Get your wings: finish "How to Build a PC" (29.6 %); Your music sucks: play your own music (7.7 %); My favourite feature...: play internet radio (19.7 %); So you're the reason why the prices are so high?: 100 graphics cards in stock |
| Hidden, base game (5) | You need to plug it in...: use the monitor without the PC connected; Wow to build a PC!: the lesson in under 150 seconds; Hasta La Vista, Baby.: reach the year 2029 (an older copy of the guide: look at a certain picture there); Amazonian: more than 50 items in one delivery; Sitting on a fortune: stock worth 200,000 $ in the career |
| Esports: teams (3) | Stable Configuration: stay with the Vandals for the whole career; Team Player: work for every company; Race to the Top: bring your team to the top of the league |
| Esports: likes, gifts, watches (8) | Playing Favourites: 20 likes from one player; Remember Me: a first gift; Modest Collection: 10 gifts; Serious Collector: 15; The Complete Set: all 26; Repair Rookie, PC Pro, Top Tier Technician: end the career with the bronze, silver or gold watch (gift level low, medium, high) |
| Esports: rooms and arena (4) | Room to Grow: move into a bigger workshop; Living the Dream: into the elite workshop; Setup Wizard: set up the whole team in the arena within 120 seconds; Clean Sweep: deal with a disaster there within 120 seconds |
| Esports: hidden (6) | Friends in High Places: a side job for the CEO; Emoji Whizz: send 100 emoji; System Failure: lose a match; Hardware Conflict: play against a company you worked for before; Collector's Item: receive a signed gift; Purist's Playthrough: finish without ticking any difficulty setting |
| IT: jobs (5) | PC LOAD LETTER: fix 5 printers by hitting them; Free at Last!: leave your workshop for the first time (6.0 %); Hot TikkIT: 25 tickets yourself; Golden TikkIT: 50; TikkIT Master: 100 |
| IT: stories (4) | Matchmaker: play cupid for two sweethearts on the HypeReach project; Reunion Tour: get Mangled Cabbage together for a last concert; PCBS Fit Adventure: help launch the game Yoga Simulator; Employee of the Month: finish all story jobs yourself or with Natalia's help |
| IT: rooms, parts packs, selling, Dekor (11) | Growth Strategy: a bigger workshop; Executive Suite: an even bigger one; Feeling Lucky...?: buy a Mystery Parts Pack; Nothing Ventured, Nothing Gained: buy 15 different packs (both **not for ours**, see below); Making Money: sell a spare PC; Side Hustle: sell 10 PCs; Tim 2.0: sell 20; Retail Therapy: buy from the DEKOR catalogue; Money to Burn: 25 different items; Weeeee!: play on the slide; Weeeeeeeeeeeeeeeeeee!: play on it 3 times |

53 achievements belong to the base game, 21 to the Esports Expansion, 20 to the IT Expansion.

What the shares tell a designer: two of three players forget the paste once; four of ten buy the second bench; only one in four reaches level 6 and one in twelve level 12. **Most buyers never see overclocking of graphics cards (level 13) or later stories in the career.**

"""
s = s[:a] + ach + s[b:]

# section 13: songs
rep("| 1.0 | 2019-01-29 | Hard Mode, achievements, 6 songs |", "| 1.0 | 2019-01-29 | Hard Mode, achievements, 6 new songs (10 in all) |")

open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s.split()), 'words')

# 00: songs
p0 = base + r'\00-overview.md'
s = open(p0, encoding='utf-8').read()
rep("| 1.0 (January 2019) | Hard Mode, 53 achievements, 10 songs, Nvidia as partner |",
    "| 1.0 (January 2019) | Hard Mode, 53 achievements, 6 new songs (10 in all), Nvidia as partner |")
open(p0, 'w', encoding='utf-8').write(s)
print('00 ok')
