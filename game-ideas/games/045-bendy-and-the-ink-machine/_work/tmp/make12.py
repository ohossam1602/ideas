"""Build 12-sources.md from the table 'gm sources' wrote into tmp/sources.txt."""
import re
base = r'D:/Omar Games/games/045-bendy-and-the-ink-machine/'
rows = []
for line in open(base + '_work/tmp/sources.txt', encoding='utf-8'):
    m = re.match(r'\| (https?://\S+) \| (\S+) \| (\w+) \|', line.strip())
    if m:
        rows.append(m.groups())

# group, key in address, what came from it (first match wins)
W = 'https://bendy.wiki.gg/wiki/'
desc = [
 ('community', 'id=3808857145', 'a collectible map guide: map pictures only, Steam marks it removed; no layout text, nothing used'),
 ('other', 'en.wikipedia.org/wiki/Bendy_(franchise)', 'sequel and small games, books, short cartoons, film'),
 ('news', 'bloody-disgusting.com/video-games/3808478', 'that Secrets of the Machine was free, and what it is'),
 ('other', 'store.steampowered.com/search/?term=Secrets', 'store search; it showed a program no results, nothing used'),
 ('wiki', 'Chapter_1_-_Moving', 'walkthrough, rooms, tasks of chapter 1'),
 ('wiki', 'Chapter_2_-_The_Old', 'walkthrough, music puzzle, chase of chapter 2'),
 ('wiki', 'Chapter_3_-_Rise', 'walkthrough, errands, paths, lift floors of chapter 3'),
 ('wiki', 'Chapter_4_-_Colossal', 'walkthrough, puzzles, bosses of chapter 4'),
 ('wiki', 'Chapter_5_-_The_Last', 'walkthrough and ending of chapter 5; pictures'),
 ('wiki', 'The_Archives', 'the museum after the end'),
 ('wiki', 'List_of_update_patches', 'version history'),
 ('wiki', 'Version_', 'patch notes of single versions'),
 ('wiki', 'Remastered_Edition', 'what the remasters changed'),
 ('wiki', 'Ink_Demon%27s_Eve', 'seasonal event'),
 ('wiki', 'Category:Update_patches', 'list of patch pages'),
 ('wiki', 'List_of_achievements', '61 achievements and their conditions'),
 ('wiki', 'List_of_enemies', 'enemy types, health and damage'),
 ('wiki', 'List_of_items', 'items'),
 ('wiki', 'List_of_interactables', 'usable objects'),
 ('wiki', 'List_of_locations', 'room lists of all chapters'),
 ('wiki', 'List_of_audio_logs', 'audio logs with speakers and places; the normal-map remark of theMeatly'),
 ('wiki', 'List_of_Easter_eggs', 'secrets, radios, developer rooms'),
 ('wiki', 'List_of_memos', 'letters'),
 ('wiki', 'Category:Minigames', 'list of minigames'),
 ('wiki', 'List_of_bugs', '67 known bugs; bug pictures'),
 ('wiki', 'List_of_music_tracks', 'music tracks'),
 ('wiki', 'Official_Soundtrack', 'soundtrack'),
 ('wiki', 'List_of_scrapped_content', 'cut content, checkers game, early picture of the safehouse'),
 ('wiki', 'Credits_', 'who made what'),
 ('wiki', 'List_of_characters', 'cast list'),
 ('wiki', 'out-of-bounds', 'hidden things outside the rooms'),
 ('wiki', 'pre-updated_builds', 'older versions'),
 ('wiki', 'prototype_demo', 'first demo'),
 ('wiki', 'Category:Images', 'picture list'),
 ('wiki', 'Category:Bendy', 'page list'),
 ('wiki', W + 'Bendy_and_the_Ink_Machine', 'overview, facts, pictures'),
 ('wiki', W, 'facts and pictures on the character, enemy, item or room in the address'),
 ('official', 'steamcommunity.com/stats', 'global achievement percentages'),
 ('official', 'joeydrewstudios.com/batim', 'official page: stores and platforms'),
 ('official', 'store.steampowered.com/app/3966680', 'soundtrack add-on'),
 ('interview', 'gamedeveloper.com', 'talk by theMeatly, July 2017: origin, name, chapters'),
 ('interview', 'consafosmag', 'interview with Mike Mood, Feb 2018: team, time per chapter'),
 ('interview', 'gamereactor.eu/creating', 'interview with Mike Mood, Dec 2018: design rules, BioShock'),
 ('interview', 'shacknews', 'Rooster Teeth Games interview, 2018: episodes'),
 ('interview', 'chapter-3-mike-mood', 'interview, Oct 2017: making of chapter 3'),
 ('interview', 'one-year-later', 'player numbers and team, Feb 2018'),
 ('interview', 'how-bendy-ink-machine-lived', 'downloads, videos, young players, July 2017'),
 ('interview', 'newsweek.com/bendy-ink-machine-chapter-4-906038', 'making of chapter 4, May 2018'),
 ('press', 'culturedvultures', 'review 5.5/10'),
 ('press', 'gaming-age', 'review B-'),
 ('press', 'worthplaying', 'review 9.5/10'),
 ('press', 'useapotion', 'review 7/10'),
 ('press', 'thexboxhub', 'Xbox One review'),
 ('press', 'gamingtrend', 'review 90/100'),
 ('press', 'impulsegamer', 'review 78/100'),
 ('press', 'gamecritics.com/eugene', 'review 6.5/10 (live page)'),
 ('press', 'gamereactor.eu/bendy-and-the-ink-machine-review', 'Xbox One review 8/10'),
 ('press', 'relyonhorror', 'review of chapters 1-3, 7/10'),
 ('press', 'playstationlifestyle.net/2018/11/27/bendy-and-the-ink-machine-review/', 'PS4 review'),
 ('press', 'chapter-3-review-120462', 'review of chapter 3'),
 ('press', 'thegww', 'Switch review'),
 ('press', 'ani-game', 'Switch review'),
 ('press', 'gamepitt', 'PS4 review'),
 ('press', 'cgmagonline', 'Xbox One review 7/10'),
 ('press', 'nintendo-insider', 'Switch review 6/10'),
 ('press', 'vgchartz.com/article/464981', 'Xbox Series review 5/10'),
 ('press', 'opencritic', 'critic scores'),
 ('press', 'metacritic.com/game/bendy-and-the-dark-revival', 'scores of the sequel'),
 ('press', 'metacritic', 'critic and user scores'),
 ('news', 'player.one/games', 'list of Player.One articles on the game'),
 ('news', 'pocketgamer', 'free on Epic, 2025'),
 ('news', 'indiegamebundles', 'free on Epic, 2025'),
 ('news', 'scottishgames', 'PS5 and Xbox Series edition, port studio, April 2025'),
 ('news', 'gamespress', 'announcement of the new console versions, April 2025'),
 ('news', 'tesuragames', 'Switch boxed version, February 2026'),
 ('news', 'vgchartz.com/article/464459', 'launch date of the new console versions'),
 ('other', 'en.wikipedia.org/wiki/Bendy_and_the_Ink_Machine', 'overview, release dates, reception'),
 ('other', 'pcgamingwiki', 'PC settings, inputs, save folder'),
 ('other', 'wikiquote', 'spoken lines and tape texts'),
 ('other', 'tvtropes', 'story devices, trivia'),
 ('other', 'web.archive.org/web/20190516060929', 'archived copy of the GameCritics review (read first; the live page was read later and agrees)'),
 ('other', 'web.archive.org', 'archived studio news posts (live pages gone, 404)'),
 ('stores', 'apps.apple.com', 'iOS: price, version, rating'),
 ('stores', 'play.google.com', 'Android: rating, downloads, user remarks'),
 ('stores', 'nintendo.com', 'Switch: size, date, rating'),
 ('stores', 'microsoft.com', 'Xbox: price, features, bundle'),
 ('stores', 'store.playstation.com', 'PlayStation: price and ratings'),
 ('community', 'steamcommunity.com/app/622650/guides', 'list of player guides'),
 ('community', 'id=1896583376', 'player guide to the achievements (save folder, soup places, challenge rules)'),
 ('similar', 'en.wikipedia.org/wiki/', 'facts on a similar game (files 10, 11)'),
 ('similar', 'store.steampowered.com/app/', 'Steam page of a similar game: maker, date, review share'),
]
titles = [('official', 'Official and Valve pages'), ('wiki', 'Official community wiki (bendy.wiki.gg)'),
          ('interview', 'Developer interviews'), ('press', 'Press reviews and scores'), ('news', 'News'),
          ('stores', 'Stores'), ('community', 'Steam community'), ('other', 'Other'),
          ('similar', 'Similar games')]
groups = {k: [] for k, _ in titles}
missing, refused = [], []
for url, date, state in rows:
    if state == 'MISSING':
        missing.append(url); continue
    if state in ('REFUSED', 'PAUSED') or 'entertainment-focus' in url:
        refused.append((url, state)); continue
    for g, key, what in desc:
        if key in url:
            groups[g].append((url, what)); break
    else:
        raise SystemExit('no description: ' + url)

out = ['# Bendy and the Ink Machine: sources', '',
 'All pages read on 2026-12-25. Pages were fetched with the shared tool, one request a second per site. '
 'Reviewer names were not kept.', '',
 '## Collected data', '',
 '| Source | Address | What came from it |', '|---|---|---|',
 '| Steam reviews (Valve\'s review interface) | https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ | 33,932 positive and 4,165 negative in all; a sample of 1,099 + 1,099, of which 2,191 with text were read |',
 '| Steam store facts | https://store.steampowered.com/app/622650/ | price, languages, reviews per period |',
 '| Steam news and patch notes | https://store.steampowered.com/news/app/622650/ | 27 posts |',
 '| Steam achievement page | https://steamcommunity.com/achievements/622650 | achievement names and shares |', '']
for k, t in titles:
    if not groups[k]:
        continue
    out += ['## ' + t, '', '| Address | What came from it |', '|---|---|']
    out += ['| %s | %s |' % (u, w) for u, w in groups[k]]
    out.append('')
out += ['## Pictures', '',
 'The 100 pictures come from 57 addresses (Steam store and community screenshots, the wiki, press and store pages); each is listed beside its picture in `images/index.md`.', '',
 '## Refused, paused or blocked, and what is therefore missing', '',
 '| Address | Answer | Missing because of it |', '|---|---|---|']
lost = [
 ('nintendolife', 'the text of its Switch review (score 60 is known from Metacritic)'),
 ('well-played', 'one review'), ('helyonhorror', 'one review of chapters 1-3'), ('vgculturehq', 'one Switch review'),
 ('neowin', 'nothing; other news pages cover the Epic giveaway'), ('File:', 'one wiki picture file'),
 ('riotpixels', 'screenshots'), ('mobygames', 'screenshots, some credits'), ('1444112190', 'nothing; the right App Store page was read'),
 ('toucharcade', 'phone reviews'), ('xblafans', 'text of one Xbox review (score 80 known from Metacritic)'),
 ('rockpapershotgun', 'nothing of weight'), ('4players', 'text of the German review (score 70 known from Metacritic)'),
 ('epicgames', 'the Epic store page: price and rating there'), ('trueachievements', 'how long the achievements take'),
 ('howlongtobeat', 'average play times'), ('Special:Search', 'nothing; wiki search is closed to programs'),
 ('gamezebo', 'one walkthrough'), ('giantbomb', 'screenshots'), ('gamespot', 'screenshots'),
 ('neoseeker', 'guides'), ('supercheats', 'guides'), ('electricbento', 'one review'),
 ('entertainment-focus', 'one PS4 review (a robot check, not passed)'),
 ('id=1499572938', 'a player map of the soup cans'), ('id=3808857145', 'collectible maps: floor plans of chapters 3 to 5 were not obtained'),
]
for url, state in refused:
    why = next((w for key, w in lost if key in url), 'not stated')
    st = {'REFUSED': 'refused to programs or unreachable', 'PAUSED': 'site asked for a pause', 'OK': 'robot check'}[state]
    out.append('| %s | %s | %s |' % (url, st, why))
out += ['', 'IGN, Eurogamer, Fandom wikis, GOG, StrategyWiki and YouTube are known to refuse programs and were not tried. So no video was watched: statements on movement and timing come from text and stills.', '',
 '## Tried and not found (no page at that address)', '', ', '.join(missing), '',
 '## Notes on method', '',
 '- Web search: the shared search budget ran out in the night of 25 December; the work then went on from known addresses. Four later searches: three checked the ideas in file 11 (their result pages, for example small games on itch.io, were seen only as search summaries, not opened), one that the small game Secrets of the Machine was free (the article it found was then read).',
 '- Archived copies (web.archive.org): five news posts of Joey Drew Studios whose live pages are gone, and one copy of the GameCritics review. The GameCritics page was later read live. Two pictures that came through the archive were not kept.',
 '- Not found anywhere we looked: sales figures of the game, average play time from a time-tracking site, the Steam share of 35 hidden achievements, floor plans of chapters 3 to 5 (only a removed Steam guide, 3808857145, shows collectible maps; its pictures were not taken).',
 '']
open(base + '12-sources.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('rows', len(rows), 'missing', len(missing), 'refused', len(refused), {k: len(v) for k, v in groups.items()})
