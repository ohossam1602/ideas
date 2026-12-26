import sys
sys.stdout.reconfigure(encoding='utf-8')
base = r'D:\Omar Games\games\008-pc-building-simulator'
p = base + r'\03-progression-and-economy.md'
s = open(p, encoding='utf-8').read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, (n, old[:90])
    s = s.replace(old, new)


# level table
rep("| 3 | film fan; Bongle page | first hard disks of real makers; **second bench** (search text of a lost guide) |",
    "| 3 | film fan; Bongle page | first hard disks of real makers; **second bench** (guess: only the search text of a lost guide gives the level) |")
rep("| 6 | **processor overclocking**; healer; **share 1** (5,000 $, 10 %) | GTX 1060, Razer case designs, storage cupboard |",
    "| 6 | **processor overclocking**; healer; **share 1** (5,000 $, 10 %) | GTX 1060, Razer case designs, first lit memory (ADATA XPG Dazzle), storage cupboard (guess, same guide) |")
rep("| 12 | rude streamer | first M.2 drives, first lit memory, NZXT Kraken Z (patch note) |",
    "| 12 | rude streamer | first M.2 drives, NZXT Kraken Z (patch note) |")

# price small thing
rep("a graphics point costs 0.079 $ in the cheapest band and 0.100 $ in the dearest. No card is a real bargain and none is a trap.",
    "a graphics point costs 0.079 $ in the cheapest band and 0.100 $ in the dearest. Among the air-cooled cards none is a real bargain and none is a trap (0.075 to 0.106 $ a point); cards sold with a water block cost 0.103 to 0.142 $ a point, block included.")

# history table (gap 2)
rep("| 2018-04-26 (0.7.10.1) | quitting costs the value of missing parts | end of strip-and-quit; June 2018 falls to 86 % |",
    "| 2018-04-26 (0.7.10.1) | quitting costs the value of missing parts | end of strip-and-quit; no fall in the month figures (April 90 %, May 91 %) |")
rep("| 2018-05-31 (0.8.2) | replaced parts must be alike or better | end of the crook play |",
    "| 2018-05-31 (0.8.2) | replaced parts must be alike or better | end of the crook play; June 2018: 86 % after 91 |")
rep("| December 2018: 80 % positive, the lowest month of all |",
    "| December 2018: 80 % positive, the lowest month of all (November 96 %, but October already 84 %) |")
rep("| 2019-03-14 (1.1) | Hard Mode budgets \"actually possible now\" | |",
    "| 2019-03-14 (1.1) | Hard Mode budgets \"actually possible now\" | March 2019: 88 %, April 83 % |")
rep("| June and July 2019: 96 % |",
    "| June and July 2019: 96 % (June's reviews came mostly before the change) |")
rep("| September 2019: 84 % |",
    "| August 2019: 90 %, September 84 % |")
rep("**Lesson:** each time freedom or income was taken away, the mood fell by ten points or more; each time it was given, it rose. Whether the change was the only cause cannot be proved (sales weeks also move the numbers).",
    "**Lesson:** the sharpest fall followed the change that took most away (November to December 2018: 96 to 80 %, split pay and deleted careers); smaller falls followed the end of the crook play (June 2018: 91 to 86 %) and the budget cut of August 2019 (September: 90 to 84 %). The link is not steady, though: nothing moved after 26 April 2018, April 2019 fell although Hard Mode had been eased, and October 2018 already stood at 84 % before the big change. Whether a change was the cause cannot be proved (sales weeks also move the numbers).")

# unfair table
rep("| Used parts allowed when nobody forbids them | 10 $ over budget = one star instead of a step (N102) |",
    "| Used parts allowed when nobody forbids them | 10 $ over the budget cost one player a star (N102, February 2019; guides say about 10 % is let through) |")
rep("| | jobs whose part unlocks two levels later (N108, P169: a job of level 8 finished at level 13) |",
    "| | jobs whose part unlocks only levels later (N280: two levels; P169: a job of level 8 could be finished at level 13; N108) |")

open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s.split()))
