import sys, re, json
from collections import Counter, defaultdict
sys.path.insert(0, r'D:\Omar Games\games\023-animal-crossing-new-horizons\_work\tmp')
from db import load

def clean(s):
    t = str(s).translate(str.maketrans({'\u2013': '-', '\u2014': '-', '\u2018': "'", '\u2019': "'", '\u201c': '"', '\u201d': '"', '\u00a0': ' '}))
    return re.sub(r'\s+', ' ', t).strip()

def cap(s):
    return s[:1].upper() + s[1:]

def months(x):
    return '; '.join(clean(m) for m in x['hemispheres']['north']['months'])

def hours(x):
    return '; '.join(clean(t) for t in x['hemispheres']['north']['time'])

out = []
w = out.append

fish = sorted(load('fish-json'), key=lambda x: x['num'])
bugs = sorted(load('insects-json'), key=lambda x: x['num'])
sea = sorted(load('sea-20creatures-json'), key=lambda x: x['num'])
fossils = load('fossils-json')
art = load('artwork-json')
gyr = load('gyroids-json')
vil = load('villagers-json')
tools = load('tools-goods-json')
rec = load('recipes-json')
mus = load('music-json')
ach = load('achievements-json')

w('# Animal Crossing: New Horizons: content')
w('')
w('Marked **not for ours** = content we do not copy; each has a clean substitute, here or in the Drop table of `11-how-ours-could-be-better.md`.')
w('')
w('Counts and tables come from the community item spreadsheet (file set "animal-crossing master"), which shows the game as of version 2.0; items added by 3.0 (January 2026) are missing unless said. Months are for the Northern Hemisphere. Sale prices are what Nook\'s Cranny pays. Places and rules come from Nookipedia; full list in `12-sources.md`.')
w('')
w('## The whole inventory at a glance')
w('')
w('| Group | Count | Note |')
w('|---|---|---|')
rows = [
 ('Fish / bugs / sea creatures', '80 / 80 / 40', 'all listed below'),
 ('Fossil pieces', str(len(fossils)), 'skeleton parts and single finds'),
 ('Artworks', '70 entries', '43 genuine and 27 forged versions'),
 ('Gyroids', '36 kinds, 188 colour variants', 'from boat-tour islands'),
 ('Villagers', '413', 'Nookipedia lists 417 after 3.0'),
 ('DIY recipes', '924', '783 crafting and 141 cooking (Nookipedia)'),
 ('Tools and hand items', str(len(tools)), 'includes drinks and wands (wands **not for ours**: magic)'),
 ('Nook Miles achievements', '96 with 315 tiers', 'worth 376,800 Miles in all'),
 ('K.K. Slider songs in the database', '110', 'playable as records once obtained'),
 ('Tops / bottoms / dress-up', '342 / 152 / 285', 'clothing; colour variants: 1,310 / 761 / 1,060'),
 ('Headwear / accessories', '275 / 95', 'variants 889 / 280'),
 ('Shoes / socks / bags / umbrellas', '107 / 65 / 95 / 68', 'variants 503 / 364 / 256 / 68'),
 ('Miscellaneous furniture', '757', 'variants 3,183'),
 ('Wall-mounted / ceiling decor', '174 / 39', 'variants 731 / 419'),
 ('Wallpaper / floors / rugs', '306 / 209 / 209', 'interiors'),
 ('Posters / photos', '483 / 475', 'villager posters and photos'),
 ('Fencing / reactions', '30 / 88', ''),
 ('Construction items', '237 names (418 entries)', 'bridges, inclines, house exteriors and roofs'),
 ('Housewares furniture', 'not found as a separate count', 'the database file is too large to load; Nookipedia gives 2,076 furniture items in all (version 3.0.2)'),
]
for r in rows:
    w('| %s | %s | %s |' % r)
w('')
w('## Places')
w('')
w('### The home island')
w('At the start the player picks a hemisphere and one of four island layouts, gets a native fruit and two first neighbours. The island is a grid of acres with sand beaches, a river or rivers, ponds, cliffs, six rocks, trees, flowers and weeds. From the start the airport stands on the south coast, partly over the water. The player can later reshape land, water and paths (Island Designer) and move buildings for a fee.')
w('')
w('| Place | What happens there | Opens | What is new about it |')
w('|---|---|---|---|')
places = [
 ('Resident Services', 'Tom Nook\'s counter, loans, Nook Stop machine, event plaza, recycling box, later Isabelle', 'day 1 as a tent; building at five residents', 'the town hall of the game; hub of every announcement'),
 ('Airport (Dodo Airlines)', 'flights to mystery and friends\' islands, a card stand for letters (200 Bells)', 'day 1', 'the door to multiplayer; codes (Dodo codes) invite visitors'),
 ('Nook\'s Cranny', 'sell items, buy furniture, tools and medicine; daily stock and hot item', 'after the first loan and material donations', 'one upgrade after 30 days and about 200,000 Bells of trade'),
 ('Able Sisters', 'clothes, custom designs, fitting room', 'after Mabel\'s visits', 'talking to Sable on several days befriends her'),
 ('Museum', 'donate and view bugs, fish, sea creatures, fossils, art', 'after Blathers\'s tent; art wing in 1.2', 'rooms built like a real museum'),
 ('The Roost cafe', 'coffee from Brewster inside the museum', 'version 2.0: Blathers asks you to find Brewster on a boat tour (needs the 3-star concert first)', 'coffee 200 Bells, take-away 300'),
 ('Campsite', 'visitors who may ask to move in', 'crafted and placed after Resident Services is built', 'a way to choose new neighbours'),
 ('Player and villager houses', 'sleep, store, decorate; neighbours live in theirs', 'day 1 tents; houses from the first loan', 'up to 10 villagers'),
 ('Harv\'s Island', 'photo studio; market since 2.0 with shops (hair, rugs, shoes, plants, art, orders, storage, fortune)', 'after three villagers move in; market stalls 100,000 Bells each', 'the fortune teller and raffle (**not for ours**: fortune-telling and chance) and the art dealer are here'),
 ('Secret beach and Redd\'s boat', 'the art dealer\'s ship', 'after 60 donations', 'on the north coast'),
 ('Resort hotel (3.0)', 'decorate guest rooms, get hotel tickets, buy exclusives', 'three stars, K.K. and the museum', 'run by Kapp\'n\'s family on a big pier; 8 rooms'),
 ('Slumber Islands (3.0)', 'build a dream island and share it, co-op', 'needs Switch Online', 'small, medium or large templates, four layouts'),
 ('Happy Home Paradise archipelago (DLC)', 'design homes for villagers on their own islands', 'paid DLC', 'a new job loop with its own currency (Poki)'),
]
for p in places:
    w('| %s | %s | %s | %s |' % p)
w('')
w('### Mystery islands (Dodo ticket, 2,000 Miles)')
w('Small random islands with resources; some have a special resident. 18 types (chance in %): short river and pond 9.68, short river 9.68, spiral 9.68, large pond 9.68, mountain 8, Bell rocks 5, bamboo 9.85, fruit orchard 10.15, scorpion 1, tarantula 2, rugged woodland 1.5, flat woodland 1, curly river 8, big fish 3, trash 1, dorsal-fin 0.5, waterfalls 10, gold nuggets 0.3.')
w('')
w('### Kapp\'n boat tours (1,000 Miles a day; a second with hotel tickets)')
w('78 % of tours are normal islands (gyroid, produce, or vine/glowing-moss types), 22 % rare themed islands (Marvelous Mystical with a midnight meteor shower, Blossoming-Beauty, Bold Bamboo, Sunny-Shores, Friendly Fungus, Crisp-Colors, Winter-Wonderland, 3.14 % each). Each island has one gyroid fragment. Some are in another season or time of day.')
w('')
w('## Critters (the collection game)')
w('')
w('### Fish (80)')
w('')
w('| Fish | Bells | Where | Shadow | Months | Hours |')
w('|---|---|---|---|---|---|')
for x in fish:
    w('| %s | %s | %s | %s | %s | %s |' % (cap(x['name']), format(x['sell'], ','), clean(x['whereHow']), x['shadow'], months(x), hours(x)))
w('')
w('### Bugs (80)')
w('')
w('| Bug | Bells | Where | Months | Hours |')
w('|---|---|---|---|---|')
for x in bugs:
    w('| %s | %s | %s | %s | %s |' % (cap(x['name']), format(x['sell'], ','), clean(x['whereHow']), months(x), hours(x)))
w('')
w('### Sea creatures (40, by diving)')
w('')
w('| Creature | Bells | Shadow | Speed | Months | Hours |')
w('|---|---|---|---|---|---|')
for x in sea:
    w('| %s | %s | %s | %s | %s | %s |' % (cap(x['name']), format(x['sell'], ','), x['shadow'], clean(x['movementSpeed']), months(x), hours(x)))
w('')
w('## Fossils (%d pieces)' % len(fossils))
w('')
g = defaultdict(list)
for x in fossils:
    g[x.get('fossilGroup') or x['name']].append(x)
multi = {k: v for k, v in g.items() if len(v) > 1}
single = sorted(v[0]['name'] for k, v in g.items() if len(v) == 1)
w('| Skeleton | Pieces | Bells if sold |')
w('|---|---|---|')
for k, v in sorted(multi.items(), key=lambda kv: (-len(kv[1]), kv[0])):
    w('| %s | %d | %s |' % (cap(k), len(v), format(sum(p['sell'] for p in v), ',')))
w('')
w('Single finds (%d): %s.' % (len(single), ', '.join(single)))
w('')
w('## Art (bought from Redd, forgeries exist)')
w('')
genuine = [x for x in art if x['genuine']]
fakes = set(x['name'] for x in art if not x['genuine'])
w('| Item | Real work | Forgery exists |')
w('|---|---|---|')
for x in sorted(genuine, key=lambda x: x['name']):
    w('| %s | %s (%s) | %s |' % (cap(x['name']), clean(x['realArtworkTitle']), clean(x['artist']).split(',')[0], 'yes' if x['name'] in fakes else 'no'))
w('')
w('Art is modelled on real paintings and sculptures. Some show nudity in the real works; keep only modest works (**not for ours**: nude figures).')
w('')
w('## Gyroids (36 kinds)')
w('Little clay figures that are dug up, cleaned and then hum along with music: ' + ', '.join(sorted(x['name'] for x in gyr)) + '.')
w('')
w('## Villagers (%d in the database)' % len(vil))
w('')
pc = Counter(x['personality'] for x in vil)
w('Personality counts: ' + ', '.join('%s %d' % (p, n) for p, n in pc.most_common()) + '. Letters in the list: F female, M male.')
w('')
sp = defaultdict(list)
for x in vil:
    sp[x['species']].append(x)
for s, v in sorted(sp.items(), key=lambda kv: (-len(kv[1]), kv[0])):
    w('- **%s (%d):** %s.' % (s, len(v), ', '.join('%s (%s %s)' % (x['name'], x['gender'][0], x['personality'].lower()) for x in sorted(v, key=lambda x: x['name']))))
w('')
w('## Tools')
w('')
w('Flimsy tools break first, standard ones later, golden ones last; ladder and pole never break. Uses before breaking (database version 2.0):')
w('')
w('| Tool | Flimsy | Standard | Golden | Made or bought |')
w('|---|---|---|---|---|')
w('| Fishing rod | 5-10 | 30 | 90 | crafted or bought |')
w('| Net | 10 | 30 | 90 | crafted or bought |')
w('| Shovel | 40 | 100 | 200 | crafted or bought |')
w('| Axe | 40 | 100 (stone 100; worn-out 3) | 200 | crafted |')
w('| Watering can | 20 | 60 | 180 | crafted or bought |')
w('| Slingshot | - | 20 | 60 | crafted or bought |')
w('| Ladder, vaulting pole | unlimited | - | - | crafted from recipes given in the story |')
w('')
w('Other hand items: coloured and themed skins of each tool; ladder set-up kits; party popper, sparklers, umbrellas, balloons, megaphone and drinks (mostly from the raffle, **not for ours**, and from seasons). Wands change clothes instantly (**not for ours**, see below).')
w('')
w('## DIY recipes (924)')
w('')
rc = Counter(x['category'] for x in rec)
w('By category: ' + ', '.join('%s %d' % (c, n) for c, n in rc.most_common()) + '.')
def src(x):
    s = x.get('source')
    return s[0] if isinstance(s, list) else s
sc = Counter(src(x) for x in rec)
w('')
w('| Main source (first listed) | Recipes |')
w('|---|---|')
for s, n in sc.most_common(14):
    w('| %s | %d |' % (s, n))
w('| all other sources | %d |' % (len(rec) - sum(n for _, n in sc.most_common(14))))
w('')
w('## K.K. Slider songs (110)')
w('K.K. plays a concert every Saturday; records can be played at home. ' + ', '.join(sorted(x['name'] for x in mus)) + '.')
w('')
w('## Nook Miles achievements (96)')
w('')
cat = defaultdict(list)
for x in ach:
    cat[x.get('internalCategory') or 'Other'].append(x)
label = {'Communication': 'Friends and talk', 'Life': 'Daily life', 'LandMaking': 'Island building', 'Money': 'Money', 'Gathering': 'Gathering', 'Craft': 'Crafting', 'Fishing': 'Fishing', 'Insect': 'Bugs', 'Fish': 'Fishing', 'Fossil': 'Fossils', 'Fashion': 'Clothes'}
for k, v in sorted(cat.items(), key=lambda kv: -len(kv[1])):
    names = ', '.join('%s [%s]' % (x['name'], x['numOfTiers']) for x in sorted(v, key=lambda x: x['num']))
    w('- **%s (%d):** %s.' % (label.get(k, cap(k)), len(v), clean(names)))
w('')
w('The number in brackets is how many tiers each has.')
w('')
w('## Events (Northern Hemisphere)')
w('')
w('| Event | When | Added |')
w('|---|---|---|')
events = [
 ('Fishing Tourney (C.J.)', 'second Saturday of January, April, July and October', 'start'),
 ('Bug-Off (Flick)', 'fourth Saturday of June, July, August and September', 'start'),
 ('Bunny Day (Zipper)', 'Easter Sunday and the days before (Nookipedia: eight days in all; its event list says Easter and the preceding 8 days)', '1.1'),
 ('May Day (Rover)', 'April 29 to May 7', '1.2'),
 ('International Museum Day stamp hunt', 'May 18 to 31', '1.2'),
 ('Wedding Season photos (Cyrus, Reese)', 'June 1 to 30', '1.2 (**not for ours**: romance theme)'),
 ('Fireworks Show (Redd raffle)', 'every Sunday in August', '1.4 (raffle **not for ours**: chance)'),
 ('Halloween (Jack)', 'October 31', '1.5'),
 ('Nature Day', 'April 23 to May 4, 2020 only (removed in 1.9)', '1.2'),
 ('Turkey Day (Franklin)', 'fourth Thursday of November', '1.6'),
 ('Toy Day (Jingle)', 'December 24', '1.6'),
 ('Countdown (New Year)', 'December 31', 'start'),
 ('Festivale (Pavé)', 'varies with Mardi Gras, in February or March (feathers and dance)', '1.7'),
 ('Valentine\'s Day', 'February 14', '1.7 (**not for ours**: romance theme)'),
 ('Setsubun and Shamrock Day shop items', 'February 1 to 3; March 10 to 17', '1.7; 1.8'),
 ('Seasonal shopping and crafting', 'young bamboo February 25 to May 31; cherry petals April 1-10; summer shells June 1 to August 31; acorns and pine cones September 1 to December 10; mushrooms November; maple leaves November 16-25; snowflakes December 11 to February 24; ornaments December 15 to January 6', 'start'),
]
for e in events:
    w('| %s | %s | %s |' % e)
w('')
w('## Island rating (Isabelle)')
w('')
w('Stars need two scores (Nookipedia, Environment rating). Development points come from buildings, the number of villagers and items placed outdoors (non-DIY furniture and fences count here). Scenery points come from trees, bamboo, bushes, flowers, produce and DIY furniture.')
w('')
w('| Stars | Development | Scenery |')
w('|---|---|---|')
for s in [('1', '0-80', '0-200'), ('2', '80-159', '200-269'), ('3', '160-399', '270-349'), ('4', '400-664', '350-449'), ('5', '665 or more', '450 or more')]:
    w('| %s | %s | %s |' % s)
w('')
w('The source writes the bands with shared edges (80 for development, 200 for scenery). Development: museum, Able Sisters and each bridge or incline 15; 9 villagers 15, 10 villagers 30; a placed item 1 (0.5 more for outdoor furniture); a fence piece 0.2; 100 weeds or fewer 30, less as weeds pile up. Scenery: a fully grown tree, bamboo or flower 1; a bush 0.5; DIY furniture 0.25 (1 if at least 3 squares wide). Six or more of one item in an 8x8 area lose points. Five stars give the golden watering can recipe; lily of the valley appears after more than a day at five stars.')
w('')
w('## Content that is not for ours')
w('- Wands and magic items (magic kit, magic-academy robe and hood, magic-circle rug and floor): **not for ours**; use plain costumes, tools or effects.')
w('- Zodiac figurines and Celeste\'s star-sign fragments and recipes: **not for ours** (astrology); use star-watching and constellation facts, or plain decor.')
w('- "cards" item and "fortune-telling set", Katrina\'s fortunes, Redd\'s raffle and the High Card Low Card villager game: **not for ours** (cards, chance, magic); use puzzles or skill games without luck stakes.')
w('- Swimwear and anything revealing: keep full-coverage swim clothes only.')
w('- No pork, alcohol or tobacco items appear in the item names of the 38 database files checked (recipes, miscellaneous furniture, wall and ceiling items, clothing, tools, interiors); the housewares file was not checked.')

open(r'D:\Omar Games\games\023-animal-crossing-new-horizons\02-content.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(' '.join(out).split()))
