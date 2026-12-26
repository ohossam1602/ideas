import io, sys

root = sys.argv[1]
f = root + '/images/index.md'
t = io.open(f, encoding='utf-8', newline='').read()
R = [
    ('Start of Melt Downs next to the power station with $250,000', 'Start of Melt Downs with $250,000'),
    ('two buildings, one of them still nearly empty.', 'three hospital buildings (one at the upper edge), one of them still nearly empty.'),
    ('One key press turns one hidden value into colour on the floor; it also shows that the value can be cheated.',
     'One key press turns one hidden value into colour on the floor; the walls of identical cabinets also show what players do for numbers.'),
    ('a patient turned into a toy robot tramples a hologram city.', 'a patient turned into a toy robot tramples a model city inside a ring of light.'),
    ('Windsock City with dam, railway and green power machines.', 'Windsock City: white towers with planted roofs, a dam, a train and solar panels.'),
    ('vegetable beds and a water wheel tower.', 'vegetable beds and a wind pump.'),
    ('outside stand planters that sell tomatoes and carrots.', 'outside stand planters marked with tomatoes and carrots.'),
    ('small three-wheelers and a monster-truck ambulance.', 'small ambulance cars and a monster-truck ambulance.'),
    ('Screen "Jobs": nine doctors as lines,', 'Screen "Jobs": nine doctors as lines (eight in view),'),
    ('a playwright in a ruff, a knight in armour and a man in a dog costume; behind them a wooden puppet at a pedal machine.',
     'a man dressed as an old playwright, a knight in armour and a man in a dog costume; behind them a wooden puppet with a concertina, joined by a pipe to a box with cogwheels.'),
]
for old, new in R:
    n = t.count(old)
    if n != 1:
        print('NOT APPLIED', n, old[:80])
        continue
    t = t.replace(old, new)
io.open(f, 'w', encoding='utf-8', newline='').write(t)
print('done', len(R))
