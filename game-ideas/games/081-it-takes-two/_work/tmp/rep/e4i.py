R='/home/user/gmwork/games/081-it-takes-two/'
P=[
("On two huge old joysticks (green base left, red base right) May and Cody hang on the sticks and steer a small block figure each on a red television; a bar above reads \"HACKING PROGRESS...\"; grey cushion cloth forms the ceiling. | A task becomes readable when the big object on stage shows a tiny second game: the colour of the base is the colour of the figure on the screen, and one bar shows how far both have come.",
 "On two huge old joysticks (green base left, orange-red base right) May and Cody hang on the sticks and steer a small block figure each, one pink, one green, on a red television; one common bar above reads \"HACKING PROGRESS...\"; grey cushion cloth forms the ceiling (place probably the pillow fort, guess). | A task becomes readable when the big object on stage shows a tiny second game and one bar shows how far both have come. Do it better: give base, figure and player the same colour; here they agree only roughly."),
("left May at four red buttons (flash, face, whirl, nut) and a big START; right Cody","left May at four red buttons (flash, face, whirl, nut), START and STOP; right Cody"),
("May looks into a big black telescope on a wooden beam, Cody waits; subtitle \"- Hum.\".","May looks into a big black telescope on a wooden beam, Cody waits in the leaves of his garden clothes (so probably the garden chapter, guess); subtitle \"- Hum.\"."),
("a big toy doll with wool plaits lies in glowing fire next to a spiked roller and a board with four targets.","a big toy doll with wool plaits lies in glowing fire next to a spiked roller and a board with four targets; the three may belong to one big enemy that fell in (guess)."),
("Seen from above in a wooden hall: a big cracked stone bull lies with smoking gears where it ran into the wall; Cody with a round clock on his back and May look at it. | The boss is beaten by its own force: show the crack and the smoke long enough that both can enjoy it.",
 "Seen from above in a wooden hall: a small brass clockwork bull (bull's head with nose ring, long thin horns, loose cogs) lies as a smoking wreck among broken stones; behind it rises a big cracked stone body with two curved horns or arms, probably a statue (guess); Cody with a round clock on his back and May look at it. (The word \"stone\" in the file name is an older mistake.) | The boss seems beaten by its own force (guess): show the wreck, the crack and the smoke long enough that both can enjoy it. Two materials, bright brass against dull stone, tell machine and scenery apart."),
]
for f in ('images/index.md','_work/keep.txt'):
    t=open(R+f,encoding='utf-8').read()
    for o,n in P:
        c=t.count(o); print(f,c,o[:60])
        if c==1: t=t.replace(o,n)
    open(R+f,'w',encoding='utf-8').write(t)
