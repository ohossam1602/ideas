import io, sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
BASE = 'D:/Omar Games/games/033-coffee-caravan/'

E = []


def rep(f, old, new):
    E.append((f, old, new))


# 1 practice mode
rep('01-gameplay.md', '4. **Practise** (light bulb tile): try the layout with the chosen recipes, no guests, no clock.',
    '4. **Practise** (light bulb tile, "Practice mode"): try the layout with the chosen recipes at no risk. A comment under the Steam achievement guide says even the queue of eight guests (Still Standstill) can be reached here, so guests seem to come (a player\'s word, seen on no picture).')
rep('01-gameplay.md', '- **Practice mode:** free trying, no guests.',
    '- **Practice mode:** free trying of the whole layout before the day, at no risk (P103). The single recipe lesson is a different thing: an empty stage without guests.')
rep('02-content.md', '| Practice | One recipe with a tick list, or the whole layout without guests |',
    '| Practice | One recipe with a tick list on an empty stage without guests (`013`), or the whole layout at no risk (light bulb tile) |')

# 2 lesson during the day is disputed
rep('01-gameplay.md', '- **Gaps:** the lesson cannot be opened during a day (N42).',
    '- **Gaps:** whether a lesson can be opened in the middle of a day is disputed (N42 says it cannot; P257 says the recipe list opens it at any time).')
rep('07-controls-and-interface.md', '| Recipe lesson cannot be opened during the day | N42 |',
    '| One player finds no way to try a recipe during the day; another says the recipe list opens the lesson at any time | N42, P257 |')
rep('11-how-ours-could-be-better.md', '| Practice of every recipe without a clock | 08-12 | Also in the middle of a day |',
    '| Practice of every recipe without a clock | 08-12 | One tap away also in the middle of a day |')

# 3 question marks can be a treasure
rep('01-gameplay.md', '| Unknown | Question mark | A normal day, a free shop, a new kind of guest, or an effect for the rest of this map |',
    '| Unknown | Question mark | A normal day, a free shop, a free gift as at a treasure, a new kind of guest, or an effect for the rest of this map |')
rep('02-content.md', '| Unknown | A working day, a free shop, a new guest type, or a lasting effect |',
    '| Unknown | A working day, a free shop, a free gift as at a treasure, a new guest type, or a lasting effect |')

# 4 ice cream lessons
rep('02-content.md', '| Diligent Student of Ice Cream | 3.8% | 10 ice cream lessons |',
    '| Diligent Student of Ice Cream | 3.8% | 10 different ice cream items; making them in lessons counts |')
rep('03-progression-and-economy.md', '20 plants, 10 lessons per world; see 02)',
    '20 plants, 10 lessons each for coffee and tea, 10 different ice cream items; see 02)')

# 7 money count
rep('09-what-players-disliked.md', '| 12 | Money becomes useless | 40 | 8 |', '| 12 | Money becomes useless | 37 | 8 |')
rep('09-what-players-disliked.md', '- **How often:** about 40 reviews.\n- **Reason behind it:** machines stay for ever',
    '- **How often:** about 37 reviews (the counts noted while reading, added up, so an estimate; 8 of them negative).\n- **Reason behind it:** machines stay for ever')

# 8 broken shop screen
rep('07-controls-and-interface.md', '| Wrong picture order or text in the shop after a window switch (2024) | N24, P584, P865 |',
    '| The shop screen can fall apart: cards on one another, headings overlapping, the tree moved up, wrong prices or picture order (`074-shop-japanese-appliances-decorations.jpg`; reports from 2024 to January 2025). Long texts do not shrink (P584); leaving to the menu can put it right (P151, P865) | N24, P151, P584, P637, P771, P865 |')
rep('09-what-players-disliked.md', '"coffee" in the texts of the Tea World (N21, P257).\n- **How often:** about 15 reviews; most from 2024.\n',
    '"coffee" in the texts of the Tea World (N21, P257). The worst case is a shop that falls apart, with the tree moved and cards lying on one another (`074-shop-japanese-appliances-decorations.jpg`; P637, P771, P865).\n'
    '- **How often:** about 15 reviews; most from 2024.\n'
    '- **Reason behind it:** texts that need three lines do not shrink, so they run over pictures and cards (P584). Opening the screen again from the main menu puts it right for some (P151, P865).\n'
    '- **Quotes:** "It condenses and choosing an option is impossible." (P637). "the artwork/text overlaps in the shop when elements are 3-liners, due to the text not shrinking" (P584).\n')

# 9 missing parts
rep('09-what-players-disliked.md', '2025-11-11 (Steam news, read 2026-12-25).\n- **How often:** about 6 reviews, most of them recent.\n',
    '2025-11-11 (Steam news, read 2026-12-25).\n- **How often:** about 6 reviews, most of them recent.\n'
    '- **Reason behind it:** on 2025-11-11 the two developers wrote that they were still working on a co-op update and new content (Steam news). A large feature with no date leaves a long stretch with nothing to show (this second part is a guess).\n')
rep('09-what-players-disliked.md', '- **How often:** about 6 reviews (P1050, P1106, P1189, P1223 and others).\n',
    '- **How often:** about 6 reviews (P1050, P1106, P1189, P1223 and others).\n'
    '- **Reason behind it:** every ingredient and machine takes a square of its own and the caravan stops growing at L, so each new recipe costs floor space.\n')
rep('08-what-players-liked.md', '- **What exactly:** a practice mode shows each recipe step by step with ticks, without guests and without a clock, as often as you like.',
    '- **What exactly:** each recipe has its own lesson on an empty stage that shows the steps one by one with ticks, without guests and without a clock, as often as you like (`013-tutorial-americano-checklist.jpg`).')
rep('08-what-players-liked.md', 'Here people first learn with their hands, then with the clock.\n',
    'Here people first learn with their hands, then with the clock.\n'
    '- **Quotes:** "even if you did not practise then, you can practise again and again later from the recipes" (translated) (P251). "after doing it along once you hardly forget it" (translated) (P257).\n')
rep('08-what-players-liked.md', 'build this in from the start, and let people open it also in the middle of the day (asked for in N42).',
    'build this in from the start, and make it easy to open in the middle of the day (N42 found no way; P257 says the recipe list already allows it).')
rep('08-what-players-liked.md', '- **How often:** about 20 reviews; some, like P177 and P420, praise how quickly a complaint was answered.\n',
    '- **How often:** about 20 reviews; some, like P177 and P420, praise how quickly a complaint was answered.\n'
    '- **Reason behind it:** two people answer in person, and players saw their own complaint turned into a switch or a shorter button hold within days (P177, P216).\n')
rep('08-what-players-liked.md', '- **Reason behind it:** the weekly task gives a reason to come back after everything is bought.\n',
    '- **How often:** about 30 mentions in all (weekly challenge about 16, short sessions about 8, stream visits about 5; estimates).\n'
    '- **Reason behind it:** the weekly task gives a reason to come back after everything is bought.\n'
    '- **Quotes:** "if you enjoy optimizing, take part in weekly challenges where every second counts" (P1180). "I love the added weekly challenges. There should be an incentive or reward if you complete it each week!" (P1018).\n')

# 10 wording
rep('07-controls-and-interface.md', '- Deleting a save by controller needs a confirmation since 1.2.0, because one player nearly lost everything (P308).',
    '- Since 1.2.0 deleting a save by controller asks for confirmation. P308 had asked for this after almost deleting a file.')
rep('08-what-players-liked.md', 'and each one ends in a full cup and a coin sound.',
    'and each one ends in a full cup and coins (since 1.3 the sum earned is shown for each order).')
rep('00-overview.md', '| First nine days | More than 10,000 players | CzechCrunch, 2024-05-29 |',
    '| Players by 2024-05-29 | More than 10,000 | CzechCrunch, 2024-05-29 |')
rep('12-sources.md', 'Second interview (2024-05-29): 10,000 players in nine days, countries, balance as the hardest task',
    'Second interview (2024-05-29): over 10,000 players by then, countries, balance as the hardest task')
rep('01-gameplay.md', 'eating and drinking speed −20% (pictures; P3; Bonus Action, 2026-04-25).',
    'eating and drinking speed −20% (pictures; P3; Bonus Action, 2026-04-25). Two more symbols stand on pictures without words: footprints (walking speed, a guess; `044`) and a sun (meaning not found; `076`).')
rep('02-content.md', '| Catchy Ad (red standing sign, `077`) |', '| Catchy Ad (standing sign, red in the Tea World, `077`) |')

# picture index
P = 'images/index.md'
OLD_SHOP = '| Shop (Japanese): coffee tree with unbought drinks as question marks, espresso machine with grinder 200, four small cups 75, fast-growing plant 45 (+10% walking speed), dog house 180 (+15% patience); long Japanese names run over one another | Test every language in the real windows: vertical text breaks the whole panel |'
NEW_SHOP = '| Shop (Japanese) with its layout broken: the recipe tree has moved up out of its star rows, appliance cards lie on one another with names running down the screen letter by letter, and the headings for upgrades and decorations overlap. Readable: espresso machine with grinder 200, four small cups 75, fast-growing plant 45 (+10% walking speed), dog house 180 (+15% patience) | A shop built from lists must be tried with every language and window size: one text that does not shrink can tip the whole screen over |'
rep(P, OLD_SHOP, NEW_SHOP)

# 11 sources
rep('12-sources.md', '| https://impress.games/press-kit/broccoli-games/coffee-caravan | Opened, but empty without scripts | A press kit, if there is one |\n',
    '| https://impress.games/press-kit/broccoli-games/coffee-caravan | Opened, but empty without scripts | A press kit, if there is one |\n'
    '| https://steamcommunity.com/sharedfiles/filedetails/?id=3486226451, ?id=3374533019 (Spanish), ?id=3251703717 (Russian) and https://steamcommunity.com/app/2649080/discussions/ | Not opened: the limit of two Steam community guides or discussions was used up | Other players\' tips; bugs and wishes in the forum |\n')
rep('12-sources.md', '**Search:** the shared budget for web searches was used up on 2026-12-25 at 01:08. After that only known addresses could be opened, so a small blog or a late report may be missing.',
    '**Search:** the shared budget for web searches ran out on 2026-12-25 at 01:08, during the first pass. Later passes had only a few searches (the last two, on what the Hard level changes, found nothing new), so a small blog or a late report may be missing.')

texts = {}
bad = 0
for f, old, new in E:
    if f not in texts:
        texts[f] = open(BASE + f, encoding='utf-8', newline='').read()
    s = texts[f]
    nl = '\r\n' if '\r\n' in s else '\n'
    o = old.replace('\n', nl)
    n = new.replace('\n', nl)
    c = s.count(o)
    if c != 1:
        bad += 1
        print('NOT APPLIED (found %d): %s | %s' % (c, f, old[:90]))
        continue
    texts[f] = s.replace(o, n)

for f, s in texts.items():
    open(BASE + f, 'w', encoding='utf-8', newline='').write(s)
print('edits:', len(E), 'not applied:', bad, 'files written:', len(texts))
