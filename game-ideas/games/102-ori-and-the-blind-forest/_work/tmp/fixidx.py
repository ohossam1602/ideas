p='../images/index.md'; s=open(p,encoding='utf8').read()
R=[("Display with seven blue and seven green cells, some empty.","Display: six blue energy cells full, four of six green life cells full."),
("the display shows eight blue and twelve green cells, some empty.","the display shows six of ten blue and six and a half of twelve green cells full."),
("the display shows twelve blue and nine green cells and four ability points.","the display shows ten of eleven blue and eight and a half of thirteen green cells full and four unspent ability points."),
("the display shows one ability point.","the display shows four blue cells, one ability point and four green cells."),
("Naru holds Ori on the swing, the glowing Spirit Tree stands in front of the moon behind the lake.","Naru holds Ori on the swing, the outline of the Spirit Tree stands in front of the bright moon behind the lake."),
("only slower and sadder (slowness: P263).","only slower (told by a player, P263)."),
("Gumo and Naru sit on a trunk and look at the healed forest","Gumo and Naru on a trunk look at the healed forest"),
("below on the screen blue energy cells, a round dial and green life cells.","below on the screen two blue energy cells, a round dial about 40 % full and five green life cells."),
("One warm-hearted figure as a black shape","One round, quiet figure as a black shape"),
]
for a,b in R:
    assert a in s,a; s=s.replace(a,b)
s=s.replace("For study only: never use these in a game, a shop page or anything public.\n","For study only: never use these in a game, a shop page or anything public.\n\n89 candidates were looked at, 68 kept. Left out: doubles of the same scene (12), another player's grey, brown or cropped versions (4), one fan drawing from the credits, two weaker frames of the same tree or cave (2), two near-doubles from the prologue (2). There is no picture here of the world map, the three ability trees, the options, the English menus or the Definitive Edition: no page outside could be opened on this computer, and none of the 89 candidates shows them.\n\nPlace names with (guess) in the manual follow the look of the picture and the players' descriptions; the pictures themselves carry no place names. Pictures 022, 024, 035, 046, 047, 050, 055, 057 and 067 are only 1,536 pixels wide or were cut to a wide strip by the player who took them.\n",1)
open(p,'w',encoding='utf8').write(s)
