import io, sys

R = []


def r(f, old, new):
    R.append((f, old, new))


r('10-similar-games.md', 'Store prices, review shares and dates are from the Steam pages and Wikipedia, read 2026-12-25;',
  'Prices are US list prices (without the sale running that day); prices, review shares and dates are from Steam and Wikipedia, read 2026-12-25;')
r('10-similar-games.md', '| $24.99, 95% of 5,564; Metacritic PC 84 |', '| $29.99, 95% of 5,564; Metacritic PC 84 |')
r('10-similar-games.md', '| $24.99, 89% of 2,918; Metacritic PC 83 |', '| $29.99, 89% of 2,918; Metacritic PC 83 |')
r('10-similar-games.md', '| $12.49, 87% of 3,469; Metacritic 75 |', '| $24.99, 87% of 3,469; Metacritic 75 |')
r('10-similar-games.md', '| $14.99, 84% of 609 |', '| $29.99, 84% of 609 |')
r('10-similar-games.md', '| $17.99, 88% of 34,299; Metacritic 83 |', '| $29.99, 88% of 34,299; Metacritic 83 |')
r('10-similar-games.md', '| $12.49, 95% of 2,474; Metacritic 69 |', '| $24.99, 95% of 2,474; Metacritic 69 |')
r('10-similar-games.md', '| $19.99, "Mixed", 59% of 1,054 |', '| $29.99, "Mixed", 59% of 1,054 |')
r('10-similar-games.md', '| $20.99, 90% of 31,329; Metacritic 84 |', '| $44.99, 90% of 31,329; Metacritic 84 |')

r('00-overview.md',
  'the bundle with everything paid is listed at $109.88 before discounts, $24.68 that day',
  'the bundle with everything paid is listed at $114.88 before discounts, $24.95 that day')
r('03-progression-and-economy.md',
  'at list prices the 12 parts of the full collection add up to $109.88, more than three times the base game',
  'at list prices the 12 parts of the full collection add up to $114.88, almost four times the base game')
r('09-what-players-disliked.md', '(the Steam bundle of 12 items cost $109.88 before discount)',
  '(the Steam bundle of 12 items lists at $114.88 before discount)')

root = sys.argv[1]
cache = {}
for f, old, new in R:
    if f not in cache:
        cache[f] = io.open(root + '/' + f, encoding='utf-8', newline='').read()
    n = cache[f].count(old)
    if n != 1:
        print('NOT APPLIED', f, n, old[:80])
        continue
    cache[f] = cache[f].replace(old, new)
for f, t in cache.items():
    io.open(root + '/' + f, 'w', encoding='utf-8', newline='').write(t)
print('done', len(R))
