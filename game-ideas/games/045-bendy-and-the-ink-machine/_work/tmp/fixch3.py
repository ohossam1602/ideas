base = r'D:/Omar Games/games/045-bendy-and-the-ink-machine/'
def rep(name, a, b):
    p = base + name
    s = open(p, encoding='utf-8').read()
    n = s.count(a)
    print(name, n)
    if n == 1:
        open(p, 'w', encoding='utf-8', newline='\n').write(s.replace(a, b))
rep('01-gameplay.md',
    "In chapter 3 quest items moved between floors at first; since version 1.4 (April 2018) each errand has its fixed floor and needs three parts instead of five (wiki). Players praise the change (P75) and still blame random places for useless guides (N532).",
    "In chapter 3 quest items lay on changing floors at first. After complaints a patch of 5 October 2017 put each errand on one floor with five items (Player.One; review P75, who likes it), and since the April 2018 remaster the floors are fixed and the tasks easier: three gears, three valve cores (wiki). Players still blame random places for useless guides (N532).")
rep('02-content.md',
    "The first version of the chapter asked for five parts each and moved them between floors; reduced to three with fixed floors in later updates (wiki).",
    "The first version sent the player up and down between floors (Player.One, 2017); a patch of 5 October 2017 put each errand on one floor with five items (review P75), and the April 2018 remaster fixed the floors and made the tasks easier: today three gears, three valve cores (wiki).")
rep('03-progression-and-economy.md',
    "| First version of chapter 3 | Five parts each on changing floors | Made shorter after complaints within weeks and again in April 2018 |",
    "| First version of chapter 3 | Items spread over several floors | Put on one floor within a week (patch of 5 October 2017, five items) and made easier again in April 2018 (three) |")
