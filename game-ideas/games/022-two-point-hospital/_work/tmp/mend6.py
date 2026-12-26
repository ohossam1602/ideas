import io, sys

f = sys.argv[1] + '/images/index.md'
t = io.open(f, encoding='utf-8', newline='').read()
R = [
    ('clipped hedges, street and small town around it.', 'clipped hedges, paths and lawn around it.'),
    ('seven buildings: four GP\'s Offices are filled with dozens of white cabinets in rows;',
     'many buildings: several rooms (GP\'s Offices, by the look) are filled with dozens of white cabinets in rows;'),
]
for old, new in R:
    n = t.count(old)
    if n != 1:
        print('NOT APPLIED', n, old[:80])
        continue
    t = t.replace(old, new)
io.open(f, 'w', encoding='utf-8', newline='').write(t)
print('done', len(R))
