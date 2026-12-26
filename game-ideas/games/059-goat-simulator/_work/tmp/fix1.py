import io
def rep(f, old, new):
    s = open(f, encoding='utf-8').read()
    n = s.count(old)
    if n != 1:
        print('NOT DONE (found %d): %s | %s' % (n, f, old[:60])); return
    open(f, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print('ok', f, old[:40])
f='00-overview.md'
rep(f, 'ESRB Mature on PC ("Blood, Violence, Crude Humor, Drug Reference, Strong Language"), Teen on consoles', 'ESRB "M for Blood, Violence, Crude Humor, Drug Reference, and Strong Language" on PC, Teen on consoles (official wiki)')
rep(f, '| Players | 1; up to 4 on one split screen on PC, Xbox One and PS4, 2 on Xbox 360 and PS3. No online play |', '| Players | 1; up to 4 on one split screen on PC, Xbox One and PS4, 2 on Xbox 360 and PS3. Switch: Nintendo\'s own store pictures show a second player joining and a two-part screen, while the official wiki says the Switch version has no split screen. No online play |')
rep(f, 'There is no story, no enemy who can stop you and no end: you play until you have seen the jokes,', 'There is no story and no end, and on the two base maps nothing can stop you: you play until you have seen the jokes,')
rep(f, 'Players mostly paid little, wanted a laugh, got it and voted yes, even when they stopped after three hours.', 'My guess: many players paid little, wanted a laugh, got it and voted yes, even when they stopped after a few hours.')
rep(f, '| 2021 | Free phone version "Pocket Edition" with ads and purchases |', '| date not found | Free phone version "Pocket Edition" with ads and purchases (its App Store page carries a 2021 copyright line) |')
rep(f, 'Mood over time (Steam review history, 2026-12-25): every month since 2014 lies between 80 % and 98 % good.', 'Mood over time (Steam review history, 2026-12-25): every month from April 2014 on lies between 79.6 % and 98.1 % good.')
rep(f, 'Lowest single month August 2015 (80 %).', 'Lowest single month August 2015 (79.6 %).')
f='01-gameplay.md'
rep(f, 'one task ("a great deal of points by leaving the tongue in the harvester") can be done while you are away (Steam reviews).', 'one reviewer farmed points for the last task by "sticking my tongue into the harvester (being afk)", that is, away from the keyboard (Steam reviews).')
rep(f, 'and nearly always mean "bring thing A to person B".', 'and nearly always ask you to bring one thing to one person.')
rep(f, 'Every headbutt makes people lose coins. The coins fall into one common pot; at fixed sums the next part of the colony opens by itself (museum at 5,000, hover bike, own space ship, test chambers at 40,000, dinner with the boss at 100,000, then "become a millionaire").', 'Every headbutt makes people lose coins. The coins fall into one common pot; at fixed sums the next part of the colony opens by itself. Proven steps: test chambers at 40,000 (Steam guide), the command bridge at 50,000 and "Dinner with the CEO" at 100,000 (screen counter), then "Become a millionaire!"; the prices of earlier steps were not found.')
rep(f, '- One task line at a time, in plain or joking words ("Ooohhhhh, dat goat is really flying!").', '- One task line at a time, in plain or joking words ("Ooohhhhh, dat goat is really flying!" on the screen of the airtime task, `images/013-tongue-stuck-to-truck-wheel.jpg`).')
rep(f, 'Players say these are the true guide: "without achievements you lose three quarters of the fun".', 'Players say these are the true guide: without doing the achievements "you lose three quarters of the fun" (translated from Chinese).')
f='02-content.md'
rep(f, '| PAYDAY | Masks from 25 dollars, drill, music box, game disc, cats, burger, sausage "made from 80 cats", cannons |', '| PAYDAY | Masks from 25 dollars, drill, music box, game disc, cats, burger, a sausage (the game\'s own message: "Nice! A sausage made from 80 cats"), cannons |')
