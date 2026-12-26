p = r'D:/Omar Games/games/045-bendy-and-the-ink-machine/04-art-and-look.md'
s = open(p, encoding='utf-8').read()
pairs = [
 ("- Geometry is simple: boxes, boards, cylinders with few sides. Detail comes from drawn lines and from many small repeated props (papers, barrels, pipes, cans): `024-recording-studio-from-balcony.jpg`, `028-sewer-boiler-and-tanks.jpg`, `099-early-room-without-light.jpg`.",
  "- Geometry is simple: boxes, boards, cylinders with few sides (`099-early-room-without-light.jpg`, seen unlit). Detail comes from drawn lines and from many small repeated props: chairs, stands and pinned papers (`024-recording-studio-from-balcony.jpg`), pipes and chains (`028-sewer-boiler-and-tanks.jpg`), barrels (`016-ink-flooded-basement.jpg`), cans (`021-he-will-set-us-free-shelf.jpg`)."),
 ("sit less well in the drawn world than Boris and Bendy do; ink on the floor in `034-sammys-mask-and-axe-in-ink.jpg`.",
  "sit less well in the drawn world than Boris and Bendy do; flat black splashes on the floor boards in `016-ink-flooded-basement.jpg` and `034-sammys-mask-and-axe-in-ink.jpg`."),
 ("| Cans of \"Bacon Soup\" (pork) as the healing food (a soup can in `083-credits-art-boris-copies.jpg`) | Lentil or tomato soup, same can shape and hand-lettered label |",
  "| Cans of \"Bacon Soup\" (pork) as the healing food (cans in `021-he-will-set-us-free-shelf.jpg`, `083-credits-art-boris-copies.jpg`) | Lentil or tomato soup, in a tin and with a label of our own design |"),
]
for a, b in pairs:
    n = s.count(a)
    print(n, a[:50])
    if n == 1:
        s = s.replace(a, b)
open(p, 'w', encoding='utf-8', newline='\n').write(s)
