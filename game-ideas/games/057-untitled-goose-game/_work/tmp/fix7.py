pairs = [
 ("the goose waddles out of the lake towards a bench with two sandwich halves", "the goose stands on the grass between the lake and a bench with two sandwich halves"),
 ("The purple vase is broken: the artist holds one half", "The vase (pale blue in this picture, purple in most) is broken: the artist holds one half"),
 ("waves the goose away; one shoelace is untied;", "waves the goose away; the laces of both his shoes hang loose;"),
 ("The loose lace is a small invitation to another prank.", "The loose laces are a small invitation to another prank."),
 ("two long gardens side by side, one full of round stones, one empty.", "two long gardens side by side, one full of round stones with an arch, the other nearly bare with a table, a chair and a bird bath."),
 ("Two flat maps with handwritten names: houses, pub, church, fete, park, garden, shops, river.", "Two flat maps with handwritten names (houses, pub, church, fete, park, garden, shops), the water painted blue."),
 ("a football, a duck figure, a badminton racket and two geese, one with spread wings.", "a football, what looks like the artist's goose statue without its ribbon (compare 029), a badminton racket and two geese, one with spread wings. A scene posed by players, and the only picture here that shows the goal."),
]
for name in ('images/index.md', '_work/keep.txt'):
    s = open(name, encoding='utf-8').read()
    for a, b in pairs:
        n = s.count(a)
        if n != 1:
            print('!!', name, n, a[:60]); continue
        s = s.replace(a, b)
    open(name, 'w', encoding='utf-8', newline='').write(s)
    print('done', name)
