import io, sys

f = sys.argv[1] + '/_work/tmp/make12.py'
t = io.open(f, encoding='utf-8', newline='').read()
anchor = ' ("api/appdetails", "store", "add-on screenshots and text (pictures)"),'
assert t.count(anchor) == 1
sim = [('2185060', 'Two Point Museum'), ('1649080', 'Two Point Campus'), ('868360', 'Project Hospital'),
       ('494730', 'Galacticare'), ('233450', 'Prison Architect'), ('600480', 'Megaquarium'),
       ('1553000', 'War Hospital'), ('493340', 'Planet Coaster')]
new = ''.join(' ("appids=%s&cc=us", "sim", "US list price of %s"),\n' % (a, n) for a, n in sim)
new += ' ("&cc=us&l=english&filters=price_overview", "store", "US list price of the add-on"),\n'
new += ' ("app/1096580/?cc=us", "store", "US price of the Full Health Collection bundle"),\n'
t = t.replace(anchor, new + anchor)
io.open(f, 'w', encoding='utf-8', newline='').write(t)
print('added')
