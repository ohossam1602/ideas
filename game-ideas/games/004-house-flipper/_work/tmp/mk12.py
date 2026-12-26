# builds 12-sources.md from the output of "gm sources" plus a note per address
import io, sys, re
base = r'D:/Omar Games/games/004-house-flipper/'
rows = []
for line in io.open(base + '_work/tmp/sources.txt', encoding='utf-8'):
    m = re.match(r'^\| (https?://\S+) \| (\S+) \| (\w+) \|', line)
    if m:
        rows.append(m.groups())

apps = {'1009560': 'The Tenants', '1021110': 'Luxury add-on', '1040200': 'Crime Scene Cleaner', '1126050': 'HGTV add-on',
        '1135690': 'Unpacking', '1190000': 'Car Mechanic Simulator 2021', '1190970': 'House Flipper 2', '1194700': 'House Flipper VR',
        '1222670': 'The Sims 4', '1290000': 'PowerWash Simulator', '1448240': 'a soundtrack search, not this game',
        '1460920': 'Cyberpunk add-on', '1569190': 'Pets add-on', '1832960': 'Farm add-on', '246900': 'Viscera Cleanup Detail',
        '2819590': 'Dine Out add-on', '2910200': 'Pop Art Furniture Pack', '2968420': 'PowerWash Simulator 2',
        '3167920': 'Low-Budget Repairs', '3363170': 'Party Furniture Pack', '3710840': 'Remastered Collection',
        '613100': 'House Flipper', '825570': 'Apocalypse add-on', '942290': 'Garden add-on', '1839190': 'House Flipper Pets VR',
        '944250': 'Castle Flipper'}

def group(u):
    if 'houseflippergame.com' in u or 'frozendistrict' in u or 'atlassian' in u or 'drive.google' in u: return 1
    if 'store.steampowered' in u or 'steamcommunity' in u or 'api.steampowered' in u or 'steamcharts' in u: return 2
    if 'wikipedia' in u or 'pcgamingwiki' in u or 'fandom.com' in u or 'tvtropes' in u or 'bloxodes' in u: return 3
    if re.search(r'gamepressure\.com/editorials|gamedeveloper\.com', u): return 4
    if re.search(r'gamepressure|yekbot|steamah|magicgameworld|mejoress|powerupgaming\.co\.uk|thegamer|trueachievements|fandomwire|epicgames|xmodhub|gamepretty|gameplay\.tips|neonlightsmedia|exophase', u): return 5
    if 'play.google' in u or 'nintendo.com' in u or 'playstation.com' in u: return 7
    if 'bandcamp' in u or 'vgmdb' in u or 'mobygames' in u or 'lightintheattic' in u: return 8
    return 6

titles = {1: 'Official pages of the makers', 2: 'Steam (store data, news, community, numbers)', 3: 'Wikis and encyclopaedias',
          4: 'Interviews and announcements by the makers', 5: 'Guides', 6: 'Press reviews, articles and review collectors',
          7: 'Console and phone stores', 8: 'Music'}

def note(u, st):
    if st == 'REFUSED': return 'refused; nothing used'
    if st == 'MISSING': return 'page not found; nothing used'
    if st == 'FAILED': return 'could not be read (connection error); nothing used'
    if st == 'PAUSED': return 'the site asked for a pause; not read'
    m = re.search(r'appids=(\d+)', u) or re.search(r'appreviews/(\d+)', u) or re.search(r'steampowered\.com/app/(\d+)', u)
    if m:
        who = apps.get(m.group(1), 'app ' + m.group(1))
        if 'appreviews' in u: return 'gave back the store front page instead of totals; nothing used (' + who + ')'
        if 'appdetails' in u: return 'store data (name, maker, date, price, description): ' + who
        return 'store page (price, review share, description): ' + who
    table = [
        ('houseflippergame.com', 'official site: the three verbs, add-on texts'),
        ('frozendistrict.com/', 'company page'),
        ('988348726', 'console FAQ: content of August 2019, frame rates, resolution, no Apocalypse add-on on consoles'),
        ('645136566', 'controller help'),
        ('428048540', 'official help for low frame rate'),
        ('428048404', 'where saves are stored'),
        ('1875148834', 'how to restore lost saves'),
        ('1838776325', 'item exporter for the Workshop (page almost empty)'),
        ('krej-net', 'overview of the support wiki'),
        ('drive.google', 'press kit: only folder names could be seen; no file used'),
        ('feeds/news', 'news and patch notes (all 304 posts collected in _work/steam/news.md)'),
        ('stats/613100', 'global achievement shares and descriptions'),
        ('filedetails/?id=3372967144', 'guide of a player (2024): the ten Dine Out achievements and their rules'),
        ('filedetails/?id=3710488509', 'guide of a player (2026): all achievements with tasks, the ten Dine Out jobs and their dishes, the 31 recipes'),
        ('guides', 'list of player guides (two of them were then read)'),
        ('search/', 'list of the games of the family on the store'),
        ('recommended/morelike', "Steam's list of similar games"),
        ('steamcharts', 'player numbers by month'),
        ('wiki/House_Flipper_2', 'facts on the successor'),
        ('wiki/PowerWash', 'facts on PowerWash Simulator'),
        ('wiki/Unpacking', 'facts and scores of Unpacking'),
        ('Crime_Scene_Cleaner', 'turned out to be a German TV series; not used'),
        ('wikipedia.org/wiki/House_Flipper', 'history, platforms, phone version'),
        ('pcgamingwiki', 'engine, options, languages, save places, system needs, delisting on GOG'),
        ('ShoutOut', 'references to films and series hidden in houses'),
        ('tvtropes', 'characters, buyers, hidden jokes'),
        ('house-flipper-1/properties', 'all houses with price, area, plot and floors'),
        ('house-flipper-1/jobs', 'all jobs with rooms and tasks'),
        ('bloxodes.com/wiki/house-flipper-1', 'overview of the house and job lists'),
        ('community-matters', 'interview with the makers (2022): players, community'),
        ('thats-not-the-end', 'interview (2022): support of the first game'),
        ('jacksepticeye', 'interview (2022): early fame of the game'),
        ('fresh-start-interview', 'interview (2022): origin, budget, research, admitted mistakes'),
        ('gamedeveloper.com/design', 'interview (2024): old code base, sound, lessons for part 2'),
        ('gamedeveloper.com/press-release', 'announcement of the Remastered Collection'),
        ('yekbot.com/house-flipper-buyer', 'wishes of the buyers'),
        ('yekbot.com/house-flipper-room', 'room rules'),
        ('yekbot.com/house-flipper-garden', 'garden contest rules'),
        ('yekbot.com/house-flipper-console', 'console commands (not verified)'),
        ('gamepressure.com/house-flipper/pc-controls', 'PC controls (key pictures too small to use)'),
        ('gamepressure', 'guide of May 2018: rules, tools, keys, buyers, jobs (facts only, in own words)'),
        ('japanese-garden', 'how the garden contest scores'),
        ('wall-street-shark', 'how the investor buyer pays'),
        ('dragon-balls', 'a hidden house and its secret'),
        ('best-paid-order', 'pay per job'),
        ('gardening-jobs', 'garden jobs, tasks and pay'),
        ('farm-dlc-achievement', 'Farm achievements'),
        ('p=93760', 'VR version: jobs, houses, buyers, achievements'),
        ('steamah.com/?s=', 'search for further guides (none used)'),
        ('magicgameworld', 'buyers and their wishes'),
        ('mejoress', 'achievement list'),
        ('powerupgaming', 'table of buyers'),
        ('xmodhub', 'looked machine-written; not used'),
        ('house-flipper-best-places', 'notable houses'),
        ('beginner-tips-tricks', 'tips for beginners'),
        ('non-horror-game', 'the uneasy side: empty streets, haunted house'),
        ('hardest-buyers', 'ranking of the buyers'),
        ('pro-tips', 'tricks used by players'),
        ('best-perks', 'what the perks do'),
        ('dlcs-ranked', 'ranking of the add-ons'),
        ('garden-flipper-dlc-tips', 'garden tips'),
        ('thegamer.com/tag', 'list of articles'),
        ('gameinformer', 'review 6/10 (PC, 2018)'),
        ('destructoid', 'review 6/10 (PC, 2018)'),
        ('cubed3', 'review 6/10 (PC, 2022)'),
        ('gamesasylum', 'review 7/10 (console, 2020)'),
        ('nintendoworldreport', 'review 7.5 (Switch)'),
        ('gamingtrend', 'review 35/100 (Switch)'),
        ('godisageek', 'review 6/10 (Switch)'),
        ('purenintendo', 'review 8.5 (Switch)'),
        ('thirdcoastreview', 'review without score (Switch)'),
        ('ladiesgamers', 'review (Switch)'),
        ('mygamer', 'review 5.5/10 (Switch)'),
        ('saveorquit', 'review (Switch)'),
        ('zatu', 'review 68% (2023)'),
        ('cogconnected', 'review 59/100 (Xbox One)'),
        ('gamegrin', 'review 9/10 (PC, 2018), with screenshots'),
        ('thexboxhub', 'review (Xbox One)'),
        ('xboxera', 'review (Series X, 2022)'),
        ('useapotion', 'review 8/10 (Switch)'),
        ('gamescreed', 'review of the Farm add-on'),
        ('gamepretty', 'guide of 2022: names and tasks of the Pets achievements'),
        ('completexbox', 'review (Series X)'),
        ('videochums', 'review 2 of 5 stars (Switch)'),
        ('kotaku', 'article on watching and playing it (2018)'),
        ('pcgamer.com/house-flipper-is-like', 'hands-on report (2018)'),
        ('thespinoff', 'essay (2018)'),
        ('polygon', 'news on the first days: price, viewers'),
        ('opencritic.com/game/5893', 'wrong page (another game); not used'),
        ('opencritic.com/game/6206', 'average of the critics, list of review scores'),
        ('metacritic', 'summary page of the game'),
        ('nintendo.com', 'Switch facts: date, size, languages, add-ons'),
        ('imaginalis', 'phone version: description, downloads, reviews'),
        ('covetHome', 'phone rival Design Home'),
        ('redecor', 'phone rival Redecor'),
        ('homescapes', 'phone rival Homescapes (not used in the manual)'),
        ('bandcamp.com/album', 'soundtrack: composer, tracks, lengths, text on the music'),
        ('bandcamp.com/track', 'soundtrack track page'),
    ]
    for key, text in table:
        if key in u:
            return text
    return 'read; see the notes'

out = ['# House Flipper: sources', '',
       'All pages were read on 2026-12-25 with the shared tool, which keeps to one request a second per site, obeys robots.txt and stops where a site refuses.', '',
       '## Collected data used throughout', '',
       '| Data | Address | What came from it |', '|---|---|---|',
       '| Steam store facts | https://store.steampowered.com/app/613100/ | price, dates, platforms, languages, add-ons, review totals |',
       '| News and patch notes (304 posts) | https://store.steampowered.com/feeds/news/app/613100/ | history of updates, add-ons, fixes |',
       '| Achievements | https://steamcommunity.com/stats/613100/achievements | names, descriptions, shares of players |',
       '| Player reviews, 999 negative and 991 positive from ten periods | https://store.steampowered.com/app/613100/ (review interface of Steam, address in _work/reviews/README.md) | likes, dislikes, facts, quotes; names of reviewers were not kept |',
       '| Review history by month | Steam review interface (in _work/steam/review-history.tsv) | months when the mood changed |',
       '| Pictures (99) | 32 addresses, listed one by one in images/index.md | pictures for study only |', '']
for g in sorted(titles):
    part = [r for r in rows if group(r[0]) == g]
    if not part:
        continue
    out += ['## ' + titles[g], '', '| Address | Answer | What came from it |', '|---|---|---|']
    for u, d, st in part:
        out.append('| %s | %s | %s |' % (u, st, note(u, st)))
    out.append('')
out += [
    '## Refused or unreachable, and what is therefore missing', '',
    '| Site or page | Answer | What is missing |', '|---|---|---|',
    '| reddit.com, ign.com, houseflipper.fandom.com | refused programs | community threads, the IGN review and guide, the fan wiki with item lists |',
    '| api.steampowered.com, howlongtobeat.com | forbidden by robots.txt | the official news interface (the feed was used instead); measured play times (play time comes from reviews) |',
    '| rockpapershotgun.com, architecturaldigest.com | forbidden by robots.txt | two further articles |',
    '| trueachievements.com, fandomwire.com, store.epicgames.com, exophase.com, keengamer.com, bonusstage.co.uk | refused | achievement lists (the names were found in other guides), one review each |',
    '| destructoid.com (recipes article) | refused (403) | about half of the dish names of Dine Out |',
    '| steamcommunity.com guide pages | asked for a pause at first | the two achievement guides were read later the same day; the buyer guide was not read (limit of two guides) |',
    '| vgmdb.net, mobygames.com, lightintheattic.net | refused or paused | sound credits beyond the composer |',
    '| pcgamer.com/house-flipper-review, playstation.com, gamespace.com, darkstation.com | page not found or connection error | three reviews and the PlayStation store text |',
    '| Pictures: Games Asylum, one Destructoid file, gcapi.gamescreed.com | not found or forbidden | a few screenshots, above all of the Farm add-on |',
    '| Press kit on Google Drive | only folder names visible | the press pictures of the makers |',
    '',
    'Also not found anywhere: an English picture of the main menu, the tool menu, the auction result screen, the clients of ten jobs and the tasks of eleven jobs, about half of the dish names of Dine Out, floor plans of most houses.', '',
    'Web search: the shared search budget was used up from 01:24 on 2026-12-25, and pages were then found by links and known addresses. Four more searches in the morning (achievement names, a picture of the auction screen, the Dine Out jobs) found the Pets guide of gamepretty.com and nothing else of use.', '',
]
io.open(base + '12-sources.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print(len(rows), 'rows;', sum(1 for r in rows if note(r[0], r[2]) == 'read; see the notes'), 'without note')
for r in rows:
    if note(r[0], r[2]) == 'read; see the notes': print(r[0])
