p='../12-sources.md'
s=open(p,encoding='utf-8').read()
def r(a,b,c=1):
    global s
    n=s.count(a); assert n==c,(a,n); s=s.replace(a,b)
r('| https://steamcommunity.com/app/246900/guides/?browsefilter=toprated | titles of 30 guides (what players had to explain to each other) |',
  '| https://steamcommunity.com/app/246900/guides/?browsefilter=toprated | titles of 30 guides (what players had to explain to each other) |\n| https://steamcommunity.com/sharedfiles/filedetails/?id=332986059 (guide to all achievements, last change 2020-08-04; "G1") | where Bob\'s notes and all collectibles lie, score limits, name chips, save files (02, 03, 05, 07) |\n| https://steamcommunity.com/sharedfiles/filedetails/?id=670115376 (report cheat sheet, last change 2024-09-14; "G2") | dead, casings, bullet holes and incident kinds per level, causes of death, the report form (02, 05, 07) |')
r('| https://wikiwiki.jp/vcdjpn/ and its pages for beginners, items, maps, tips, questions | exact rules, par times, client mottos, level tips |',
  '| https://wikiwiki.jp/vcdjpn/ and its pages for beginners, items, maps, tips, questions, efficient cleaning (the page on playing together is empty) | exact rules, par times, client mottos, level tips, welder and mop tricks |')
r('| Steam Community guides, wikiwiki.jp | allow only a few pages per hour | see "Read last" below |',
  '| wikiwiki.jp, page on achievements (the last one asked for) | 403 | its notes on how to reach single achievements |\n| Steam Community, further guides | pauses after each page, and only two guides may be read for one game | highest possible score per level, a list of all objects, a guide for beginners |')
open(p,'w',encoding='utf-8',newline='\n').write(s)
