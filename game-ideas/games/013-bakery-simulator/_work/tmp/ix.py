p='D:/Omar Games/games/013-bakery-simulator/images/index.md'
t=open(p,encoding='utf-8').read()
def row(prefix, what=None, learn=None):
    global t
    for l in t.split('\n'):
        if l.startswith('| '+prefix):
            f=l.split('|')
            if what: f[3]=' '+what+' '
            if learn: f[4]=' '+learn+' '
            t=t.replace(l,'|'.join(f)); return
    print('missing',prefix)
row('017-','The grey medium mixer of the second bakery from above: its window shows the ingredients at 100 percent and mixing still at 0:00, the small display reads MIXABLE; warning stickers and boost bar on the case.')
row('040-','Nine golden seeded breads on two trays on a steel rack, with the order card and recipe slip for 8 Sunny Loaves (all five amounts readable).')
row('058-','Second bakery with three client orders and one "Self Made Tasks" card (20 Lava Buns pinned without an order), trays all over the table, tray trolley, the big mixer and the red press tray (Xbox).','The full mess of a many-order day; a player may also bake for himself. The order cards cover the left third of the screen.')
row('073-','Four views (Xbox): a loading screen with the Donut Dude diner, its giant doughnut and the "Pluck" tip; brownies going into a crate with the Brownie slip; the 15 kg bowl labelled "BOWL 0/15 KG"; the old oven beside the industrial oven.')
open(p,'w',encoding='utf-8',newline='').write(t)
