# Repair edits for game 027 (check report 027-1). Each old text must occur exactly as often as expected.
import io, os, sys
sys.stdout.reconfigure(encoding='utf-8')
BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
E = {}
def ed(f, old, new, n=1):
    E.setdefault(f, []).append((old, new, n))

# ---------------- 00
f = '00-overview.md'
ed(f, '| Achievements | 47 on Steam; 48 trophies on PS5 (PS4Blog, 2025) |',
      "| Achievements | 47 on Steam. PS5 trophies: 49 by PS4Blog's figures (a platinum, 40 bronze, 3 silver, 5 gold; 2025); a second count was not found |")
ed(f, "Nothing in this game breaks our rules. The rabbit's game with three cups",
      "Some client figures wear revealing clothes: a thin-strapped top with a leaf print and short shorts, shoulders and legs bare (`images/025-busy-reception.jpg`, `images/075-employee-carries-rabbit-box.jpg`), and a short T-shirt that leaves the stomach bare (`images/079-clients-pug-fish-box.jpg`); one man wears a sleeveless shirt. **Not for ours**; clean replacement: clients in clothes that cover stomach, shoulders and knees. Whether these figures already count is the owner's call.\n\nThe rabbit's game with three cups")
ed(f, '| Is there a story campaign? | TheXboxHub: yes; all others: tutorial, challenges, free play | no |',
      '| Is there a story campaign? | TheXboxHub and Gaming.net write of a "campaign", as do a German player of the Prologue and a Japanese player; no source tells of a story in it | no; the word means the challenges, the tutorial or the whole game (guess) |')

# ---------------- 01
f = '01-gameplay.md'
ed(f, "one player found it dear for the start (Prologue). It rings only",
      "one player found it dear for the start (Prologue), and another says that the headset line claims the call can't be taken although R answers it (French, 21 h, Jul 2024). It rings only")
ed(f, 'There is a small memo window on the PC; many still use paper or a photo of the screen, and magazines advise it.',
      'There is a small memo window on the PC (`07-controls-and-interface.md`); magazines advise a notepad (GameGrin) or a screenshot (MKAU Gaming).')
ed(f, 'whether it means "free" or "booked for this guest" is not told', 'whether it means free or booked for this guest is not told')
ed(f, '077-man-waits-room-plate.jpg', '077-employee-by-room-plate.jpg', 2)
ed(f, '- Three sizes: small, medium, big. Dogs and cats have one place per room,',
      '- Three sizes: small, medium, big. For dogs and cats the booking screen shows them as houses with one, two and three stars (`images/060-booking-list-ps5.jpg`). A Chinese player writes that rooms of cats, dogs and rabbits differ in stars by size and furnishing, and that some owners ask for certain things, which pays more (3.4 h); he may mean only size and extra services, and the screen shows no stars for rabbits.\n- Dogs and cats have one place per room,')

# ---------------- 02
f = '02-content.md'
ed(f, '| Home | room: small, medium, big | room: small, medium, big |',
      '| Home | room: small, medium, big (1, 2, 3 stars) | room: small, medium, big (1, 2, 3 stars) |')
ed(f, '077-man-waits-room-plate.jpg', '077-employee-by-room-plate.jpg')
ed(f, 'only one in ten buys land. Most people leave before the business part begins.',
      'only one in ten buys land. Only 29.1% have the tenth day (play in the sandbox counts for no achievement), so a new game should show its best things early (guess).')

# ---------------- 03
f = '03-progression-and-economy.md'
ed(f, '"the challenge is gone" (4 h)', '"the challenge is gone" (1.5 h)')
ed(f, '| Free part | Pets Hotel: Prologue, 13 hotel days |',
      '| Free part | Pets Hotel: Prologue, 14 hotel days (six of its reviews; one Polish review of the full game says 13) |')
ed(f, '| Two thirds stop between day 10 and the first land | give the first extension as a present on day 3 or 4 |',
      '| Only 10.1% ever buy land, though 29.1% reach day 10. This does not show that they stop: nobody has to buy, one player says land is sold in free play only, and the sandbox counts no achievements | make growing part of the normal path, for example a first extension as a present on day 3 or 4 (guess) |')

# ---------------- 04
f = '04-art-and-look.md'
ed(f, "`075-employee-carries-rabbit-box.jpg`). So you know them from afar.",
      "`075-employee-carries-rabbit-box.jpg`). So you know them from afar.\n- **Not for ours:** some client figures show bare skin: a thin-strapped leaf-print top with short shorts (`025-busy-reception.jpg`, `075-employee-carries-rabbit-box.jpg`) and a short T-shirt that leaves the stomach bare (`079-clients-pug-fish-box.jpg`). For ours: clothes that cover stomach, shoulders and knees.")

# ---------------- 05
f = '05-story-and-characters.md'
ed(f, 'TheXboxHub speaks of a "campaign mode"; no other source knows one. It most likely means the tutorial (guess).',
      'TheXboxHub speaks of a "campaign mode" beside the challenge and free modes, and Gaming.net of a "campaign" in which decor and toys are unlocked. A German player of the Prologue says the "Kampagne" stays locked there, and a Japanese player is playing the first campaign (translated). None of them tells of a story: the two players seem to mean the challenges, the magazines the tutorial or the game as a whole (guess).')
ed(f, '`images/079-clients-pug-fish-box.jpg`) |\n| Names |',
      '`images/079-clients-pug-fish-box.jpg`). Some women wear little: a thin-strapped top with short shorts, a top that leaves the stomach bare (**not for ours**, see `00-overview.md`) |\n| Names |')
ed(f, 'The frame "a relative hands you the keys" is enough', 'The frame of a relative who hands you the keys is enough')

# ---------------- 06
f = '06-sound-and-music.md'
ed(f, 'This file rests on 9 press reviews that mention sound,',
      'This file rests on 8 press reviews (seven say how the game sounds; PS4Blog only says that the menu cursor starts on the music player; the other two of the ten read, Gaming.net and Thumb Culture, say nothing of sound),')

# ---------------- 07
f = '07-controls-and-interface.md'
ed(f, '| W, A, S, D | walk | guess, the usual keys; running exists (a player), no jump |',
      '| W, A, S, D | walk | A and D move left and right (a Prologue player, see below); W and S are a guess, the usual keys; running exists (a player), no jump |')
ed(f, '| R | answer the phone from far away, with the headset | `images/055-masseuse-with-cat.jpg` |',
      "| R | answer the phone from far away, with the headset (one player: its line claims the call can't be taken, though R works; French, Jul 2024) | `images/056-shiba-on-massage-table.jpg` |")
ed(f, '| A, D | turn the animal while stroking | `images/044-stroking-cat-hearts.jpg` |',
      '| A, D | turn the animal while stroking | `images/078-autosave-while-stroking-pug.jpg` |')
ed(f, "Keys can't be looked up in one place in the game as far as our sources show; the bottom right corner lists the keys for the present moment. Keys can probably be changed: on a Russian player's screen the feather is hidden with a mouse button (\"Mouse3\") instead of Space (`images/085-feather-game-start-mouse-room.jpg`).",
      "Keys can be changed, at least some of them. A player of the free Prologue wrote in January 2023: \"I redid the keybindings, but even doing so I couldn't re-bind the Move Left and Move Right, those stayed on A and D\". A Russian player's screen of the full game shows the feather hidden with a mouse button (\"Mouse3\") instead of Space (`images/085-feather-game-start-mouse-room.jpg`). Whether the full game has freed A and D: not found (Steam reviews; PCGamingWiki has no page on the game). In play, the bottom right corner lists the keys for the present moment.")
ed(f, 'Below: free and total places for dogs and cats in three sizes, for rabbits, turtles and fish.',
      'Below: free and total places for dogs and cats in three sizes, shown as houses with one, two and three stars, and for rabbits, turtles and fish one house each without stars.')
ed(f, '- Settings known from sources: automatic saving every few minutes, picture quality, resolution.',
      '- Settings known from sources: key bindings (section 1), mouse sensitivity (a Prologue player turned it to zero, March 2023; a Chinese player of the full game says it goes back every new day), automatic saving every few minutes, picture quality, resolution.')
ed(f, '077-man-waits-room-plate.jpg', '077-employee-by-room-plate.jpg')
ed(f, '| Dizziness | the view swings during the bath; one Chinese player felt sick |',
      '| Dizziness | the view swings during the bath; one Chinese player felt sick. In the Prologue one felt ill from the jerky view and set the sensitivity to zero (0.4 h) |')
ed(f, 'No list, no call back. Everybody writes on paper or takes a photo.',
      'No list, no call back. There is only a small memo window on PC; magazines advise a notepad (GameGrin) or a screenshot (MKAU Gaming).')

# ---------------- 08 (quote check: not found in any source)
f = '08-what-players-liked.md'
ed(f, 'traits such as "likes being stroked on the head",', 'traits such as a liking for being stroked on the head,')

# ---------------- 09
f = '09-what-players-disliked.md'
ed(f, '| 6 | Typing in bookings that are told only once | about 15 |',
      '| 6 | Typing in bookings that are told only once | 6, but half of the press reviews |')
ed(f, '- **How often:** about 15 reviews, and half of the ten press reviews.',
      '- **How often:** six reviews complain about it, and three more say that the computer would not take a booking. It keeps sixth place because half of the ten press reviews name it too (Games Asylum, TheXboxHub, GameGrin, MKAU Gaming twice).')
ed(f, "- **Players' own cures:** pen and paper, or a photo of the screen during the call.",
      '- **Cures:** no player review names paper or a photo of the screen. The magazines advise a notepad (GameGrin) or a screenshot (MKAU Gaming); a Japanese player types the names while looking at a memo and enjoys it (10 h).')
ed(f, 'from the first month to 2026; nine of the 73 negative ones.', 'from the first month to 2026; eleven of the 73 negative ones with text.')
ed(f, '| Challenges | wrong counters; fewer pets than announced | start again |',
      "| Challenges | wrong counters; fewer pets than announced | start again |\n| Headset | its line says that the call can't be taken, although the key answers it | press R all the same (French player, Jul 2024) |")
ed(f, 'patches 1.0.1 to 1.0.5: phone logic, lost money after skipped days, spinning staff, two employees at one desk, saved room prices',
      "patches 1.0.1 to 1.0.5: phone rings only for kinds with a room, spinning staff, two employees per station, saved room prices; two money faults in the player's favour closed (wages were not taken after a skipped day, one animal could pay twice)")

# ---------------- 10 (US prices, looked up again)
f = '10-similar-games.md'
ed(f, '| 80% of 1,303 | $12.49 |', '| 80% of 1,303 | $24.99 |')
ed(f, '| 81% of 161 | $6.19 |', '| 81% of 161 | $11.99 |')
ed(f, '| 69% of 235 | $7.99 |', '| 69% of 235 | $14.99 |')
ed(f, '| 91% of 43,296 (English) | $20.99 |', '| 91% of 43,296 (English) | $44.99 |')
ed(f, '| 93% of 12,809 (English) | $24.99 |', '| 93% of 12,809 (English) | $29.99 |')
ed(f, 'It is the simplest cure for "every day is the same".', 'It is the simplest cure for days that are all the same.')

# ---------------- 11 (our own example lines lose their quotation marks)
f = '11-how-ours-could-be-better.md'
ed(f, 'one question ("Is she afraid of anything?").', 'one question (*is she afraid of anything?*).')
ed(f, "with a small picture: \"Day 2: first walk in the rain, didn't like it. Slept beside the heater.\"",
      "with a small picture: *Day 2: first walk in the rain, didn't like it. Slept beside the heater.*")
ed(f, '("ceiling: 2 fields open")', '(*ceiling: 2 fields open*)')
ed(f, '("He missed you today")', '(*He missed you today*)')

# ---------------- 12
f = '12-sources.md'
ed(f, 'all 435 player reviews: 78 negative, 357 positive, all languages, hours played, dates |',
      'all 435 player reviews of the full game: 78 negative, 357 positive, all languages, hours played, dates |\n| https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/ (the same interface, appid 2148930; read 25 December 2026) | all 367 reviews of the free Prologue: 329 positive, 38 negative: its 14 days and what it holds, early complaints, key bindings, mouse sensitivity, the dear headset |')
ed(f, '| https://steamcharts.com/app/1714250 | average and highest number of players for each month since April 2023 |',
      '| https://steamcharts.com/app/1714250 | average and highest number of players for each month since April 2023 |\n| https://playtracker.net/insight/game/105241 (read 25 December 2026) | Xbox: average and median play time; the margin of its player estimate, from which about 2,000 Xbox players were calculated |')

# ---------------- index and keep list (picture 077)
f = 'images/index.md'
ed(f, '| 077-man-waits-room-plate.jpg | character | Bruce Watson stands outside a room and lifts his arm as if he looked at a watch;',
      '| 077-employee-by-room-plate.jpg | character | Bruce Watson, an employee (full name and a thumb above him, light grey shirt; no tiredness clock in view), stands outside a room and lifts his arm as if he looked at a watch;')
ed(f, 'likes and allergies are missing on it. A simple gesture tells "I am waiting" |',
      "likes and allergies are missing on it. Staff and clients are built alike; only the sign overhead (full name and thumb, against a pet's name and a green animal) tells them apart at once |")
f = '_work/keep.txt'
ed(f, 'c086 | character | man-waits-room-plate | Bruce Watson stands outside a room',
      'c086 | character | employee-by-room-plate | Bruce Watson, an employee, stands outside a room')

# ---------------- apply
bad = 0
out = {}
for f, lst in E.items():
    p = os.path.join(BASE, f)
    raw = io.open(p, encoding='utf-8', newline='').read()
    crlf = '\r\n' in raw
    t = raw.replace('\r\n', '\n')
    for old, new, n in lst:
        c = t.count(old)
        if c != n:
            bad += 1
            print('PROBLEM', f, c, 'x (expected', n, '):', old[:100].replace('\n', ' / '))
            continue
        t = t.replace(old, new)
    out[p] = t.replace('\n', '\r\n') if crlf else t
if bad:
    print('nothing written:', bad, 'problems')
    sys.exit(1)
for p, t in out.items():
    io.open(p, 'w', encoding='utf-8', newline='').write(t)
old_pic = os.path.join(BASE, 'images', '077-man-waits-room-plate.jpg')
new_pic = os.path.join(BASE, 'images', '077-employee-by-room-plate.jpg')
if os.path.exists(old_pic) and not os.path.exists(new_pic):
    os.rename(old_pic, new_pic)
    print('picture 077 renamed')
print('done:', sum(len(v) for v in E.values()), 'edits in', len(E), 'files')
