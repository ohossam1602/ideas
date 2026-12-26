import glob, sys
sys.stdout.reconfigure(encoding='utf-8')
B = 'D:/Omar Games/games/048-pools/'
E = [
# 1 the face's mouth is a side way, the normal way is the blue doorway
('09', '**What exactly:** the diving maze with the submarine; you see almost nothing, the way out is the mouth of a stone face; the chapter has more dead ends than all the others.',
       '**What exactly:** the diving maze round a sunken ship; you see almost nothing. The normal way on is a doorway ringed with blue light, a side way is the mouth of a stone face (guide 3234616018); some players know only the mouth and search for it for a long time (N254, P785). One player finds that every new path in this chapter is a short dead end or a loop (N90).'),
('01', '| Tension | Diving towards a huge face whose mouth is the way (Chapter 0, picture 087) |',
       '| Tension | Diving into the mouth of a huge face at the bottom, a side way to the red water (Chapter 0, picture 087; guide) |'),
('index', 'green eyes and a dull red mouth; you swim into the mouth |', 'green eyes and a dull red mouth; you can swim into the mouth, a side way to the red water of 097 |'),
# 2 hidden wall: the trick is shown before
('09', '**Reason:** everywhere else, what looks like a wall is a wall. Here the rule is broken without a word.',
       '**Reason:** almost everywhere else, what looks like a wall is a wall. The trick has been shown before (a shiny, steaming wall in the first wooden room of the chapter, guide 3241370355; doors of haze between areas, SECTOR.sk), but many did not notice it then or do not think of it again.'),
# 3 difficulty table in line with its sources
('01', '| 5 | medium, plus dizziness from turning rooms |', '| 5 | low to medium, plus dizziness from turning rooms |'),
('01', '| 6 | low; one flooded pipe maze in the middle |', '| 6 | low to medium: nearly linear, with one flooded pipe maze in the middle |'),
('01', 'A player who drew maps of all six chapters ranks them from easiest to hardest to get through: 3, 5, 1, 6, 2, 4 (guide 3241370355).',
       'The sources do not fully agree. A player who drew maps of all six chapters ranks them from easiest to hardest: 3, 5, 1, 6, 2, 4 (guide 3241370355). Another names 1, 2 and 4 as the easiest to get lost in, then 6 (P852). A third calls chapter 6 nearly linear (P3).'),
# 4 end of chapter 2
('02', '| End | Tunnel after the lowest hall |', '| End | One of the green slides leads through a last stretch; a tunnel ends the chapter (guide 3241370355; Steam news 2024-12-16) |'),
# 6 the statue ringed by chairs
('02', 'gravity area with an uncanny statue ringed by chairs;', 'gravity area with an uncanny statue ringed by chairs (chapter 2 has such a figure too, Steam news 2025-05-30);'),
# 7 wood
('02', 'toilets and washrooms, a bright hall with teal stripes |', 'toilets and washrooms, a bright hall with teal stripes, a dark wooden hall full of columns (guide 3241370355) |'),
('02', 'wooden and brick pools (056), the yellow wallpaper room', 'wooden and brick pools, the yellow wallpaper room'),
('02', 'octopus (080), metal spider (096),', 'octopus (080), dark wooden hall (056; wood is named for chapters 3 and 4), metal spider (096),'),
# 8 maps: what is seen on them
('02', "puts the start and the jump that ends the chapter side by side, so the chapter is a loop; it marks a hall with a central hole, two yellow ducks and three slides as landmarks |",
       "puts the start and the jump that ends the chapter side by side (our reading: the chapter is a loop); it marks, in this order, a hall with a central hole, a duck stuck in a window and a duck you can touch, and it shows three slides |"),
('02', 'lies a large hall full of round columns in a regular grid,', 'lies a large hall full of columns in a regular grid,'),
('01', '| 9 to 12 | A map of a maze on a wall (picture 014), then the maze itself with floating ducks;',
       '| 9 to 12 | A duck stuck in a window; a map of a maze on a wall (picture 014), then the maze itself with floating ducks, one of which you can touch (ducks as on the map of guide 3241370355);'),
# 9 picture 059
('index', 'Chapter 5: white stair room after M. C. Escher', 'Probably chapter 5 (our match with TV Tropes): white stair room after M. C. Escher'),
# 10 sources
('12', 'The web search was shared by all teammates and was used up at 01:13; after that only known addresses could be opened.',
       'The web search was shared by all teammates and ran out at 01:13; a few more searches were possible later that night, all other pages were opened by known addresses.'),
('12', '| https://kotaku.com/pools-indie-game-liminal-spaces-backrooms-pc-steam-1851442585 | a swimmer\'s view of the place |',
       '| https://kotaku.com/pools-indie-game-liminal-spaces-backrooms-pc-steam-1851442585 | a swimmer\'s view of the place |\n| https://80.lv/articles/creator-of-pool-filled-backrooms-like-game-urges-developers-to-embrace-boldness | short article of March 2024 that quotes the PC Gamer interview |'),
('12', 'https://xboxera.com/2025/01/28/dreamcore-review/,', 'https://xboxera.com/2025/01/28/dreamcore-review/ (the page is headed DayOne),'),
# 11 composers
('00', 'plus six composers or sound makers.', 'plus composers and sound makers (Michal Napora, Valtteri Oinonen, Erik Nyholm, Mikko Tarmia, Sjellos and Tohmei, Jackson Derby).'),
# report note on shortened long reviews
('08', '| 999 with text, all read one by one, in about 15 languages', '| 999 with text, all read one by one (many long ones only in the shortened form of the reading files), in about 15 languages'),
('09', '| 301 with text (all there were; 26 more had only a single word), all read one by one |', '| 301 with text (all there were; 26 more had only a single word), all read one by one (some long ones only in shortened form) |'),
# 12 why only two interface pictures
('index', 'For study only: never use these in a game, a shop page or anything public.',
          'For study only: never use these in a game, a shop page or anything public.\n\nOnly two pictures show menus or signs on the screen (091, 092): the game shows nothing on the screen during play, and no source we read gave a picture of the other menus.'),
]
texts = {}
def load(k):
    if k not in texts:
        p = B + 'images/index.md' if k == 'index' else glob.glob(B + k + '-*.md')[0]
        texts[k] = [p, open(p, encoding='utf-8', newline='').read()]
    return texts[k]
bad = []
for k, old, new in E:
    t = load(k)
    if t[1].count(old) != 1:
        bad.append((k, t[1].count(old), old[:80])); continue
    t[1] = t[1].replace(old, new)
for k, (p, s) in texts.items():
    open(p, 'w', encoding='utf-8', newline='').write(s)
print('done', len(E) - len(bad), 'of', len(E))
for b in bad:
    print('NOT APPLIED', b)
