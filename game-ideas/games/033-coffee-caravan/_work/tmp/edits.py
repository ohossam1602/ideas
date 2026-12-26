import io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
base = 'D:/Omar Games/games/033-coffee-caravan/'
E = []
def e(f, old, new):
    E.append((f, old, new))

# 00 overview
f = '00-overview.md'
e(f, 'This is their first own full game | CzechCrunch, 2024-02-08; Automaton, 2023-10-24 |',
     'CzechCrunch calls this their first "real" video game (translated); small earlier titles of the studio are listed too, such as Lhota Theories (2020) and Pozor meteorit! (2018) | CzechCrunch, 2024-02-08; Automaton, 2023-10-24; VisionGame studio page |')
e(f, '**Mixed up easily:** "Coffee Caravan: Own Story" (NGG, Google Play) is a different game by other people.',
     '**Mixed up easily:** *Coffee Caravan: Own Story* (NGG, Google Play, seen only in a search result) is a different game by other people.')

# 01 gameplay
f = '01-gameplay.md'
e(f, 'and a line across the map with the words "Recommended café quality" and two stars.',
     'and a line across the map with the words "Recommended café quality" and two stars. The legend names shop, treasure, easy customers, hard customers and unknown; start and Extreme Day are not in it (`016-map-start-coffee-world.jpg`).')
e(f, '| All 15 tea recipes, Extreme Day | 3 stars plus 1 extra | 12 | 2.23x |',
     '| All 15 tea recipes, Extreme Day | 3 stars plus 1 extra | 12 | 2.23x |\n| All 14 coffee recipes, map L (`073-setup-fourteen-coffee-recipes-quality.jpg`) | 3 stars plus 1 extra | 4 | 2.23x |')
e(f, '(P813, P860; Steam news, 2024-11-13)', '(P860; Steam news, 2024-11-13)')
e(f, '- **Victory:** "New caravan unlocked", the next size, more room inside and outside, and a crown as a hat after a world\'s maps.',
     '- **Victory:** on the first map the screen says "New caravan unlocked!" and gives caravan M (`067-new-caravan-unlocked.jpg`). On the second it gives caravan L plus 400 coins (`069-win-screen-caravan-l-and-400-coins.jpg`). After the third it says "You are now a true master barista" and gives a crown to wear (`070-true-master-barista-crown.jpg`).')
e(f, 'the fastest time counts on a world leaderboard.',
     'the fastest time counts on a world leaderboard. The title screen shows a box for it with a countdown and the buttons Play and Results (`071-save-slots-and-weekly-challenge.jpg`).')

# 02 content
f = '02-content.md'
e(f, '| Decorations | 13 | Yes, four prices missing |', '| Decorations | 13 | Yes, three prices missing |')
e(f, '| Lasting road effects | 9 seen | Not certain that these are all |', '| Lasting road effects | 9 symbols seen on pictures, one more reported | Not certain that these are all |')
e(f, 'First machines, first types of guests | Caravan M, crown hat |', 'First machines, first types of guests | Caravan M |')
e(f, 'Larger square, more tables | Caravan L |', 'Larger square, more tables | Caravan L and 400 coins (`069`) |')
e(f, '| Nothing larger. The map starts again |', '| Nothing larger; a crown to wear (`070`). The map starts again |')
e(f, '| Sleepy face with closed eyes | Eating and drinking speed −20% | `058` |',
     '| Sleepy face with closed eyes | Eating and drinking speed −20% (in words: "Drinking -20%") | `058`, `072` |')
e(f, '| Footprints | Walking speed, value not found (guess from the symbol) | `044` |',
     '| Footprints | Walking speed, value not found (guess from the symbol) | `044` |\n| Sun, shown twice at once | Not found | `076` |')
e(f, '| Speed Plant | not found | Own walking speed +10%, not during setup |', '| Speed Plant | 45 (`074`) | Own walking speed +10%, not during setup |')
e(f, 'three beards, earrings; blue hair since 1.3.', 'three beards, earrings; blue hair since 1.3. The extras tab also holds two bow ties, a backpack, a wristwatch, braces and shoes (`075`).')
e(f, 'chef hat, crown (reward), sunglasses', 'chef hat, crown (reward for the third map, `070`), sunglasses')
e(f, 'Prices of Catchy Ad, Giant Ice Cream Cone, Pinwheels, Speed Plant and popsicle freezer; coins per cup of most recipes.',
     'Prices of Catchy Ad, Giant Ice Cream Cone, Pinwheels and popsicle freezer; coins per cup of most recipes; the coin prize of the first and third map; the meaning of the sun symbol.')
e(f, '| Weekly Challenge | Given recipe and layout, world ranking by time (1.4) |',
     '| Weekly Challenge | Given recipe and layout, world ranking by time (1.4); a box on the title screen shows a countdown, Play and Results (`071`) |')

# 03 economy
f = '03-progression-and-economy.md'
e(f, 'Caravan M: more squares inside and outside, a crown as a hat |', 'Caravan M: more squares inside and outside (`067-new-caravan-unlocked.jpg`) |')
e(f, '| Map 2 won | Extreme Day with at least 4 recipes | Caravan L |', '| Map 2 won | Extreme Day with at least 4 recipes | Caravan L and 400 coins (`069-win-screen-caravan-l-and-400-coins.jpg`) |')
e(f, 'Crown; nothing larger comes after it (P107, P112, P257)', 'A crown to wear and the words "You are now a true master barista" (`070-true-master-barista-crown.jpg`); nothing larger comes after it (P107, P112, P257)')
e(f, 'Other rules: Wealthy Persons pay more,', 'Winning the second map pays 400 coins on top (`069-win-screen-caravan-l-and-400-coins.jpg`); what the first and third map pay was not found. Other rules: Wealthy Persons pay more,')
e(f, 'Price for four to six hours (N76, N97, N104)', 'Price for three to four hours of content (N47, N51, N76)')
e(f, 'In pictures stand 4,316, 4,409 and 5,989 coins with little or nothing left to buy (`027-select-recipes-cafe-quality.jpg`, `022-shop-coffee-tree-complete.jpg`, `042-coffee-large-all-machines-5989-coins.jpg`).',
     'In pictures stand 4,316, 4,409, 5,989 and 10,158 coins with little or nothing left to buy (`027-select-recipes-cafe-quality.jpg`, `022-shop-coffee-tree-complete.jpg`, `042-coffee-large-all-machines-5989-coins.jpg`, `078-ice-cream-caravan-l-10158-coins.jpg`).')

# 04 art
f = '04-art-and-look.md'
e(f, 'ten equal flower boxes in a row are exactly equal (`046-tea-large-red-pink-ground.jpg`, `043-coffee-large-garden-of-flower-boxes.jpg`).',
     'ten equal flower boxes in a row are exactly equal (`046-tea-large-red-pink-ground.jpg`, `043-coffee-large-garden-of-flower-boxes.jpg`, `077-still-standstill-decoration-field.jpg`).')
e(f, 'The new caravan is shown as a white toy in a circle (`067-new-caravan-unlocked.jpg`).',
     'The new caravan is shown as a white toy in a circle (`067-new-caravan-unlocked.jpg`, `069-win-screen-caravan-l-and-400-coins.jpg`); the last prize is one crown in a circle (`070-true-master-barista-crown.jpg`).')

# 05 story
f = '05-story-and-characters.md'
e(f, 'Texts are short and factual ("The customer ran out of patience. Start again from the beginning.").',
     'Texts are short and factual ("The customer ran out of patience. Start again from the beginning." (translated) from the Japanese failure screen, `035-failure-screen.jpg`).')
e(f, 'bows, flower wreath, crown after a victory),', 'bows, flower wreath, crown after winning all three maps),')
e(f, 'and since 1.3 glasses, beards, moustaches and earrings.', 'and since 1.3 glasses, beards, moustaches and earrings. The extras tab also has bow ties, a backpack, a wristwatch, braces and shoes (`075-character-creator-extras-tab.jpg`).')
e(f, 'and the most frequent wish beside them is a cat.', 'and the wish that goes with them most often is a cat (about seven reviews).')

# 06 sound
f = '06-sound-and-music.md'
e(f, 'the makers wanted the experience to be "as authentic as possible" and used the tools of their own kitchen (CzechCrunch, 2024-02-08, translated).',
     'the makers wanted the experience to be "as authentic as possible" (translated) and used the tools of their own kitchen (CzechCrunch, 2024-02-08).')

# 07 controls
f = '07-controls-and-interface.md'
e(f, 'Hardly explained (P251, P613) |', 'Clumsy to one player (P251), unexplained to another (P613) |')
e(f, '| **Difficulty** | A speedometer',
     '| **Pause** | Continue, Settings, Controls, Difficulty, Recipes, Appliances, Tutorial, Report bug, Save and quit to menu (`029-pause-menu.jpg`) |\n| **Choose a save** | Three places. A used one shows date and time, world, level and three figures with symbols: armchair, recipe book, caravan size (`071-save-slots-and-weekly-challenge.jpg`) |\n| **Weekly challenge box** | On the title screen: picture of the drink, countdown, a number beside a bar symbol, buttons Play and Results (`071-save-slots-and-weekly-challenge.jpg`) |\n| **Difficulty** | A speedometer')
e(f, '"Failed! The customer ran out of patience. Start again from the beginning.", two lists',
     '"Failed! The customer ran out of patience. Start again from the beginning." (translated) from the Japanese screen, two lists')
e(f, '| No number of guests still to come, no clock that says how long the day lasts | P696 |', '| The map does not say how many guests a stop brings, and no clock says how long the day lasts | P696 |')
e(f, '| Map symbols had no words at first; pointing at them says nothing | N74 |',
     '| Map tiles carry no words and pointing at one says nothing; the legend at the left (`016-map-start-coffee-world.jpg`) is easy to miss | N74 |')
e(f, '- Three places for saves. One world per save.', '- Three places for saves (`071-save-slots-and-weekly-challenge.jpg`). One world per save.')
e(f, '6. Show "3 guests to come" and', '6. Show *3 guests to come* and')

# 08 liked
f = '08-what-players-liked.md'
e(f, '"Coffee Caravan helps at this point" (P664).', '"Coffee Caravan helps at this point" (translated) (P554).')
e(f, '"i had an army of dogs distracting my customers" (P554).', '"i had an army of dogs distracting my customers" (P664).')
e(f, '"I don\'t like games that drag on, so I was rather satisfied" (P1050, ten hours).', '"I don\'t like games that drag on, so I was rather satisfied" (translated) (P1050, ten hours).')
e(f, 'about 20 reviews praise them, and about as many ask for cats or for petting.', 'about 20 reviews praise them; about 9 more wish for cats or want to pet the dogs.')
e(f, 'about 20 reviews; some changed their vote because of it.', 'about 20 reviews; some, like P177 and P420, praise how quickly a complaint was answered.')

# 09 disliked
f = '09-what-players-disliked.md'
e(f, '"more than 30 machines and decorations must all be placed again by hand" and the mouse does not help (N19).',
     '"more than 30 machines and decorations must all be placed again by hand" (translated) and the mouse does not help (N19).')
e(f, 'done "only by moving the figure" (N96).', 'done "only by moving the figure" (translated) (N96).')
e(f, '"like an Americano with too much water" (N5, 21 votes).', '"like an Americano with too much water" (translated) (N5, 21 votes).')
e(f, '"Don\'t be fooled by the cute graphics." (N20).', '"Don\'t be fooled by the cute graphics." (translated) (N20).')
e(f, '"in the end you play only with similar recipes" (P1050).', '"in the end you play only with similar recipes" (translated) (P1050).')
e(f, '| 2026-10 | 84% of 19 | "too easy", "nothing after the third map" (N105, N106) |',
     '| 2026-10 | 84% of 19 | "there is nothing after that", "way too easy" (N105); "more stale and boring" (N106) |')
e(f, '2. **After four to six hours:**', '2. **After three to five hours:**')
e(f, 'for fine aiming, but it is hardly explained (P251, P613).', 'for fine aiming, but one player finds it clumsy (P251) and another asks what it is (P613).')
e(f, 'Another played coffee for six hours too long without knowing (P630).', 'Another played the coffee world for six hours before he found this out (P630).')
e(f, 'one picture shows 5,989 (Coffee World, caravan L).', 'pictures show 5,989 (Coffee World, `042-coffee-large-all-machines-5989-coins.jpg`) and 10,158 (Ice Cream World, `078-ice-cream-caravan-l-10158-coins.jpg`).')
e(f, '| Music reported on YouTube since 2025-07-16 (N89, P1107) | 2025 | Not found |',
     '| Music reported on YouTube since 2025-07-16 (N89, P1107) | 2025 | Not found |\n| Things bought in the shop missing at the next stop; a tea lesson ends by serving coffee (P257, N21) | May and June 2024 | Not found in the patch notes |')

# 10 similar
f = '10-similar-games.md'
e(f, 'to learn how to be "cute, relaxed, busy yet not fiddly" (P591, 91 votes).', 'to learn how to be "cute, relaxed, busy yet not fiddly" (translated) (P591, 91 votes).')
e(f, 'A menu needs reasons to change ("dish of the week" is missing there too).', 'A menu needs reasons to change (a dish of the week is missing there as well).')
e(f, 'the simplest cure for "the same guests every day".', 'the simplest cure for seeing the same guests every day.')

# 11 ours
f = '11-how-ours-could-be-better.md'
e(f, 'with one hint about what was slow ("cups were missing at 2:10").', 'with one hint about what was slow (*cups were missing at 2:10*).')
e(f, 'The player sees before opening: "calm board: about 8 guests", "full board: about 14, among them the raftsmen".', 'The player sees before opening: *calm board: about 8 guests* or *full board: about 14, among them the raftsmen*.')
e(f, 'Someone who gets the wrong dish smiles: "Not mine, but it smells good."', 'Someone who gets the wrong dish smiles: *Not mine, but it smells good.*')
e(f, '"Put away" and "sell for the full price" are one touch each.', '*Put away* and *sell for the full price* are one touch each.')
e(f, 'Before the first cup: "With a clock", "With a gentle clock", "Without a clock".', 'Before the first cup: *With a clock*, *With a gentle clock*, *Without a clock*.')
e(f, '"Three guests to come", the price on the order card,', '*Three guests to come*, the price on the order card,')
e(f, 'At 11.99 USD four to six hours were felt as thin (09-1).', 'At 11.99 USD three to five hours were felt as thin (09-1).')

# pictures index
f = 'images/index.md'
e(f, 'new guests and rewards (065 to 067), early version (068).',
     'new guests and rewards (065 to 067), early version (068). Added later: rewards (069, 070), more menus and figure parts (071 to 075), queue, decoration and a rich late game (076 to 078).')
e(f, '**No picture was found of:** the weekly challenge and its leaderboard,', '**No picture was found of:** the weekly leaderboard (only its box on the title screen, 071),')
e(f, 'What decoration bought only for numbers looks like: the same pieces in rows (the sign boards and newsstands can be seen here)',
     'What decoration bought only for numbers looks like: the same pieces in rows (the red signs are probably the Catchy Ad, the stools with paper the News Stand)')

bad = 0
files = {}
for f, old, new in E:
    if f not in files:
        files[f] = open(base + f, encoding='utf-8', newline='').read()
    n = files[f].count(old)
    if n != 1:
        print('NOT APPLIED (%d):' % n, f, '|', old[:90]); bad += 1; continue
    files[f] = files[f].replace(old, new)
for f, t in files.items():
    open(base + f, 'w', encoding='utf-8', newline='').write(t)
print(len(E) - bad, 'applied,', bad, 'failed')
