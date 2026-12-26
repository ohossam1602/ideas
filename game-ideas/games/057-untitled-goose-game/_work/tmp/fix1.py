# one-off corrections, run with -I from the game folder
import io
def edit(name, pairs):
    s = open(name, encoding='utf-8').read()
    for a, b in pairs:
        n = s.count(a)
        if n != 1:
            print('!! %s: %d times: %s' % (name, n, a[:80]))
            continue
        s = s.replace(a, b)
    open(name, 'w', encoding='utf-8', newline='\n').write(s)

edit('00-overview.md', [
 ('The makers call it "a game without a name": the title', 'The makers call it "a game without a name" (translated from a Russian summary of an interview): the title'),
 ('political protest against Microsoft; owners keep it |', 'political protest against Microsoft |'),
 ('follows the goose, two zoom steps held by button | PCGamingWiki "bird\'s-eye view"; pictures |', 'follows the goose, zoom in and out by button (hold or switch) | PCGamingWiki "bird\'s-eye view"; menus `074`, `076` |'),
 ('| Later total sales | not found (Steam, Wikipedia, press searched) | 2026-12-25 |',
  '| Later total sales | not found (Steam, Wikipedia, press searched) | 2026-12-25 |\n| Steam owners who finished the game: 21.0% (completed the whole garden list: 44.6%) | 2026-12-25 | Steam achievement shares |'),
])

edit('01-gameplay.md', [
 ('Each area has a handwritten list of 6 or 7 jobs. **All but one**', 'Each area has a handwritten list of six jobs (seven at the pub). **All but one**'),
 ('the groundskeeper follows his trowel to the high street; in the bell run', 'the groundskeeper follows his trowel, and also his keys (`096-two-geese-markers-and-keys-on-the-high-street.jpg`), to the high street; in the bell run'),
 ('Round things roll: cabbage and football can only be pushed. The most hated feature of the extra list (see `09-what-players-disliked.md`, point 9).',
  'Round things roll: cabbage and football can only be pushed. Getting the football to its goal is one of the complaints about the extra list (see `09-what-players-disliked.md`, point 10).'),
 ('Choose one or two players for a save, each presses a button on an own device.', 'Choose one or two players at the start, each with an own device; the same saved progress works with either number (Steam news, 2020-09-23).'),
 ('and redder beak and feet (Polygon, 2020-08-18).', 'and redder beak and feet (Polygon, 2020-08-18). A small white triangle floats over the first goose and a dot over the second (`096-two-geese-markers-and-keys-on-the-high-street.jpg`, `099-castle-breaking-with-two-geese.jpg`).'),
 ('No levels of difficulty and no hints. It rises by: more people per area (1, 3, 2, 6), vaguer wording ("get dressed up with a ribbon"), more steps per joke, tighter ground. Press: "3.5 of 10" for everything (PowerPyx), "nothing that will have you stumped for hours" (PC Gamer). Players are split: many smooth evenings, but also people who gave up in the first garden. A player noted in September 2021 that only 43.5% of owners had finished the garden; another in April 2025 about 50%, and about 20% the whole game (N249, P720). Official figures: not found, the achievement page paused our requests.',
  'No levels of difficulty and no hints. It rises by the number of people in one place (1 in the garden, 3 in the high street, 2 in the back gardens, 6 at the pub, so not in a straight line), by vaguer wording ("get dressed up with a ribbon"), more steps per joke and tighter ground. PowerPyx, a trophy guide, rates the difficulty 3.5 of 10; PC Gamer found "nothing that will have you stumped for hours". Players are split: many smooth evenings, but also people who gave up in the first garden. Steam achievement shares (2026-12-25): 44.6% of owners completed the whole garden list, 38.4% the high street list, 27.4% the back gardens, 20.0% the pub, and 21.0% finished the game (more than the pub figure, because one job per list may stay open). So more than half of owners never completed the first list; some of them never started the game.'),
])

edit('02-content.md', [
 ('alleys with short-cut gates, a small garden with a football goal |', 'alleys with short-cut gates, a small garden with a football goal (`100-football-goal-in-the-side-garden.jpg`) |'),
 ('| Lure him out, take the keys, push the gate shut from inside | Nasty |', '| Lure him out, take the keys, push the gate shut from inside (`097-groundskeeper-locked-out-of-his-garden.jpg`) | Nasty |'),
 ('| Push the boy\'s football from the street to the goal beside the artist\'s garden | Nimble |', '| Push the boy\'s football from the street to the goal beside the artist\'s garden (`100-football-goal-in-the-side-garden.jpg`) | Nimble |'),
 ('None can be missed (PowerPyx). How many players have each: not found.',
  'None can be missed (PowerPyx). Share of Steam owners (2026-12-25): garden list 44.6%, high street 38.4%, back gardens 27.4%, pub 20.0%, finished the game 21.0%; the timed lists 2.3%, 2.2%, 1.8% and 1.7% (same order); A Secret Prize 1.7%. The page hides the figures of the other 15.'),
])

edit('03-progression-and-economy.md', [
 ('**Drop-off:** players report that only 43.5% of owners had the achievement of the first area (September 2021, N249) and about 50% in April 2025, about 20% the end (P720). Official numbers: not found (Steam community pages paused requests from this PC).',
  '**Drop-off (Steam achievement shares, 2026-12-25):** 44.6% of owners completed the whole garden list, 38.4% the high street, 27.4% the back gardens, 20.0% the pub; 21.0% finished the game, 2.3% beat the first clock, 1.7% got everything. Owners who bought and never started count in these shares too.'),
 ('a full skip after some time would keep more of the half that never leaves the first area.', 'a full skip after some time would help some of the 55% of owners who never completed the first list.'),
])

edit('04-art-and-look.md', [
 ('artist purple jumper with raspberry cap; burly man blue vest, white sleeves (`042`, `020`, `035`, `012`, `004`).',
  'artist purple cardigan over a grey-green dress, raspberry cap; burly man blue vest, white sleeves (`042`, `020`, `035`, `012`, `004`, `098-artist-garden-with-washing-line.jpg`).'),
 ('- Flat, low-edge 3D was seen "kind of everywhere" already in 2018, in the makers\' own words (GamesRadar preview); without the careful colours it would look like many cheap games.',
  '- Flat low-poly 3D was "kind of everywhere" for a while, as one of the makers said in 2018 (GamesRadar preview); without the careful colours it would look like many cheap games.'),
 ('- **Paper strip** with torn edges for a finished job (`073`).',
  '- **Paper strip** with torn edges for a finished job (`073`).\n- **Effort:** a row of small white loops beside the beak when the goose pulls hard (`099-castle-breaking-with-two-geese.jpg`).\n- **Fright:** a white "!" over a startled person (seen in players\' screenshots, not kept).\n- **Tomatoes** burst into a flat red splash that stays on the burly man\'s clothes; at a glance it reads like blood (players\' screenshots, not kept).\n- **Destruction in stages:** the model castle first cracks, then shows a brown beam inside, with loose blocks around (`099`).\n- **Two players:** a small white triangle over the first goose, a dot over the second (`096-two-geese-markers-and-keys-on-the-high-street.jpg`).'),
])

edit('05-story-and-characters.md', [
 ('| Raspberry woolly hat, purple jumper, grey-green knee trousers, blue rubber boots (`029-messy-garden-with-goose-statue.jpg`) |',
  '| Soft raspberry cap, purple open cardigan over a grey-green knee-long dress, blue rubber boots (`098-artist-garden-with-washing-line.jpg`; from behind in `029-messy-garden-with-goose-statue.jpg`) |'),
 ('knob on the beak, own honk, no story of its own (`065-key-art-heap-of-objects.jpg`).',
  'knob on the beak, own honk, no story of its own (`065-key-art-heap-of-objects.jpg`). After the end it has its own small gold crown and can wear a blue ribbon (players\' screenshots, not kept).'),
])

edit('06-sound-and-music.md', [
 ('Church bells end the timed lists, the red phone in the TV shop was made louder in version 1.0.5 because players missed it (goose.game/history).',
  'Church bells end the timed lists. Version 1.0.5 made the TV shop phone louder, so that it is heard while its owner patrols in the bell run (goose.game/history).'),
 ('listening Debussy\'s Preludes for hours" (P557)', 'listening Debussy\'s Préludes for hours" (P557)'),
])

edit('07-controls-and-interface.md', [
 ('- The controls can be read again in the pause menu; many did not find this, so version 1.0.5 added a hint.',
  '- The controls can be read again in the game; version 1.0.5 added a message on the rebind screen that says how to find that page (goose.game/history).'),
 ('| Many lose 20 minutes of picnic (P540, N624, N803) |', '| Half-finished picnics are lost this way (P540, N624, N803) |'),
 ('| Lines beside both geese | End of the shared picture | `060-two-geese-at-the-screen-edges.jpg` |',
  '| Lines beside both geese | End of the shared picture | `060-two-geese-at-the-screen-edges.jpg` |\n| White triangle over one goose, dot over the other | Two players: which goose is whose | `096-two-geese-markers-and-keys-on-the-high-street.jpg` |\n| White "!" over a person | Startled | players\' screenshots, not kept |\n| Small white loops by the beak | Pulling hard | `099-castle-breaking-with-two-geese.jpg` |'),
])

edit('08-what-players-liked.md', [
 ('"About 430 of 999" means: about so many of these texts speak of it', 'About 430 of 999 means: about so many of these texts speak of it'),
])

edit('09-what-players-disliked.md', [
 ('Fewer than half of the players had finished the first garden in September 2021 according to two of them (43.5%, N249, N253).',
  'Only 44.6% of Steam owners have completed the whole garden list (achievement shares, 2026-12-25); two reviewers pointed at 43.5% already in September 2021 (N249, N253).'),
 ('**In their words (translated):** one had to walk back and play the whole last part again (N803).', '**In their words:** one had to walk back and play the whole last part again (N803, translated from Chinese).'),
 ('after loading everything was gone, "felt like we were just checking boxes and not actually having an impact on the town" (N376).',
  'after loading everything was gone, "feeling like we were just checking boxes and not actually having an impact on the town" (N376).'),
 ('build a "bring me out of here" button that costs nothing.', 'build a free rescue button that brings a stuck goose or thing back.'),
 ('the calm game becomes a chase; the hint "walk slowly and it is silent" is never given.', 'the calm game becomes a chase; the game never says that walking slowly keeps the bell silent.'),
 ('**In their words:** "it was truely one of the most frus[trating]" (N294, shortened by us).', '**In their words:** "it was truely one of the most frustrating part of a game thus far" (N294).'),
 ('| End of the garden | "exactly the same in the next area" | N320 and many of point 1 |', '| End of the garden | "just different people and different things to pick up" | N320 and many of point 1 |'),
 ('| Back gardens and pub | several people, exact steps, guide needed | N235, N251-like texts on second-guessing |',
  '| Later areas | exact steps, second-guessing the makers, a guide needed | N235 and others of point 5 |'),
])

edit('03-progression-and-economy.md', [
 ('just think of interesting things you could already do in the game and just write them down" (Game Developer',
  'just to think of interesting things you could already do in the game and just write them down" (Game Developer'),
 ('every area has one "bring these things there" job (8, 6, 5 and 5 things)', 'every area has one job of bringing many things to one spot (8, 6, 5 and 5 things)'),
 ('curiosity ("how do I do that?") pulls hard enough', 'curiosity (how do I do that?) pulls hard enough'),
])

edit('04-art-and-look.md', [
 ('borrow the "door that opens from one side only" from *Dark Souls* (same talk).', 'borrow the idea of a door that opens from one side only from *Dark Souls* (same talk).'),
])
