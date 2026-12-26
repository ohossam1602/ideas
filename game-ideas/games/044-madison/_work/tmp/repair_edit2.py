# second pass after the advisor (already run once; do not run again)
B='D:/Omar Games/games/044-madison/'
def fix(f, old, new, count=1):
    p=B+f
    t=open(p,encoding='utf-8',newline='').read()
    n=t.count(old)
    assert n==count, (f, old[:60], n)
    open(p,'w',encoding='utf-8',newline='').write(t.replace(old,new))
    print('ok', f, '|', old[:50])

# 01 timeline: GamesRadar has three pulls, Knoef two
fix('01-gameplay.md', 'Then he clicks the empty place on the wall above a small table, where a picture should hang: the portrait needs a nail (GamesRadar; Knoef) |',
    'Then he clicks the empty place on the wall above a small table, where a picture should hang (GamesRadar; Knoef tries the wall before this pull) |')
fix('01-gameplay.md', '| 10 | The shape is back a third time. Under the blanket now stands a stopped grandfather clock; a nail in its face holds the hand. The player pulls it out (GamesRadar; Knoef) |',
    '| 10 | The shape is back a third time; the player uncovers it and pulls a nail out of its face (GamesRadar). Knoef names the thing, a stopped grandfather clock whose hand the nail holds, but has it already at the second pull and describes only two |')
fix('01-gameplay.md', 'Stands there when the player turns round, three times in a row; the third time it is a clock |',
    'Stands there when the player turns round, three times in a row (GamesRadar; twice in Knoef\'s steps); the last time it holds the nail, a stopped clock (Knoef) |')
fix('01-gameplay.md', 'the blanket three times (shock, shock, solution);', 'the blanket three times (shock, shock, solution; twice in Knoef\'s steps);')

# 01 physics: heard, not seen; things that move
fix('01-gameplay.md', '- **Pushing, throwing or knocking things over** as the player likes: not found in the walkthroughs, press reviews and player reviews we read. What falls or crashes does so by itself, as a fright: a tin bucket falls over (NME, quoted in Wikipedia), things drop to the floor (XboxEra).',
    '- **Pushing, throwing or knocking things over** as the player likes: not found in the walkthroughs, press reviews and player reviews we read.\n- **Things move without the player,** as a fright: "Objects can move when players are not looking directly at them" (P32); a player writing in Chinese says things nearby move at random and make sounds (P603). Falling things are among the noises that are heard: "a tin bucket falls over" (NME, quoted in Wikipedia), "items dropping to the ground" (XboxEra).')
fix('01-gameplay.md', 'Places of keys, tapes, documents (both full walkthroughs name the same ones; a note in Knoef claims that these change too: 02, section 12)',
    'Places of keys, tapes, documents (the two full walkthroughs give the same place for the heart key and for the first triangular key; a note in Knoef and one buyer say that such places change: 02, section 12)')

# 02 section 12
fix('02-content.md', '| Places of items between runs | The same in both full walkthroughs, for example the heart key in the attic and the first triangular key by the stove (GamesRadar; Knoef\'s own steps) | "location of items, and where items are found" change every playthrough (Knoef, note at the start) |',
    '| Places of items between runs | The heart key in the attic and the first triangular key by the stove lie the same in GamesRadar and in Knoef\'s own steps | "location of items, and where items are found" change every playthrough (Knoef, note at the start); a buyer writing in Chinese complains that puzzle items are randomised (P577, January 2025) |\n| Pulls of the blanket before the nail | Three (GamesRadar) | Two; the clock with the nail stands there at the second (Knoef) |')

# 12 disagreements
fix('12-sources.md', '| Places of items between runs | Change every run (Knoef\'s note) | The same in GamesRadar and in Knoef\'s own steps | Same (guess) |',
    '| Places of items between runs | Change every run (Knoef\'s note; P577 complains of randomised puzzle items) | Heart key and first triangular key in the same places in GamesRadar and in Knoef\'s steps | Same for these two (guess) |\n| Pulls of the blanket before the nail | Three (GamesRadar) | Two (Knoef) | Three |')

# 03
fix('03-progression-and-economy.md', 'about 74 positive reviews name Blue Knees, most of them warmly;', 'about 74 positive reviews name Blue Knees (a mention, not always praise);')
fix('03-progression-and-economy.md', '| Boarded opening | No | Doorknob, hammer | Hallway |', '| Boarded opening | No | Doorknob, hammer | Hallway |\n| Gift room, left of the crawlspace | Yes, locked until the pull | First pull of the blanket | Camera, oval portrait |')

# 04 PC row and 09 point 6
fix('04-art-and-look.md', 'for movement and physics even when the frame counter is higher (N150); almost 200',
    'for movement and physics even when the frame counter is higher (N150); an RTX 3080 Ti in January 2023 shows at least 113 and 150 on average and still feels like less than 60 (P122); almost 200')
fix('04-art-and-look.md', '| XboxEra; Steam news; N150; N157; P30; P315 |', '| XboxEra; Steam news; N150; N157; P30; P122; P315 |')
fix('09-what-players-disliked.md', 'frame rate stuck at about 50 (N150, N157),', 'picture locked at about 50 a second, for camera and movement even when the counter shows more (N150, N157),')

# 07 PCGamingWiki dates
fix('07-controls-and-interface.md', 'mouse sensitivity and up-and-down look can be set (PCGamingWiki).', 'mouse sensitivity and up-and-down look can be set (PCGamingWiki, entries without their own date).')
fix('07-controls-and-interface.md', 'and PCGamingWiki says "Master only" (entry without a date, so it may be older than the update of October 2026)',
    'and PCGamingWiki says "Master only" (that entry has no date; others on the page were checked on 27 October 2026, the day after the update)')
fix('06-sound-and-music.md', '(PCGamingWiki names a master volume only, without a date).', '(PCGamingWiki names a master volume only, in an entry without a date).')

# 08 point 7
fix('08-what-players-liked.md', '- **Quotes:** "Superb sound design!" (P18). "This game makes me regret having ears and eyes." (P724).',
    '- **Quotes:** "Superb sound design!" (P18). "This game makes me regret having ears and eyes." (P724). "The game excels at making silence just as terrifying as sudden scares" (P779).')
