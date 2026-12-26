import io, sys

f = sys.argv[1] + '/04-art-and-look.md'
t = io.open(f, encoding='utf-8', newline='').read()
nl = '\r\n' if '\r\n' in t else '\n'
lines = t.split(nl)


def add_column(header, title, values):
    i = lines.index(header)
    lines[i] = lines[i] + ' ' + title + ' |'
    lines[i + 1] = lines[i + 1] + '---|'
    j = i + 2
    used = []
    while j < len(lines) and lines[j].startswith('|'):
        key = lines[j].split('|')[1].strip()
        lines[j] = lines[j] + ' ' + values[key] + ' |'
        used.append(key)
        j += 1
    assert len(used) == len(values), (header, used)


add_column('| Material | How it is done |', 'Seen in', {
    'Skin': '068', 'Cloth': '031, 068', 'Metal': '073, 075', 'Wood': '013, 007', 'Floors': '021', 'Glass': '045'})
add_column('| Room | Walls | Floor | Key object | Joke |', 'Seen in', {
    "GP's Office": '005, 012', 'Pharmacy': '005, 010', 'Ward': '077', 'Psychiatry': '083, 067', 'Staff Room': '082',
    'Clown Clinic': '012, 088', 'De-Lux Clinic': '072, 056', 'Chromatherapy': '073', 'Head Office': '075',
    'Research': '021', 'X-Ray': '015', 'Surgery': '076', 'Cryptology': '084',
    'Wash Pit, Hive Mind and other add-on rooms': '049, 060, 054'})

i = lines.index('Each room = wall in two bands + floor pattern + key machine + one joke.')
lines[i] += ' The last column gives the picture numbers in `images/`.'
io.open(f, 'w', encoding='utf-8', newline='').write(nl.join(lines))
print('ok')
