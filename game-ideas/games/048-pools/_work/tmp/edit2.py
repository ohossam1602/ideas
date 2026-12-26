import glob, sys
sys.stdout.reconfigure(encoding='utf-8')
B = 'D:/Omar Games/games/048-pools/'
E = [
# 02 chapter layouts from the hand-drawn maps
('02', '| Layout | Small rooms in a loose net; later one single way with a view into deep shafts |',
       '| Layout | Small rooms in a loose net; later one single way with a view into deep shafts. A player\'s hand-drawn map (guide 3241370355) puts the start and the jump that ends the chapter side by side, so the chapter is a loop; it marks a hall with a central hole, two yellow ducks and three slides as landmarks |'),
('02', 'Both end in a one-way drop into the hall with the big spiral stairs (041) (guide) |',
       'Both end in a one-way drop into the hall with the big spiral stairs (041) (guide). The map shows two wide, tangled branches between the hub and the room where they meet, then a last stretch in which one of the green slides leads out (guide 3241370355) |'),
('02', '| Layout | Almost a straight line (P3) |',
       '| Layout | Almost a straight line (P3). The map shows one path with only small forks; shortly before the exit lies a large hall full of round columns in a regular grid, which the map maker calls the dark wood maze (keep right to the wall, then turn left; guide 3241370355) |'),
('02', '| End | Soon after the three walkways (guide); the last scene is not described in writing |',
       '| End | Soon after the three walkways (guide); on the map the way out lies just beyond the hall of columns (guide 3241370355) |'),
('02', 'One passage in haze looks like a wall until you stand near it; many players stop here (file 09, point 10) |',
       'One passage in haze looks like a wall until you stand near it; many players stop here (file 09, point 10). The map shows a maze of many storeys round one green slide: in the room of its entrance are two stairs in plain sight and a third behind a shiny, steaming wall, and the third is the way on (guide 3241370355) |'),
('02', '| End | Not described in writing by any source read |',
       '| End | The hidden stairs go down to a huge room with only one way, and there the chapter ends (guide 3241370355) |'),
('02', '| Layout | Large sights joined by long slides and turning corridors |',
       '| Layout | Large sights joined by long slides and turning corridors. Order on the map: brick area; gravity area with an uncanny statue ringed by chairs; a lattice of blocks which the map maker calls the interstellar area (keep right); a yellow slide; the exit between two rows of houses. Two rooms are nearly the same as rooms of chapter 1 (guide 3241370355) |'),
('02', '| Layout | Nearly a line, with one maze that has two ends: chess board (way on) or factory (secret) |',
       '| Layout | Nearly a line, with one maze that has two ends: chess board (way on) or factory (secret). Order on the map: a yellow slide into a hall over an abyss; the town area with sirens; a wet hall of arches that must be crossed; the chess board; the museum; long corridors; a round hall; a tight crowd area; the exit (guide 3241370355) |'),
('02', '- **Rooms by number, full maps:** a Steam guide with maps exists (3241370355), see file 12 for whether it could be opened. The number of rooms was never published.',
       '- **Rooms by number:** never published. Hand-drawn maps of chapters 1 to 6 exist in Steam guide 3241370355 (read for the layout lines above; the drawings are not copied into `images/`). No map of Chapter 0 was found.'),
# 01 difficulty
('01', 'The shop says 10 to 30 minutes for each chapter.',
       'A player who drew maps of all six chapters ranks them from easiest to hardest to get through: 3, 5, 1, 6, 2, 4 (guide 3241370355). The shop says 10 to 30 minutes for each chapter.'),
# 12
('12', '| https://steamcommunity.com/sharedfiles/filedetails/?id=3242281659 | time line of a complete walk |',
       '| https://steamcommunity.com/sharedfiles/filedetails/?id=3242281659 | time line of a complete walk |\n| https://steamcommunity.com/sharedfiles/filedetails/?id=3241370355 | hand-drawn maps of chapters 1 to 6, order of areas, ranking of difficulty; the drawings were looked at, not copied |'),
]
texts = {}
def load(k):
    if k not in texts:
        p = glob.glob(B + k + '-*.md')[0]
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
p = B + 'images/index.md'
s = open(p, encoding='utf-8', newline='').read()
o = '(chapter 6 is our guess: TV Tropes names an area with houses and loudspeakers there)'
if s.count(o) == 1:
    open(p, 'w', encoding='utf-8', newline='').write(s.replace(o, '(chapter 6 is our guess: TV Tropes names an area with houses and loudspeakers there, and a player\'s map marks a town area with sirens)'))
else:
    bad.append(('index', s.count(o), o))
print('done', len(E) - len(bad), 'of', len(E))
for b in bad:
    print('NOT APPLIED', b)
