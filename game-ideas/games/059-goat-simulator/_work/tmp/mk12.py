import re
rows = []
for line in open('_work/tmp/sources.txt', encoding='utf-8'):
    m = re.match(r'\| (http\S+) \| (\S+) \| (\S+) \|', line)
    if m: rows.append(m.groups())

OTHER = {'365450': 'another game (Hacknet)', '410390': 'another game (Warhammer VR)', '2938960': 'a Steam welcome page', '1609': 'another game (Salt and Sanctuary)'}

def what(u):
    l = u.lower()
    if 'wikipedia.org' in l:
        if l.endswith('/wiki/goat_simulator'): return 'Title, developer, dates, platforms, engine, sales, critic scores, development history'
        if 'goat_simulator_3' in l: return 'The sequel (file 10)'
        if 'coffee_stain' in l: return 'Studio facts'
        return 'Facts on that game for file 10'
    if 'goatsimulator.wiki.gg' in l:
        p = u.split('/wiki/')[-1] if '/wiki/' in u else ''
        if not p: return 'Entry page and list of wiki sections'
        q = p.replace('_', ' ').replace('%27', "'").replace('%3F', '?')
        if p.startswith('Category:'): return 'Official wiki list: ' + q[len('Category:'):]
        table = {'Mutator': 'All goat forms and how to unlock them', 'Achievement': 'Achievement list', 'Trophy': 'Trophy places and unlock counts', 'Controls': 'Control table', 'Enemies': 'Enemy list', 'Quests': 'Quest lists', 'Prank': 'PAYDAY pranks', 'NPC': 'People and named characters', 'Humans': 'Townspeople', 'Goat': 'Looks and facts of the goat', 'Vehicle': 'Vehicles'}
        if p in table: return table[p]
        maps = ['GoatVille','Goat_City_Bay','Goat_MMO_Simulator','GoatZ','Goat_Simulator:_Waste_of_Space','Waste_of_Space','Goat_Simulator:_PAYDAY','Goat_Simulator:Payday','GoatVille_High','Goat_Simulator:_Remastered','Mobile_Version','Console_Version','PC_Version','Old-Gen_Console_Version','Goat_Simulator','Tutorial_(GoatZ)']
        if p in maps: return 'Map or version page: ' + q
        places = ['BAAA_Machine','Low_Gravity_Testing_Facility','Pentagram','Space','Harvester','Crane','Buried_Games','Size_Changing_Pit']
        if p in places: return 'Place or object: ' + q
        crew = ['Don_Pastrami','Valentino_Salami','Dolph_Spaghetti','Humphrey_Ciabatta']
        if p in crew: return 'PAYDAY crew member: ' + q
        if re.search(r'(Goat|Mutator|Elf|Toaster|Baguette|Paraglider|Babushka|Bag|Hogtie|Cloud|copter|Goast|Helicopterkin|Limb_Ragdoller|Rocket_Attacher|Oil_Spill|Slap_Stick|Magical_Headbutt|DynamiteGoat)', p): return 'Goat form: ' + q
        return 'Quest page: ' + q
    if 'gamepressure' in l: return 'Guide: basics, controls, tips, statues, achievements' if 'goat-mmo' not in l else 'Guide page on the MMO add-on'
    if 'gamesbeat' in l:
        if 'studio-explains' in l: return 'Developer interview: how they work'
        return 'Step-by-step guide: goals, moves, secrets, places'
    if 'gamesradar' in l:
        return 'Press review (1.5/5) with quote' if 'review' in l else 'Achievement and quest solutions'
    if 'gameskinny' in l:
        return 'Developer interview' if 'interview' in l else 'Patch 1.1: forms, battery and trophy places, achievements'
    if 'pcgamer' in l:
        if 'review' in l: return 'Press review (30/100) with quote'
        if 'mmo-designers' in l: return 'Analysis of the MMO add-on'
        if 'payday' in l: return 'PAYDAY add-on'
        return 'Remastered announcement'
    if any(k in l for k in ['gameinformer','pcworld','denofgeek','gamingbolt','bit-tech','pocket-lint','waytoomany','cubed3','godisageek','destructoid','psu.com','thexboxhub','gamereactor']): return 'Press review: opinion, score, quotes'
    if any(k in l for k in ['pocketgamer','macworld','tapsmart','dreadcentral','gamespew','androidcentral']): return 'Press review or news on the game or an add-on'
    if 'gamedeveloper' in l: return 'Development story, sales, developer statements'
    if 'engadget' in l: return 'Article on the joke simulator genre'
    if 'news.xbox' in l: return 'Developer interview (purgatory, glitches); PAYDAY news'
    if 'blog.playstation' in l: return 'PS3 and PS4 launch notes'
    if 'polygon' in l: return 'Hands-on report; multiplayer and modders'
    if 'themarysue' in l or 'ibtimes' in l: return 'The purgatory theme (developer statements)'
    if 'web.archive' in l: return 'Developer blog: the one-month game jam'
    if 'store.steampowered' in l and 'cc=us' in l: return 'US prices (checked for files 00, 03 and 06)'
    if 'store.steampowered' in l:
        for k, v in OTHER.items():
            if '/app/%s/' % k in l: return 'NOT USED: ' + v
        if '335350' in l: return 'Soundtrack: date, price, rating'
        if '265930' in l: return 'Price, date, features, requirements, store text'
        return 'Add-on or Remastered store page: price, date, store text'
    if 'apps.apple' in l: return 'Phone prices, purchases, version notes, age rating' if 'story' not in l else 'Studio story (phones biggest platform)'
    if 'play.google' in l: return 'Phone ratings, downloads, player comments'
    if 'nintendo.com' in l: return 'Switch version: players, size, date, text'
    if 'playstation.com' in l: return 'Only navigation text; nothing used'
    if 'coffeestain' in l or 'goat-simulator.com' in l: return 'Official pages: features, versions'
    if 'metacritic' in l: return 'Critic and user scores'
    if 'opencritic' in l: return 'NOT USED: ' + OTHER['1609'] if '/1609/' in l else 'Critic average and recommendation rate'
    if 'steamsolo' in l: return 'Guides: achievements, quests, Workshop'
    if 'steamcommunity' in l: return 'Achievement guide with places' if '253625824' in l else 'Steam guide (not read)'
    if any(k in l for k in ['segmentnext','player.one','dtgre']): return 'Guide: unlocking the goat forms'
    if 'namu.wiki' in l: return 'Quest list'
    if 'tvtropes' in l or 'allthetropes' in l: return 'Story, humour, names and their sources'
    if 'pcgamingwiki' in l: return 'Technical: options, frame cap, players, input'
    return 'See notes'

lines = ['# Goat Simulator: sources', '', 'All addresses were read through the shared `gm` tool on 2026-12-25. Wiki and guide pages give facts; reviews give opinions. Picture sources are listed file by file in `images/index.md`.', '']
def table(title, items):
    lines.append('## ' + title); lines.append('')
    lines.append('| Address | Read on | What came from it |'); lines.append('|---|---|---|')
    for u, d in items: lines.append('| %s | %s | %s |' % (u, d, what(u)))
    lines.append('')

ok = [(u, d) for u, d, s in rows if s == 'OK']
def used(u): return not what(u).startswith('NOT USED')
groups = [('Encyclopedias and reference pages', lambda u: any(k in u.lower() for k in ['wikipedia','tvtropes','allthetropes','namu.wiki','pcgamingwiki'])),
          ('Store and official pages', lambda u: any(k in u.lower() for k in ['store.steampowered','apps.apple','play.google','nintendo.com','playstation.com/en-us/concept','coffeestain','goat-simulator.com'])),
          ('Official wiki (goatsimulator.wiki.gg)', lambda u: 'goatsimulator.wiki.gg' in u.lower()),
          ('Guides', lambda u: any(k in u.lower() for k in ['gamepressure','gamesbeat.com/goat-simulator-guide','achievement-and-quest','gameskinny.com/cifer','gameskinny.com/lxw4p','gameskinny.com/77112','gameskinny.com/begkn','gameskinny.com/0sf7j','steamsolo','steamcommunity','segmentnext','player.one','dtgre'])),
          ('Reviews, news, interviews and scores', lambda u: True)]
done = set()
for title, f in groups:
    items = [(u, d) for u, d in ok if u not in done and used(u) and f(u)]
    done.update(u for u, d in items)
    table(title, items)

extra = [('https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ (app 265930)', 'Totals 64,177 good and 6,382 bad; 2,099 reviews sampled (1,099 bad, 1,000 good) for files 08 and 09'),
         ('https://store.steampowered.com/news/app/265930/', 'Patch notes and announcements (19 posts)'),
         ('https://steamcommunity.com/achievements/265930', 'Share of players with each achievement')]
lines.append('## Steam data fetched by the tool'); lines.append('')
lines.append('| Address | Read on | What came from it |'); lines.append('|---|---|---|')
for u, t in extra: lines.append('| %s | 2026-12-25 | %s |' % (u, t))
lines.append('')

bad = {}
for u, d, s in rows:
    if s != 'OK': bad.setdefault(s, []).append((u, d))
MISS = {'REFUSED': {'trueachievements':'achievement walkthrough','goatsimulator.fandom':'fan wiki trophy page','supercheats':'cheat codes and tips','speedrun':'speedrun guide','trustedreviews':'its review','pcgamesn':'its review','escapistmagazine':'its review','theguardian':'its review','pushsquare':'PS4 review','purexbox':'Xbox One review','nintendolife':'Switch review','mobygames':'full credits of GoatZ','toucharcade':'phone news','xboxachievements':'Xbox achievement guides','playstationtrophies':'PlayStation trophy guide','shiftychevre':'form unlock guide','gamerevolution':'its review','ign':'IGN review text (its short verdict is quoted from Metacritic and Wikipedia)','eurogamer':'Eurogamer review and interview','rockpapershotgun':'Waste of Space news','theverge':'MMO add-on interview','gematsu':'Remastered launch news','store.epicgames':'Remastered achievement list','goatsimulator.com':'old official site','gamespot':'PAYDAY news','goatsimulator.wiki.gg':'the list of all wiki pages'},
        'PAUSED': {'steamcommunity':'Steam guide or list not read (site asked for pauses)','apps.apple':'first try paused; read later under the short address'},
        'MISSING': {'goatsimulator.wiki.gg':'wiki page that does not exist','videogamer':'page gone','digitalphablet':'page gone','pushstartplay':'page gone','trucoteca':'page gone','gamingexploits':'page gone','gamepressure':'one page gone','news.xbox':'old address; the working one is listed above','xbox.com':'store address not found'}}
lines.append('## Pages that refused, paused or are missing'); lines.append('')
lines.append('A refusal is final: these were not tried again by another route.'); lines.append('')
lines.append('| Address | Answer | What is therefore missing |'); lines.append('|---|---|---|')
for s in ['REFUSED', 'PAUSED', 'MISSING']:
    for u, d in bad.get(s, []):
        txt = 'see notes'
        for k, v in MISS[s].items():
            if k in u.lower(): txt = v; break
        lines.append('| %s | %s | %s |' % (u, s.lower(), txt))
lines.append('')
nu = [(u, d) for u, d, s in rows if s == 'OK' and not used(u)]
lines.append('## Fetched but not used (wrong page)'); lines.append('')
lines.append('| Address | Read on | Why not used |'); lines.append('|---|---|---|')
for u, d in nu: lines.append('| %s | %s | %s |' % (u, d, what(u)[len('NOT USED: '):]))
lines.append('')
lines += ['## Other limits', '', '- No page with prices for the Switch version was found (the Nintendo page shows none for the game itself).', '- Release date of the Pocket Edition on phones: not found.', '- The full list of the 42 Remastered achievements and the prices of the early Waste of Space funding steps: not found.', '- The reviews were read in part: the sample is 2,099 reviews, not all 70,559.', '- Search for new sites was not possible after the first research round (search budget used up), so later facts come from pages already known and pages they link to.', '']
open('12-sources.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
print('rows', len(rows), 'ok', len(ok), {k: len(v) for k, v in bad.items()}, 'notused', len(nu))
