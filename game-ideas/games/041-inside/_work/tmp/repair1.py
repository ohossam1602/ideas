# -*- coding: utf-8 -*-
# Repair of the gaps in checks/041-1.md. Every old text must occur exactly once; nothing is written otherwise.
import io, os, sys

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

E = []
def r(f, old, new):
    E.append((f, old, new))

# gap 1: dummies, not workers in cages
r('05-story-and-characters.md',
  'dead pigs, worms, empty streets, drowned halls, bodies in cages under the shock wave | what came first |',
  'dead pigs, worms, empty streets, drowned halls, dummies where the shock wave strikes | what came first |')
r('05-story-and-characters.md',
  "Workers' bodies hang there in cages. We learn no reason.",
  "In the room with the blast door the boy passes dummies (Prima); a player describes them as tied to chairs and takes it for a test of how strong the wave is (P150, Chinese). We learn no reason.")
r('02-content.md',
  "far away a source of blasts, never explained. Picture `054-rotating-shield.jpg`.",
  "far away a source of blasts, never explained. In the hall with the blinds (9.5) are dummies (Prima); a player describes dummies here as tied to chairs and takes it for a test of how strong the wave is (P150, Chinese). Picture `054-rotating-shield.jpg`.")
r('02-content.md',
  "| 9.5 Hall with blinds | red blast door on a rail | drag it along; do not stand in the gap without a rail when the wave comes |",
  "| 9.5 Hall with blinds | red blast door on a rail | drag it along, past the dummies; do not stand in the gap without a rail when the wave comes |")

# gap 2: the mine is the first time, not the only time
r('05-story-and-characters.md',
  "For the only time the crowd is with him: they walk behind him, catch him, throw him.",
  "Here a crowd is with him for the first time: they walk behind him, catch him, throw him (it happens again in the facility, point 10).")

# gap 3: the two lamp robots are in a hall at a lift
r('05-story-and-characters.md',
  "Outside grey people march in a row, far away. Robots with searching lamps guard the roofs.",
  "Outside grey people march in a row, far away. A broken sign of big letters stands on the roofs. In a hall two robots with searching lamps guard a lift.")

# gap 4: N856 is not about the fence
r('09-what-players-disliked.md',
  "| sticks to boards at the fence with dogs; no progress there | N258, N790, N856 |",
  "| sticks to boards at the fence with dogs; no progress there | N258, N790 |\n| slowed for no visible reason on a slope just before the water and bitten by the dogs every time, guide or not (0.6 hours played; which chase is not said, guess: the first forest chase down to the lake) | N856 |")
r('09-what-players-disliked.md',
  "- **Around one to two hours:** hay bale, three dogs at the fence (N624, N790, N856), the submarine",
  "- **Within the first hour:** a chase with a slope before the water, where the boy is slowed and bitten again and again (N856).\n- **Around one to two hours:** hay bale, three dogs at the fence (N624, N790), the submarine")

# gap 5: an average, not an upper limit
r('03-progression-and-economy.md',
  "so at most about four minutes from one to the next (our arithmetic).",
  "so on average about four minutes or less from one to the next (our arithmetic; an average, not the longest gap, which we do not know).")

# gap 6: smoothing can be disabled by a third-party fix
r('04-art-and-look.md',
  "given away free in March 2016. It cannot be switched off (PCGamingWiki).",
  "given away free in March 2016. The game has no switch for it; a third-party fix (3D Vision Fix) can disable it (PCGamingWiki).")
r('09-what-players-disliked.md',
  "Smoothing cannot be switched off, no brightness",
  "Smoothing cannot be switched off in the menu, no brightness")

# gap 7: two, not three
r('03-progression-and-economy.md',
  "One player lists about ten tries for each of three of them (P655).",
  "One player says that hard spots such as the closing door and the burning box took about ten tries, that he was stuck for a moment at the knocked-off box, and that no puzzle was especially hard (P655, Chinese).")

# gap 8: the two missing review counts, and the source for the jump
r('10-similar-games.md',
  "talking to slaves and saving them | 85 (PlayStation) | not looked up |",
  "talking to slaves and saving them | 85 (PlayStation) | 89 % of 1,365 |")
r('10-similar-games.md',
  "a friend without a common language | different for each version | not looked up |",
  "a friend without a common language | different for each version | 85 % of 1,670 (20th Anniversary Edition, all languages) |")
r('10-similar-games.md',
  "at the beginning she cannot even jump. It was designed",
  "at the beginning she cannot even jump (Wikipedia). It was designed")
r('12-sources.md',
  "| GRIS: theme, access, sales | - |",
  "| GRIS: theme, no jump at the start, access, sales | - |")
r('12-sources.md',
  "| https://store.steampowered.com/app/953490/ | 2026-12-25 | Steam page: player score (Carrion) | - |",
  "| https://store.steampowered.com/app/953490/ | 2026-12-25 | Steam page: player score (Carrion) | - |\n| https://store.steampowered.com/app/15700/ | 2026-12-25 | Steam page: player score (Abe's Oddysee) | - |\n| https://store.steampowered.com/app/233550/ | 2026-12-25 | Steam page: player score (Another World, 20th Anniversary Edition) | - |")

# gap 9: real reviews and a named scene instead of an invented one
r('01-gameplay.md',
  "- Understanding the turning shield after five deaths and then walking through in one go.\n- A room that looked impossible turns out to need three things.",
  "- The shock-wave bridge with its shields is a favourite: \"My favorite part was the area with the shock waves.\" (P477). Another player loved that part although he died there again and again (P659, Chinese).\n- A room that looks impossible and needs three things, the round cage in the mine (02, scene 8.6; our example): the red crate comes off the Rocket Box, goes under it while the box is in the air, and only then does the boy ride high enough to hang on the cage.")

# small things
r('01-gameplay.md',
  "For the player this is one of the strangest moments (08-1).",
  "For the player this is one of the strangest moments (09-1).")
r('02-content.md',
  "| Weapons, items to carry along, upgrades, currencies | 0 | all guides |",
  "| Weapons, upgrades, currencies, an inventory | 0 (things are carried only where they are used, such as the torch of orb 8 through one cave) | all guides |")
r('05-story-and-characters.md',
  "The theme stands in the title: \"always inside\".",
  "The title is \"Inside\"; one player turns it into a motto: \"Always INSIDE, never escaping.\" (P900).")
r('09-what-players-disliked.md',
  "\"Should you run? Should you hide? Flip a coin, be wrong, do the other one next time.\" (N943).",
  "\"Flip a coin, be wrong, do the other one next time.\" (N943).")
r('10-similar-games.md',
  "New chapters came after release (August and December 2026).",
  "New chapters came after release: The Prisoner in August 2026 (Wikipedia) and Red Flags on 15 December 2026 (THQ Nordic).")
r('12-sources.md',
  "| https://store.steampowered.com/app/233550/ | 2026-12-25 | Steam page: player score (Another World, 20th Anniversary Edition) | - |",
  "| https://store.steampowered.com/app/233550/ | 2026-12-25 | Steam page: player score (Another World, 20th Anniversary Edition) | - |\n| https://thqnordic.com/news/nowhere-is-safe-reanimal-s-second-dlc-red-flags-is-out-now | 2026-12-25 | Reanimal: release date of the second added chapter, Red Flags | - |")
r('12-sources.md',
  "| https://gamezone.com/news/first-details-and-concept-art-for-limbo-developer-s-next-game | page gone | 2012 report; nothing missing |",
  "| https://gamezone.com/news/first-details-and-concept-art-for-limbo-developer-s-next-game | page gone | 2012 report; nothing missing |\n| https://gematsu.com/2026/12/reanimal-dlc-red-flags-now-available | refused | news of the December chapter of Reanimal; nothing missing, the publisher's page was open |")
r('00-overview.md',
  "| Age rating | USA: Mature (ESRB); App Store 13+; Google Play 16+ \"Strong Violence\" | Wikipedia; stores, 2026-12-25 |",
  "| Age rating | USA: Mature (ESRB); Europe: PEGI 18, \"Extreme Violence\"; App Store 13+; Google Play 16+ \"Strong Violence\" | Wikipedia; Nintendo UK; stores, 2026-12-25 |")
r('12-sources.md',
  "| Android version: downloads, age rating, date of update | - |",
  "| Android version: downloads, age rating, date of update | - |\n| https://www.nintendo.com/en-gb/Games/Nintendo-Switch-download-software/INSIDE-1395727.html | 2026-12-25 | European age rating: PEGI 18, Extreme Violence | - |")

files = {}
for f, old, new in E:
    if f not in files:
        with io.open(os.path.join(BASE, f), encoding='utf-8', newline='') as h:
            files[f] = h.read()
    t = files[f]
    if '\r\n' in t:
        old = old.replace('\n', '\r\n'); new = new.replace('\n', '\r\n')
    n = t.count(old)
    if n != 1:
        sys.exit('STOP, nothing written: %d places in %s for: %s' % (n, f, old[:70]))
    files[f] = t.replace(old, new)

for f, t in files.items():
    with io.open(os.path.join(BASE, f), 'w', encoding='utf-8', newline='') as h:
        h.write(t)
print('done: %d changes in %d files' % (len(E), len(files)))
