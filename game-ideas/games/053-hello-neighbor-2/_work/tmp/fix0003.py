import sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
fd = Path(r"D:\Omar Games\games\053-hello-neighbor-2")
def fix(name, pairs):
    p = fd/name; t = p.read_text("utf-8")
    for old, new in pairs:
        c = t.count(old)
        if c != 1: print(name, "COUNT", c, ":", old[:90])
        t = t.replace(old, new)
    p.write_text(t, "utf-8")
fix("00-overview.md", [
 ('One open town, "systems instead of levels"; tinyBuild calls it an "open-world stealth sandbox" (report H1 2026)',
  'One open town; tinyBuild calls it a "physics-powered heist / home-alone game" (presentation FY 2025) and an "open-world stealth sandbox" (H1 2026)'),
])
fix("01-gameplay.md", [
 ('"patch 1 to 9" = official notes on Steam;', 'patch 1, patch 2 and so on up to patch 9 = the official notes on Steam;'),
 ('players call them "one character with a different texture" (P372)', 'one player calls them "one character, but with a different texture" (P372, translated)'),
 (' A shop picture also shows a hand reaching for a key at the Mayor\'s back (`069-key-on-mayors-back.jpg`), but no guide mentions that key, so it is most likely from an older state of the game (guess) |',
  ' A picture in the Steam shop also shows a hand reaching for a key at the Mayor\'s back, but no guide mentions that key, so it is most likely from an older state of the game (guess) |'),
 ('the forest beyond the old bridge is a side quest (wiki); no source says that the story must be finished first',
  'the forest beyond the old bridge is a side quest (wiki) and stands open earlier: one player warns others not to walk into the tunnel before the story has led them to Otto (P661)'),
 ('Three small yellow triangles appear above the middle of the screen (`038-clock-gears-alert-sign.jpg`), the chase music of this person starts.',
  'Three small yellow triangles appear above the middle of the screen (`038-clock-gears-alert-sign.jpg`), the chase music of this person starts, and the edges of the picture turn red (`111-chase-red-edges-paint-on-peterson.jpg`; before patch 9 they broke into coloured fringes, wiki).'),
 ('since patch 4 he walks along inside the border and watches you;', 'since patch 4 he walks along inside the border and watches you (`105-dirty-policeman-at-the-fence.jpg`);') if False else
 ('Since patch 4 he walks along inside the border and watches you;', 'Since patch 4 he walks along inside the border and watches you (`105-dirty-policeman-at-the-fence.jpg`);'),
 ('goes to the bathroom to wash and leaves footprints.', 'goes to the bathroom to wash (`106-policeman-washes-seen-through-wall.jpg`) and leaves footprints.'),
 ('Since patch 7 a tool rack in the office (`016-quentins-office-tool-rack.jpg`) has a fixed place',
  'Since patch 7 a tool rack in the office (`104-tool-rack-with-drawings.jpg`) has a fixed place'),
 ('Sits in the red armchair by the fire,', 'Sits in the armchair by the fire (red at first, blue since patch 9),'),
])
fix("02-content.md", [
 ('Pictures `005-barn-by-day-crowbar.jpg`, `006-barn-first-key-and-gnome.jpg`, `008-barn-gear-panel.jpg`.', 'Pictures `005-barn-by-day-crowbar.jpg`, `007-door-icon-with-key-prompt.jpg`, `008-barn-gear-panel.jpg`.'),
 ('put them on the wall upstairs (`055-antler-place-icon.jpg`); a drawer opens', 'put them on the skull on the wall upstairs, whose eyes glow orange; a drawer opens'),
 ('white cubes behind the school (`099-untextured-cubes-by-school.jpg`)', 'white cubes without any surface behind the school (picture on the wiki page of the school)'),
 ('kitchen with doll\'s house, living room', 'kitchen and dining room with the doll\'s house (`110-peterson-dining-room.jpg`), living room'),
])
fix("03-progression-and-economy.md", [
 ('no new game without deleting the save (N138, N630)', 'the menu has no "new game" once a save exists (`101-main-menu-notebook.jpg`, N138); one player had to find and delete the file on his PC (N743); no choice of chapter (N630)'),
 ('Many ask for it (P885 "having rng houses would be fire", P1040).', 'One fan puts it as "having rng houses would be fire" (P885); others give the fixed answers as the reason why they never play again (N656, N845).'),
])
