import sys
sys.stdout.reconfigure(encoding="utf-8")
p = r"D:/Omar Games/games/055-neighbours-from-hell/_work/tmp/mk12.py"
t = open(p, encoding="utf-8", newline="").read()

def rep(old, new):
    global t
    if t.count(old) != 1:
        print("NOT", t.count(old), old[:70]); return
    t = t.replace(old, new); print("ok", old[:50])

rep('out.append("## Collected by the central collector")', 'out.append("## Steam data gathered before the research")')
rep("Steam store data of app 260750 and its news and achievement feeds (in `_work/steam/`)",
    "Steam store data of app 260750 and its news and achievement feeds")
rep('what = "Remaster most helpful English reviews, 100"',
    'what = "Remaster most helpful English reviews, 100 (86 positive, 14 negative)"')
rep('''  (r"apps\\.apple\\.com", "Phone versions: price, rating, age rating, reviews"),''',
    '''  (r"apps\\.apple\\.com/(us/)?app/neighbours", "Phone versions: price, rating, age rating, reviews"),''')
rep('''  (r"stopgame\\.ru/show/134590", "Speedrun page; only comments, nothing used"),''',
    '''  (r"stopgame\\.ru/show/134590", "Speedrun page; only comments, nothing used"),
  (r"filedetails/\\?id=2256998944", "A player's Chinese guide of 16 October 2020: the remaster's seasons with their episodes, items and pranks"),''')
rep('''  (r"wikipedia\\.org/wiki/(Spy_vs''',
    '''  (r"metacritic\\.com/game/ghost-master/critic-reviews", "Another game of the same name; nothing used"),
  (r"apps\\.apple\\.com/us/app/scary-teacher", "Scary Teacher 3D: description, price, rating"),
  (r"wikipedia\\.org/wiki/(Spy_vs''')
rep('''out.append("| GameCube standard mode: season 1 has 26 pranks and needs 20 | 01, from a search summary of retroachievements.org, which refuses programs |")''',
    '''out.append("| GameCube standard mode: season 1 has 26 pranks and needs 20, season 2 has 34, season 3 has 40 | 02, section 8; search summary of retroachievements.org, which refuses programs |")
out.append("| Console level names Peeping, Do It Yourself, Barbecue, Finale, PicnicBoat | 02, section 8; search summary of speedrun.com, which refuses programs |")
out.append("| Credits: Noah Falstein (design consulting), Erik Simon (head of development) | 00; search summary of mobygames.com, which refuses programs |")''')
rep('(r"steamcommunity\\.com/app", "Steam guide lists (paused by the site; not read): in-game titles of menus, options and the search game from player guides"),',
    '(r"steamcommunity\\.com/app", "Steam guide lists (paused by the site; not read). One guide linked in a player review was read later"),')
rep('(r"pcgamingwiki", "Wrong spelling of the address; the right page was read"),',
    '(r"pcgamingwiki", "Wrong spelling of the address; the right page was read"),\n (r"cavac\\.at", "A personal wiki page about the game; its robots.txt could not be read"),')
open(p, "w", encoding="utf-8", newline="").write(t)
