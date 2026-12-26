import re, collections, sys, io

base = r'D:/Omar Games/games/041-inside'
src = open(base + '/_work/tmp/sources.txt', encoding='utf-8').read().splitlines()
pages = []
for ln in src:
    m = re.match(r'\| (http\S+) \| (\d{4}-\d\d-\d\d) \| (\w+) \|', ln)
    if m:
        pages.append(m.groups())

pics = collections.Counter(re.findall(r'https?://[^ |)]+', open(base + '/images/index.md', encoding='utf-8').read()))

G = 'https://www.gamepressure.com/inside'
GD = 'https://www.gamedeveloper.com'
W = 'https://en.wikipedia.org/wiki/'
S = 'https://store.steampowered.com/app/'
P = 'https://primagames.com/tips/'
F = 'https://www.famitsu.com/news/201901/'
I = 'https://interfaceingame.com/screenshots/inside-'
B = 'https://blog.playdead.com/'
GH = 'https://github.com/playdeadgames/'

groups = []
def group(title, rows):
    groups.append((title, rows))

group('Official pages and reference works', [
    (W + 'Inside_(video_game)', 'team, release dates per platform, engine, development, awards, scores, music through a skull, silicone special edition, story theories'),
    ('https://playdead.com/', 'the studio: founding, size, its games'),
    ('https://playdead.com/games/inside/', 'official description and pictures'),
    ('https://www.pcgamingwiki.com/wiki/Inside', 'engine versions, keys, settings, screen formats, controllers, copy protection, removal from shops; menu pictures'),
    (W + 'Playdead', 'studio history, staff numbers, working methods, later projects, the dispute of 2025'),
    ('https://playdead.com/support/inside', 'PC help: windows, screens, antivirus, controllers'),
    ('https://playdead.com/support/inside/faqandroid.php', 'Android: version needed, resolution per device, pads, refunds'),
    ('https://playdead.com/support/inside/faqios.php', 'iPhone and iPad: mute switch, family sharing, resolution and stutter'),
])

group('Guides and walkthroughs', [
    ('https://primagames.com/tips/inside-game-find-all-14-secret-orb-locations', 'where the 14 orbs are'),
    ('https://primagames.com/coverage/playdeads-inside-game-walkthrough-and-guide-find-all-hidden-orb-collectibles-and-secret-ending', 'overview of areas, orbs, secret ending'),
    ('https://shacknews.com/article/95639/inside-all-collectibles-and-secrets-the-last-one-achievement', 'orbs with their load points; the hidden ending'),
    ('https://www.shacknews.com/article/95639/inside-all-collectibles-and-secrets-the-last-one-achievement', 'the same article under its second address'),
    (G, 'contents of the full guide'),
    (G + '/advices/z0904c', 'general advice: controls, breath, dangers'),
    (G + '/forest/z2904e', 'area walkthrough: forest'),
    (G + '/farm/z3904f', 'area walkthrough: farm, chicks, barn'),
    (G + '/city/ze9050', 'area walkthrough: city'),
    (G + '/factory/zf9051', 'area walkthrough: factory, queue timing'),
    (G + '/metro-flooded-underground-artificial-forest/z09052', 'area walkthrough: flooded underground, submarine'),
    (G + '/mine/z19053', 'area walkthrough: mine'),
    (G + '/range-bridge/z29054', 'area walkthrough: shock waves'),
    (G + '/flooded-base/z39055', 'area walkthrough: flooded base, water child'),
    (G + '/research-facility-experimental-area/z49056', 'area walkthrough: upper water, experimental area'),
    (G + '/research-facility-interior-and-the-research-object/z59057', 'area walkthrough: offices, the Huddle, escape'),
    (G + '/achievements-and-hidden-ending/z69058', 'the 14 achievements, secret code, hidden ending'),
    ('https://www.ludo.guide/guide/inside', 'walkthrough split by load point, first squares'),
    ('LUDO', 'one walkthrough page per load point; used: chapters 04 to 09, 11 to 34 and 36 to 42 (address ends in chapter-04, chapter-05 and so on)'),
    (P + 'playdeads-inside-game-walkthrough-forest', 'walkthrough: Forest'),
    (P + 'playdeads-inside-game-walkthrough-farm', 'walkthrough: Farm'),
    (P + 'playdeads-inside-game-walkthrough-factory', 'walkthrough: Factory'),
    (P + 'playdeads-inside-game-walkthrough-subway', 'walkthrough: Subway'),
    (P + 'playdeads-inside-game-walkthrough-depths', 'walkthrough: Depths'),
    (P + 'inside-game-walkthrough-mines', 'walkthrough: Mines'),
    (P + 'inside-game-walkthrough-bridge', 'walkthrough: Bridge'),
    (P + 'inside-game-walkthrough-flooded-base', 'walkthrough: Flooded Base'),
    (P + 'inside-game-walkthrough-facility-entrance', 'walkthrough: Facility Entrance'),
    (P + 'inside-game-walkthrough-research-facility-end', 'walkthrough: Research Facility and end'),
    (P + 'inside-game-how-unlock-secret-ending', 'the hidden ending step by step'),
])

group('Developers: interviews, blog, talks, making-of', [
    (F + '04170111.html', 'interview part 1 (Japanese, our translation): Jensen and producer Wibroe on the company and Limbo'),
    (F + '05170187.html', 'part 2: how artists and the game designer work'),
    (F + '06170188.html', 'part 3: lead animator on the Huddle'),
    (F + '07170193.html', 'part 4: Jensen on themes, no design documents'),
    (B, 'index of the studio blog'),
    (B + 'articles/inside_presentations/inside_publications.html', 'list of 14 technical talks'),
    (B + 'articles/the_lighting_of_inside/lighting_of_inside.html', 'how all light is built from hand-placed layers; pictures'),
    (B + 'articles/the_weight_of_detail/weight_of_detail.html', 'flickering lamps, faked glow, detail in bare rooms; pictures'),
    (B + 'articles/the_bits_and_pieces/bits_and_pieces.html', 'props, plain materials, Cold War gear; pictures'),
    (B + 'articles/StarfishRig/StarfishRig.html', 'the six-bone crowd figure'),
    ('https://loopit.dk/', 'site of a Playdead graphics programmer (only a title)'),
    ('https://loopit.dk/banding_in_games.pdf', 'talk paper on colour banding'),
    (GH + 'publications', 'list of published talk files'),
    (GH + 'publications/blob/master/README.md', 'the same collection, its short description'),
    (GH + 'publications/blob/master/INSIDE/schmid-ITU_2016-INSIDE_Audio.pdf', 'only the file page; the paper itself could not be read'),
    (GH + 'temporal', 'the smoothing method the studio released'),
    ('https://80.lv/articles/the-rendering-of-inside-low-complexity-high-fidelity', 'short note on the rendering talk'),
    (GD + '/programming/gdc-2016-i-limbo-i-devs-share-tips-on-coding-games-with-striking-art-styles', 'announcement of the rendering talk'),
    ('https://gamedeveloper.com/programming/video-how-playdead-rendered-the-unique-visuals-of-i-inside-i-', 'what the rendering talk covers'),
    ('https://gamedeveloper.com/audio/video-designing-the-audio-for-i-inside-i-a-game-that-listens', 'the sound talk: audio and game feeding each other'),
    ('https://www.mcvuk.com/heard-about-how-playdead-used-a-real-human-skull-for-insides-audio/', 'sound designer Andersen: skull, breathing, death sounds'),
    ('https://gamedeveloper.com/design/the-unstructured-creative-process-that-brought-i-inside-i-to-life', 'artist Petreman on the working process'),
    ('https://gamedeveloper.com/design/developers-provide-their-spoiler-free-take-on-i-inside-i-', 'other developers on what works in the game'),
    ('https://jeremyhosking.medium.com/inside-inside-3c55746dc46c', 'interview with former level designer Buchardt: history, cut ideas, orbs, achievements, Huddle; pictures'),
    ('https://www.pcgamer.com/how-rembrandt-princess-mononoke-and-an-emu-with-arms-inspired-insides-flesh-potato/', 'how the Huddle moves and looks (GDC 2017); pictures'),
    ('https://www.gameinformer.com/b/features/archive/2016/07/04/10-things-you-may-have-missed-in-inside.aspx', 'ten hidden details; pictures'),
    (GD + '/design/at-gdc-2017-you-ll-see-how-i-inside-i-s-final-surprise-was-made', 'announcement of the Huddle talk'),
    ('https://pcgamer.com/limbo-and-inside-developer-is-tired-of-the-limitations-of-2d-games', 'the studio and its next game'),
    ('https://www.pcgamer.com/inside-and-limbo-dev-is-reportedly-working-on-a-science-fiction-project/', 'the studio and its next game'),
])

group('Press reviews and player scores', [
    ('https://www.pcgamer.com/inside-review/', 'review (76): length, price, violence, thin ideas; pictures'),
    ('https://www.gamesradar.com/uk/inside-review/', 'review: controls, retries, sound'),
    ('https://www.godisageek.com/reviews/inside-review/', 'review: teaching, difficulty, ending'),
    (G.replace('/inside', '') + '/editorials/reviews/inside-review-enthralled-by-the-creators-of-limbo/z7cd', 'review (9.0): look, story, controls; pictures'),
    ('https://www.destructoid.com/reviews/review-inside/', 'review (9.5): puzzles, price of 19.99 USD'),
    ('https://time.com/4380020/inside-review', 'review (5 of 5)'),
    ('https://kotaku.com/inside-the-limbo-crews-new-game-is-utterly-fantastic-1781818278', 'review: length, humour, second run'),
    ('https://kotaku.com/the-wild-theories-behind-insides-secret-ending-1783552341', 'theories on the hidden ending'),
    ('https://www.cubed3.com/games/reviews/pc/inside-2', 'review (8): controls, last part, theme'),
    ('https://www.theaureview.com/games/video-games-review-inside-ps4-2016/', 'review (9): learning, sound, water'),
    ('https://opencritic.com/game/2848/inside/reviews?sort=score', 'overall score and highest critic lines'),
    ('https://opencritic.com/game/2848/inside/reviews?sort=score-low', 'lowest critic scores with reasons'),
    ('https://www.metacritic.com/game/inside/', 'scores per platform'),
    ('https://www.metacritic.com/game/inside/critic-reviews/?platform=pc', 'PC critic reviews'),
    ('https://www.metacritic.com/game/inside/user-reviews/?platform=pc', 'player scores and player texts, PC'),
    ('https://www.metacritic.com/game/inside/user-reviews/?platform=playstation-4', 'player scores and player texts, PS4'),
])

group('Shops of the consoles and phones', [
    ('https://itunes.apple.com/app/id1201642309', 'price on iPhone, rating, size, age, system needs, a player review on touch controls'),
    ('https://play.google.com/store/apps/details?id=com.playdead.inside.full', 'Android version: downloads, age rating, date of update'),
])

group('Menu pictures and screen descriptions', [
    ('https://interfaceingame.com/games/inside/', 'list of screens; pictures of start and menus'),
    (I + 'start-screen/', 'start screen'), (I + 'main-menu/', 'main menu'), (I + 'catch/', 'screen page'),
    (I + 'jump/', 'screen page'), (I + 'hide/', 'screen page'), (I + 'graphics/', 'screen page (same picture as main menu)'),
    (I + 'settings/', 'screen page (same picture as main menu)'), (I + 'exit-the-game/', 'quit question'),
    (I + 'hidden-light-orbs/', 'screen page'), (I + 'run/', 'screen page'), (I + 'controller/', 'controller page'),
    (I + 'keyboard/', 'keyboard page'),
])

group('For the similar games (file 10)', [
    (W + 'Limbo_(video_game)', 'Limbo: release, design method, sales, scores'),
    (W + 'Little_Nightmares', 'Little Nightmares: story, sales, scores'),
    (W + 'Little_Nightmares_II', 'Little Nightmares II: release, sales, scores'),
    (W + 'Little_Nightmares_III', 'Little Nightmares III: maker, reception'),
    (W + 'Reanimal', 'Reanimal: release, co-op, added chapters, Friend Pass'),
    (W + 'Planet_of_Lana', 'Planet of Lana: design history, reception'),
    (W + 'Planet_of_Lana_II', 'part II: release'),
    (W + 'Cocoon_(video_game)', 'Cocoon: maker, design changes, reception'),
    (W + 'Somerville_(video_game)', 'Somerville: studio, reception'),
    (W + 'Far:_Lone_Sails', 'FAR: Lone Sails: maker, reception'),
    (W + 'Gris', 'GRIS: theme, access, sales'),
    (W + 'Black_the_Fall', 'Black the Fall: background, reception'),
    (W + 'Carrion_(video_game)', 'Carrion: release, reception'),
    (W + 'Oddworld:_Abe%27s_Oddysee', 'Abe: rules of steering and saving, sales'),
    (W + 'Another_World_(video_game)', 'Another World: making, sales, reception'),
    (W + 'Monochroma', 'Monochroma: reception'),
    (W + 'Bramble:_The_Mountain_King', 'Bramble: reception'),
    (W + 'Stela_(video_game)', 'Stela: scores, removal from Steam'),
    (W + 'Heart_of_Darkness_(video_game)', 'Heart of Darkness: theme, long development'),
    (S + '48000/', 'Steam page: player score (Limbo)'),
    (S + '424840/', 'Steam page: player score (Little Nightmares)'),
    (S + '860510/', 'Steam page: player score (Little Nightmares II)'),
    (S + '1392860/', 'Steam page: player score (Little Nightmares III)'),
    (S + '1497440/', 'Steam page: player score (Cocoon)'),
    (S + '1608230/', 'Steam page: player score (Planet of Lana)'),
    (S + '1671410/', 'Steam page: player score (Somerville)'),
    (S + '2129530/', 'Steam page: player score (Reanimal)'),
    (S + '609320/', 'Steam page: player score (FAR)'),
    (S + '683320/', 'Steam page: player score (GRIS)'),
    (S + '308060/', 'Steam page: player score (Black the Fall)'),
    (S + '953490/', 'Steam page: player score (Carrion)'),
    ('https://www.gamesradar.com/little-nightmares-review/', 'review of Little Nightmares'),
    ('https://www.gamesradar.com/little-nightmares-2-review/', 'review of Little Nightmares II'),
    ('https://www.gamesradar.com/planet-of-lana-review/', 'review of Planet of Lana'),
    ('https://www.gamesradar.com/cocoon-review/', 'review of Cocoon'),
    ('https://www.gamesradar.com/somerville-review/', 'review of Somerville'),
    ('https://www.pcgamer.com/somerville-review/', 'review of Somerville (45)'),
    ('https://www.pcgamer.com/games/horror/reanimal-review', 'review of Reanimal (74)'),
    ('https://www.pcgamer.com/gris-review/', 'review of GRIS'),
    ('https://www.pcgamer.com/carrion-review/', 'review of Carrion (72)'),
    ('https://www.metacritic.com/game/black-the-fall/critic-reviews/?platform=pc', 'critic lines on Black the Fall'),
    ('https://www.metacritic.com/game/black-the-fall/critic-reviews/?platform=xbox-one', 'price and length of Black the Fall, critic lines'),
    ('https://www.metacritic.com/game/gris/critic-reviews/?platform=pc', 'critic lines on GRIS, its length'),
    ('https://www.metacritic.com/game/carrion/critic-reviews/?platform=pc', 'critic lines on Carrion, its length'),
    ('https://www.metacritic.com/game/planet-of-lana/critic-reviews/?platform=pc', 'critic lines on Planet of Lana'),
    ('https://opencritic.com/game/19727/reanimal/reviews?sort=score-low', 'weakest critic lines on Reanimal'),
    ('https://opencritic.com/game/6058/far-lone-sails/reviews?sort=score-low', 'weakest critic lines on FAR'),
    ('https://www.slantmagazine.com/games/far-lone-sails/', 'review of FAR (lowest)'),
    ('https://gameinformer.com/games/far_lone_sails/b/pc/archive/2018/05/18/far-lone-sails-game-informer-review.aspx', 'review of FAR'),
])

group('For our own ideas (file 11): nearest things found by two searches', [
    ('https://www.pcgamer.com/public-sign-puzzler-the-pedestrian-is-out-on-steam', 'The Pedestrian: puzzles with public signs'),
    ('https://store.steampowered.com/app/4942000', 'Blend In: multiplayer hide and seek by moving like a crowd'),
])

unused = [
    ('https://opencritic.com/game/14034/somerville', 'a wrong page under this number (The Oregon Trail)'),
    (S + '234940/', 'Steam number of another game (The 39 Steps), not Another World'),
    ('https://www.pocketgamer.com/articles/076339/inside-review/', 'a guessed article number that was a different article'),
    ('https://www.nintendo.com/us/store/products/inside-switch/', 'only an empty page frame'),
    ('https://store.playstation.com/en-us/concept/222843', 'only an empty page frame'),
    ('https://www.ludo.guide/guide/inside/chapter-10', 'holds text about another game'),
    ('https://www.ludo.guide/guide/inside/chapter-35', 'holds the main page of the site, not the chapter'),
]

lost = {
    'audiokinetic.com': 'maker of the sound engine: an article on the audio of Inside; missing: technical detail of the sound system',
    'audiotechnology.com': 'sound article; missing: more on recording',
    'thesoundarchitect.co.uk': 'interview with the sound designer; missing: his own words from it',
    'github.com/playdeadgames/publications/tree': 'folder with the talk files; missing: slides on Huddle, audio, rendering, phone version',
    'github.com/playdeadgames/publications/raw': 'the audio paper itself',
    'loopit.dk/rendering_inside.pdf': 'rendering slides (file too large for the tool); missing: graphics numbers from them',
    'gdconf.com': 'an older announcement, page gone',
    'giantbomb.com': 'review; missing: its criticism',
    'gamespot.com': 'review (8 per Wikipedia); missing: its text',
    'polygon.com': 'review at its old address, gone',
    'theguardian.com': 'review; missing: its text',
    'birthmoviesdeath.com': 'review, no connection',
    'pushsquare.com': 'review of the PS4 version',
    'nintendolife.com': 'review of the Switch version',
    'trueachievements.com': 'review and achievement notes',
    'xbox.com': 'Xbox shop page, address gone; missing: Xbox price today',
    'toucharcade.com': 'two reviews of the phone version; missing: press opinion on touch controls',
    'appunwrapper.com': 'phone walkthrough, guessed address gone',
    'rockpapershotgun.com': 'making-of article (retold by Game Developer)',
    'mobygames.com': 'screenshot collection',
    'howlongtobeat.com': 'playing times of many players; missing: an average from them',
    'en.wikipedia.org/wiki/Little_Nightmares_(video_game)': 'wrong address, the right page is listed above',
    'en.wikipedia.org/wiki/White_Shadows': 'no such page; that game was left out',
    'pcgamer.com/reanimal-review': 'wrong address, the right one is listed above',
    'pcgamer.com/far-lone-sails-review': 'no such review page',
}

ok = [p for p in pages if p[2] == 'OK']
bad = [p for p in pages if p[2] != 'OK']
status_word = {'REFUSED': 'refused', 'MISSING': 'page gone', 'FAILED': 'failed'}

listed = set()
def has(u):
    return any(a == u for a, _, _ in ok)

def norm_gd(u):
    return u

out = ['# Inside: sources', '',
       'Every page was read on 2026-12-25 unless a row says otherwise. Pages were fetched with the project tool, which follows robots.txt and stops where a site refuses.', '',
       '## Collected for this manual by the project (our main material)', '',
       '| Address | Read | What came from it |', '|---|---|---|',
       '| https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ (app 304430) | 2026-12-25 | the 2,098 fetched player reviews (2,095 with text): all likes, dislikes, quotes and counts |',
       '| https://store.steampowered.com/app/304430/ | 2026-12-25 | name, developer, date, price, languages, features, system needs, reviews per month; screenshots |',
       '| https://store.steampowered.com/news/app/304430/ | 2026-12-25 | the five announcements and patch notes |',
       '| https://steamcommunity.com/achievements/304430 | 2026-12-25 | the 14 achievements with their shares of players |',
       '']

used_urls = set()
for title, rows in groups:
    out += ['## ' + title, '', '| Address | Read | What came from it | Pictures kept |', '|---|---|---|---|']
    for url, note in rows:
        if url == 'LUDO':
            chs = [u for u, d, s in ok if re.match(r'https://www\.ludo\.guide/guide/inside/chapter-\d+$', u) and u.split('-')[-1] not in ('10', '35')]
            used_urls.update(chs)
            out.append('| https://www.ludo.guide/guide/inside/chapter-NN (%d pages) | 2026-12-25 | %s | 0 |' % (len(chs), note))
            continue
        if not has(url):
            print('NOT IN FETCH LOG (check):', url)
        used_urls.add(url)
        n = pics.get(url, 0)
        out.append('| %s | 2026-12-25 | %s | %s |' % (url, note, n if n else '-'))
    out.append('')

# pictures from addresses not in any table
extra = [(u, n) for u, n in pics.items() if u not in used_urls and u != 'https://store.steampowered.com/app/304430/']
for u, n in extra:
    print('PICTURE SOURCE NOT LISTED:', u, n)

out += ['Each kept picture names its own source page in `images/index.md`; the column above counts them. The store page of the game itself (first table) gave %d pictures.' % pics.get('https://store.steampowered.com/app/304430/', 0), '']

out += ['## Opened but not used', '', '| Address | Why |', '|---|---|']
for u, why in unused:
    used_urls.add(u)
    out.append('| %s | %s |' % (u, why))
out.append('')

out += ['## Pages that refused, were gone or failed', '', '| Address | What happened | What it is, and what is therefore missing |', '|---|---|---|']
for u, d, s in bad:
    note = None
    for key, val in lost.items():
        if key in u:
            note = val
            break
    if note is None:
        print('NO NOTE FOR BAD PAGE:', u)
        note = 'not read'
    out.append('| %s | %s | %s |' % (u, status_word[s], note))
out.append('')

out += ['## Not found anywhere we looked', '',
        '- Sales figures for Inside (Wikipedia, studio pages, press).',
        '- Official names of the places and load points after number 58 (guides).',
        '- A picture of a death, of the LOAD screen and of the touch controls (press, interfaceingame, app shops).',
        '- Jump height, running speed and other measured rule numbers (talks and blog).',
        '- The Android price (Google Play page).',
        '- An average playing time from HowLongToBeat (refused).',
        '- The talk slides and videos (refused or too large; video pages are not read by programs).',
        '- A separately sold soundtrack album (Wikipedia, store).',
        '- How the boy takes off the helmet after the mine (guides).',
        '- Sites known to refuse programs were not asked: IGN, Eurogamer, Fandom, GOG, StrategyWiki, YouTube.',
        '']

left = [u for u, d, s in ok if u not in used_urls]
for u in left:
    print('OK PAGE NOT ASSIGNED:', u)

open(base + '/12-sources.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('written; ok pages', len(ok), 'bad', len(bad))
