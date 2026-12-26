p = r'D:/Omar Games/games/045-bendy-and-the-ink-machine/04-art-and-look.md'
s = open(p, encoding='utf-8').read()
pairs = [
 ("which is the game's main hint (VGChartz, 2025).",
  "which is the game's main hint (VGChartz, 2025; no kept picture shows it clearly)."),
 ("from many small repeated props (papers, barrels, pipes, cans).",
  "from many small repeated props (papers, barrels, pipes, cans): `024-recording-studio-from-balcony.jpg`, `028-sewer-boiler-and-tanks.jpg`, `099-early-room-without-light.jpg`."),
 ("poster, cutout, lamp, pipe, barrel, crate, desk.",
  "poster, cutout, lamp, pipe, barrel, crate, desk (`004-lobby-work-room.jpg`, `023-cutout-peeks-round-doorway.jpg`, `026-sammys-sanctuary-valve.jpg`)."),
 ("corridors of one chapter look alike (about 30 negative reviews, see 09-10).",
  "corridors of one chapter look alike (about 30 negative reviews, see 09-10; compare `047-little-miracle-station-corridor.jpg` with `070-administration-corridor-desks.jpg`)."),
 ("Stiff or limited character movement (N532, P916).",
  "Stiff or limited character movement (N532, P916; stills cannot show it)."),
 ("a few call it brown rather than sepia (N224).",
  "a few call it brown rather than sepia (N224); the black-and-white mode shows the rooms without it (`077-black-and-white-mode-corridor.jpg`)."),
 ("Weak camera smoothness on fast screens (see table above).",
  "Weak camera smoothness on fast screens (see table above; not visible in stills)."),
 ("the lifelike faces of the two angels sit less well in the drawn world than Boris and Bendy do.",
  "the lifelike faces of the two angels (`052-twisted-alice-at-control-desk.jpg`, `068-allison-and-tom.jpg`) sit less well in the drawn world than Boris and Bendy do; ink on the floor in `034-sammys-mask-and-axe-in-ink.jpg`."),
 ("| Cans of \"Bacon Soup\" (pork) as the healing food |",
  "| Cans of \"Bacon Soup\" (pork) as the healing food (a soup can in `083-credits-art-boris-copies.jpg`) |"),
]
for a, b in pairs:
    n = s.count(a)
    print(n, a[:50])
    if n == 1:
        s = s.replace(a, b)
open(p, 'w', encoding='utf-8', newline='\n').write(s)
