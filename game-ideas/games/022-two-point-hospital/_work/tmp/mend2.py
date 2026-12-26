import io, sys

R = []


def r(f, old, new):
    R.append((f, old, new))


r('00-overview.md',
  '| Oct 2018 | Copy a room, rename and dress staff; free Sandbox mode (29 Oct); Halloween illness |',
  '| Sep to Oct 2018 | Copy a room (by 2 Oct), rename and dress staff; free Sandbox mode (29 Oct); Halloween illness |')
r('00-overview.md',
  'the bundle with everything costs $109.88, on sale $24.68 (Steam, 2026-12-25)',
  'the bundle with everything paid is listed at $109.88 before discounts, $24.68 that day (Steam, 2026-12-25)')

r('01-gameplay.md', "a ceremony that can't be skipped or switched off |", "a ceremony that can't be switched off (N611) |")
r('01-gameplay.md', 'for many after 10 to 20 hours (see 09).', 'for many players after 10 to 30 hours (see 09).')

r('03-progression-and-economy.md',
  'where two towns stand together, one star in both is needed (Croquembouche: one star in Rotting Hill or Pelican Wharf, NS).',
  'where two towns stand together, one star in both is needed. The last step may differ: the walkthrough names Croquembouche as the one-star prize of Rotting Hill and of Pelican Wharf without a second condition, so one of the two is probably enough (NS).')
r('03-progression-and-economy.md',
  'half of the positive ones less than 38.6 hours when the reviews were collected (own count, Steam reviews). Only 22.7% of all owners with achievements reach 15 stars, 3.6% all 45 (Steam, 2026-12-25).',
  'half of the positive ones less than 38.6 hours when they wrote their review (own count, Steam reviews). Only 22.7% of players have the achievement for 15 stars, 3.6% the one for 45 (Steam, 2026-12-25).')
r('03-progression-and-economy.md',
  'award ceremonies and letters stop the clock (N611, N964).',
  'award ceremonies and outbreak alerts stop the clock (N611, N964).')
r('03-progression-and-economy.md',
  'without a sale the bundle costs $109.88, more than three times the base game',
  'at list prices the 12 parts of the full collection add up to $109.88, more than three times the base game')
r('03-progression-and-economy.md',
  '(about 13 of the negative reviews since 2024)',
  '(about a dozen of the negative reviews from 2023 on)')

r('04-art-and-look.md', '(each opened at full size), plus interviews.', '(each looked at), plus interviews.')
r('04-art-and-look.md', 'picture 017 carries nearly 40 signs at once', 'picture 017 carries more than 30 signs at once')

r('05-story-and-characters.md',
  'about a third of the 998 positive reviews read (334, my count) name humour, radio or cures.',
  'about a third of the 998 positive reviews read (about 330, see 08) bring up humour, illnesses, cures, the announcer or the radio.')
r('05-story-and-characters.md', 'the beer hat: leave out.', 'the drinks helmet (a beer-hat joke): leave out.')

r('06-sound-and-music.md',
  '**Count** (word search in the saved texts of all collected reviews): 194 of 1,000 positive and 74 of 1,085 negative reviews mention radio, announcer, music or voices.',
  '**Count** (word search in the collected reviews, several languages): about 200 of 998 positive and 80 of 1,084 negative reviews mention radio, announcer, music or voices; the exact figure depends on the word list.')

r('07-controls-and-interface.md', '(about 19 reviews from 2023 on, for example N917)', '(about a dozen reviews from 2023 on, for example N917)')

r('09-what-players-disliked.md', 'since 2024 sandbox saves that would not load until', 'from 2023 on sandbox saves that would not load until')
r('09-what-players-disliked.md', 'with a sign-up page that failed (about 13 reviews);', 'with a sign-up page that failed (about a dozen reviews);')
r('09-what-players-disliked.md', 'about 25 of 1,043 (13 about the sandbox lock).', 'about 25 of 1,043 (about a dozen about the sandbox lock).')
r('09-what-players-disliked.md', 'copy and paste by patch in September 2018,', 'copy and paste by a patch before 2 October 2018,')
r('09-what-players-disliked.md', 'room copy (September 2018), sandbox', 'room copy (by 2 October 2018), sandbox')

r('11-how-ours-could-be-better.md', '| Stars that need thousands of cures |', '| Stars that need a thousand cures |')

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
