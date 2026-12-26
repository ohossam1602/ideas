import sys
sys.stdout.reconfigure(encoding='utf-8')
base = r'D:\Omar Games\games\008-pc-building-simulator'


def edit(fn, pairs):
    p = base + '\\' + fn
    s = open(p, encoding='utf-8').read()
    for old, new in pairs:
        n = s.count(old)
        assert n == 1, (fn, n, old[:90])
        s = s.replace(old, new)
    open(p, 'w', encoding='utf-8').write(s)
    print(fn, 'ok')


s = open(base + r'\12-sources.md', encoding='utf-8').read()
row21 = [l for l in s.splitlines() if 'id=2114760715' in l][0]
rowpci = [l for l in s.splitlines() if l.startswith('| https://www.pcgamesinsider.biz/')][0]
rowwiki = [l for l in s.splitlines() if l.startswith('| https://www.pcgamingwiki.com/wiki/PC_Building_Simulator ')][0]
rowbusy = [l for l in s.splitlines() if 'id=1794584293' in l][0]
edit('12-sources.md', [
    (row21, row21.replace('| 01, 03 |', '| 01, 03, 09 |') + '\n| https://steamcommunity.com/sharedfiles/filedetails/?id=1794584293 | player guide "100% Achievement Guide" (updated 2022-02-12): names and conditions of all 94 achievements | 00, 01, 02, 05 |'),
    (rowpci, rowpci.replace('| 00, 01, 03, 11 |', '| 00, 01, 03, 09, 11 |')),
    (rowwiki, rowwiki.replace('two sound sliders,', 'two sound sliders, a screenshot of the game settings, no anti-aliasing setting,')),
    (rowbusy + '\n', ''),
    ([l for l in s.splitlines() if l.startswith('| Official English names of the 41')][0],
     '| What tells the wrench from the fan on the job mails | the pictures, saved guides and wiki pages |\n'
     '| Whether the chosen emoji changes anything in the Esports chat | achievement guides, TV Tropes, patch notes, reviews, PC Gamer Esports |\n'
     '| A picture of the pause menu, and the full list of video settings | PCGamingWiki (its video picture is only a small strip), patch notes, our pictures |'),
    ('coolers, fans, power supplies, loop parts and peripherals are not in it)',
     'coolers, fans, power supplies, loop parts and peripherals are not in it; the patch notes name at least 312 of those)'),
])

edit('00-overview.md', [(
    "| Achievements | 94; conditions of 88 in `02-content.md`, section 12 | Steam; SteamAH; VGTimes |",
    "| Achievements | 94; names and conditions of all in `02-content.md`, section 12 | Steam; Steam guide 1794584293 |")])
