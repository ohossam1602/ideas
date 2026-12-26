import io, sys

f = sys.argv[1] + '/11-how-ours-could-be-better.md'
t = io.open(f, encoding='utf-8', newline='').read()
R = [
    ('"Romantic", "girl or boy next door", "Heart-Throb"', 'Romantic, the girl or boy next door, Heart-Throb'),
    ('"everyone\'s favourite neighbour", "remembers birthdays"', '*everyone\'s favourite neighbour*, *remembers birthdays*'),
    ('a "pack for the trip" screen.', 'a *pack for the trip* screen.'),
    ('**Sees:** "Reputation falls: 1) long wait at test rooms, 2) cold wing B, 3) high prices".',
     '**Sees:** *Reputation falls: 1) long wait at test rooms, 2) cold wing B, 3) high prices*.'),
    ('a taste meter showing "too many of the same".', 'a taste meter showing *too many of the same*.'),
    ('**Sees:** "restore yesterday\'s save".', '**Sees:** *restore yesterday\'s save*.'),
]
for old, new in R:
    n = t.count(old)
    if n != 1:
        print('NOT APPLIED', n, old[:80])
        continue
    t = t.replace(old, new)
io.open(f, 'w', encoding='utf-8', newline='').write(t)
print('done', len(R))
