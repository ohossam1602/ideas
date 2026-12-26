import re, urllib.parse, os

BASE = r'D:\Omar Games\games\023-animal-crossing-new-horizons'
lines = open(os.path.join(BASE, '_work', 'tmp', 'sources.txt'), encoding='utf-8').read().splitlines()
rows = []
for l in lines:
    m = re.match(r'^\| (https?://[^|]+?) \| ([0-9-]+) \| ([A-Z]+) \|', l)
    if m:
        rows.append((m.group(1).strip(), m.group(2), m.group(3)))

PRESS = {
    'gameinformer.com': 'Game Informer review: praise and complaints',
    'pocketgamer.com': 'Pocket Gamer review and price report',
    'gamesbeat.com': 'GamesBeat: review, and complaints after six weeks',
    'polygon.com': 'Polygon review or follow-up article',
    'techradar.com': 'TechRadar review',
    'slantmagazine.com': 'Slant review',
    'nymag.com': 'New York Magazine review',
    'gamesradar.com': 'GamesRadar+ review or developer interview',
    'vice.com': 'Vice critical essay',
    'imore.com': 'iMore: what keeps players or lets them drift away',
    'kotaku.com': 'Kotaku review and DLC article',
    'tomsguide.com': "Tom's Guide review",
    'dualshockers.com': 'DualShockers review (Switch or Switch 2)',
    'gamerant.com': 'Game Rant review or first-week guide',
    'thegamer.com': 'TheGamer review',
    'hardcoregamer.com': 'Hardcore Gamer review',
    'cgmagonline.com': 'CGMagazine review (Switch 2)',
    'cogconnected.com': 'COGconnected review (Switch 2)',
    'purenintendo.com': 'Pure Nintendo review (Switch 2)',
    'areajugones.sport.es': 'Areajugones review (Switch 2, Spanish)',
    'gameskinny.com': 'GameSkinny review',
    'player2.net.au': 'Player2 review',
    'gaming-age.com': 'Gaming Age review',
}
GUIDE = {
    'gamerguides.com': 'Gamer Guides: first day, fishing, bugs, diving, phone and photo controls',
    'gamepressure.com': 'Gamepressure: controls table',
    'magicgameworld.com': 'Magic Game World: photo mode controls',
    'outsidergaming.com': 'Outsider Gaming: controls guide',
    'caniplaythat.com': 'Can I Play That: mobility accessibility review',
    'gamemusic.net': 'Article on the soundtrack and composers',
    'dazeddigital.com': 'Dazed essay on the soundtrack',
}
WIKIP = {
    'Animal_Crossing:_New_Horizons': 'Release, platforms, sales, awards, development',
}
NINTENDO = {
    'ichikara/acbaa': 'Nintendo beginner page: first steps',
    'us/store/products/animal-crossing-new-horizons-switch': 'US store: price, age rating, players, storage',
    'us/store/products/animal-crossing-new-horizons-nintendo-switch-2': 'US store: Switch 2 Edition price and features',
    'ir/en/finance': 'Nintendo investor relations: sales figures',
    'switch/acbaa': 'Japanese product page',
    'amiibo/detail': 'Card packs contain a random selection',
}

SPECIFIC = [
    ('polygon.com/reviews/2020/3/16', 'Press', 'Polygon review of the base game (March 2020)'),
    ('polygon.com/22783019', 'Press', 'Polygon final review'),
    ('polygon.com/2020/3/23/21191442', 'Press', 'Polygon: local multiplayer faults and lost progress'),
    ('polygon.com/22750681', 'Press', 'Polygon: the 2.0 update and whether to restart an island'),
    ('gamesradar.com/animal-crossing-new-horizons-review', 'Press', 'GamesRadar+ review'),
    ('gamesradar.com/animal-crossing-new-horizons-developers', 'Press', 'GamesRadar+: developers on playing without time travel'),
    ('gamesbeat.com/animal-crossing-new-horizons-review', 'Press', 'GamesBeat review'),
    ('gamesbeat.com/6-weeks', 'Press', 'GamesBeat: frustrations after six weeks of play'),
    ('kotaku-review', 'Press', 'Kotaku review of the base game'),
    ('happy-home-dlc', 'Press', 'Kotaku on the Happy Home Paradise DLC'),
    ('dualshockers.com/animal-crossing-new-horizons-review', 'Press', 'DualShockers review (Switch, 2020)'),
    ('dualshockers.com/animal-crossing-new-horizons-nintendo-switch-2', 'Press', 'DualShockers review of the Switch 2 Edition'),
    ('gamerant.com/animal-crossing-new-horizons-review', 'Press', 'Game Rant review'),
    ('gamerant.com/animal-crossing-new-horizons-guide-first-week', 'Press', 'Game Rant first-week walkthrough'),
    ('your-first-day', 'Guides', 'Gamer Guides: the first day'),
    ('island-living/fishing', 'Guides', 'Gamer Guides: fishing'),
    ('island-living/catching-bugs', 'Guides', 'Gamer Guides: catching bugs'),
    ('island-living/deep-sea-diving', 'Guides', 'Gamer Guides: deep-sea diving'),
    ('island-living/nookphone', 'Guides', 'Gamer Guides: the NookPhone'),
    ('island-living/photography', 'Guides', 'Gamer Guides: photography'),
    ('user-reviews/adult', 'Player and family reviews', 'Common Sense Media: reviews written by adults'),
    ('user-reviews/child', 'Player and family reviews', 'Common Sense Media: reviews written by children'),
    ('commonsensemedia.org/game-reviews/animal-crossing-new-horizons', 'Player and family reviews', 'Common Sense Media: parent review and age guidance'),
]

def describe(url):
    u = urllib.parse.unquote(url)
    host = urllib.parse.urlparse(url).netloc.replace('www.', '')
    path = urllib.parse.urlparse(u).path
    query = urllib.parse.urlparse(u).query
    for key, grp, what in SPECIFIC:
        if key in u:
            return grp, what
    if host == 'nookipedia.com':
        title = path.split('/wiki/', 1)[-1].replace('_', ' ')
        return 'Wiki', 'Rules, facts and figures on: ' + title
    if host == 'raw.githubusercontent.com':
        name = path.rsplit('/', 1)[-1]
        return 'Database', 'Community item database (game version 2.0): ' + name
    if host == 'api.github.com':
        return 'Database', 'List of the database files'
    if host == 'en.wikipedia.org':
        title = path.rsplit('/', 1)[-1].replace('_', ' ')
        if 'New Horizons' in title:
            return 'Encyclopedia', WIKIP['Animal_Crossing:_New_Horizons']
        return 'Encyclopedia', 'Facts and reception of the similar game: ' + title
    if host == 'metacritic.com':
        if 'happy-home' in path:
            return 'Aggregator', 'Player reviews of the DLC Happy Home Paradise'
        if 'critic' in path:
            return 'Aggregator', 'Critic scores and short verdicts'
        return 'Aggregator', 'Player reviews (read and counted for 08 and 09)'
    if host == 'opencritic.com':
        return 'Aggregator', 'Critic average, share recommending and short verdicts'
    if host == 'commonsensemedia.org':
        return 'Player and family reviews', 'Parent guide and adult or child user reviews'
    if host == 'backloggd.com':
        if '/games/' in path:
            return 'Player and family reviews', 'Play time (hours) and rating'
        return 'Player and family reviews', 'Page without review text; nothing used'
    if host == 'review.kakaku.com':
        return 'Japanese', '133 Japanese player reviews and category scores (page of the list)'
    if host == 'famitsu.com':
        if '/news/' in path:
            return 'Japanese', 'CEDEC 2020 talk by the art team (design reasons)'
        return 'Japanese', 'Four Famitsu review scores and comments'
    if host == 'game.watch.impress.co.jp':
        return 'Japanese', 'GAME Watch solo-play review'
    if host in ('nintendo.com', 'nintendo.co.jp', 'animalcrossing.nintendo.com'):
        for k, v in NINTENDO.items():
            if k in u:
                return 'Official', v
        if host == 'animalcrossing.nintendo.com':
            sec = path.strip('/').split('/')[-1]
            return 'Official', 'Official game site: ' + {'new-horizons': 'front page', 'update-3-0': 'version 3.0 update page'}.get(sec, sec.replace('-', ' ') + ' page')
        return 'Official', 'Official page'
    if host in PRESS:
        return 'Press', PRESS[host]
    for h, v in PRESS.items():
        if host.endswith(h):
            return 'Press', v
    if host in GUIDE:
        return 'Guides', GUIDE[host]
    return 'Other', 'Read for background'

ok = [(u, d) for u, d, a in rows if a == 'OK']
bad = [(u, d, a) for u, d, a in rows if a != 'OK']
groups = {}
for u, d in ok:
    g, what = describe(u)
    groups.setdefault(g, []).append((u, d, what))

order = ['Official', 'Wiki', 'Database', 'Press', 'Aggregator', 'Player and family reviews', 'Japanese', 'Guides', 'Encyclopedia', 'Other']
out = ['# Animal Crossing: New Horizons: sources', '',
       'Every page was fetched with the shared tool on the date shown. Pictures come from 17 addresses that are listed one by one in `images/index.md`. '
       'Player and press opinions are summarised in 08 and 09; this file lists where each fact came from.', '',
       'Pages read: %d. Refused, missing or failed: %d.' % (len(ok), len(bad)), '']
for g in order:
    if g not in groups:
        continue
    out += ['## ' + g, '', '| Address | Read | What came from it |', '|---|---|---|']
    for u, d, what in groups[g]:
        out.append('| %s | %s | %s |' % (u.replace('|', '%7C'), d, what))
    out.append('')

out += ['## Refused, missing or failed', '', '| Address | Read | Answer |', '|---|---|---|']
for u, d, a in bad:
    out.append('| %s | %s | %s |' % (u, d, a))
out += ['', '## What is therefore missing', '',
        '- Press reviews of Nintendo Life, GameSpot, The Verge, PCMag, Wired, Ars Technica, VG247, 4Players and The Games Machine: their verdicts are not quoted.',
        '- Player voices on Reddit, GameFAQs, Bell Tree Forums, MobyGames and the review pages of Backloggd: player counts rest on Metacritic, Common Sense Media and Kakaku.com.',
        '- Completion-time statistics from HowLongToBeat; the hours given come from Backloggd and from reviews.',
        '- Villager request list and hourly music titles (the Nookipedia pages were not found): requests are described from other pages; hourly track names are not listed.',
        '- The full furniture list: the community database files Housewares.json (15 MB) and Translations.json (11 MB) were not loaded. A separate count of housewares furniture was not found (looked at the database\'s file list and Nookipedia\'s Furniture page, which gives only the total of 2,076 furniture items as of version 3.0.2).',
        '- Controls and accessibility pages of Twinfinite and Family Gaming Database, and the blind-player article of Audiokinetic.',
        '- Interviews at Video Games Chronicle and CNET; the Japanese complaint wiki (wikiwiki.jp).',
        '- Game engine, and the docked resolution of the original Switch version: not found in any page read.', '']
open(os.path.join(BASE, '12-sources.md'), 'w', encoding='utf-8', newline='').write('\n'.join(out))
print(len(ok), len(bad), {g: len(v) for g, v in groups.items()})
