import io, sys
base = 'D:/Omar Games/games/020-electrician-simulator/'
E = {}
def e(f, old, new):
    E.setdefault(f, []).append((old, new))

# ---------- 00 overview
e('00-overview.md', r'''| Languages | Text in 12 languages, sound in English | Steam |''',
  r'''| Languages | Text in 12 languages. Steam lists English with full audio, but no spoken line was found in the game (05, 06) | Steam |''')
e('00-overview.md', r'''High points: November 2022 with 89% (first free new content) and July 2023''',
  r'''High points: November 2022 with 89% (the first free content had come on 26 October 2022, the next came on 17 November) and July 2023''')

# ---------- 01 gameplay
f = '01-gameplay.md'
e(f, r'''One press review says goods can be ordered on the spot if the house has a computer (Gamecell); about 16 players complain that they could not buy anything on site or lost their work, so treat the press line as doubtful. Repairs on the bench keep their state and can wait.''',
  r'''**Buying on the spot works only where the house has a computer:** "If the house has a PC then you can even order them on-site." (Gamecell). A laptop sign stands on the compass line in a customer's house, as it does at home (`images/029-vampire-house-coffin-bed.jpg`, `images/012-own-home-placing-a-lamp.jpg`), and one player could not buy more cable because there was no laptop (N533, translated). In a house without one nothing can be bought, and about 16 players complain that they lost their work (09-11). Repairs on the bench keep their state and can wait.''')
e(f, r'''| Pressure | A clock runs, faster work pays more | None |''',
  r'''| Pressure | A clock runs; a time bonus for speed is unproven (section 9) | None |''')
e(f, r'''| Fuse box: one main switch and simple 16 A breakers, all marked B16 (P943).''',
  r'''| Lamps and breakers need only a cable, no wires are joined by hand: "lights and RCD's/MCB's (Breakers/Fuses) magically wire themselves, you only need to run a cable to it/from it" (N253). The socket job has the task "Connect the wires inside the electrical box" (`images/036-ghost-places-for-computers.jpg`); the lamp job only places, connects and switches on (`images/043-bedroom-with-snow-indoors.jpg`) | A lamp has terminals too | Hand wiring is for sockets and switches only; a lamp is done as soon as the cable reaches it |
| Fuse box: one main switch, which the game calls a "Residual current circuit breaker (3-phase)" (`images/017-training-fuse-box.jpg`), and simple 16 A breakers, all marked B16 (P943).''')
e(f, r'''**A fuse box:** open the door, take the front frame off, click a breaker onto the rail, connect it to the line, name it.''',
  r'''**A lamp:** there are no wires to join. Place the see-through copy where it belongs (section 7), run a cable to it from its switch (section 6), put in the bulb (see above) and switch on (N253).

**A fuse box:** open the door, take the front frame off, click a breaker onto the rail, run the cable to it (it wires itself, N253), name it.''')
e(f, r'''Players who lay cables nicely run out, cannot buy more and lose the job (N246, N344, N588).''',
  r'''Players who lay cables nicely run out and, in a house without a computer, cannot buy more and lose the job (N246, N344, N588; section 2).''')
e(f, r'''- Mails never run out and the pay cannot be bargained (N648).''',
  r'''- Mails never expire and the pay cannot be bargained (N648).''')
e(f, r'''- **Time:** a clock runs in every house job. Fast work gives a time bonus (N140), and the archive keeps your best time. Players who want peace are stressed by it (N240, N140).''',
  r'''- **Time:** a clock runs in every house job, and the archive keeps your best time. One player writes of "The time bonus" that made him rush (N140). No other review or saved page names one, and the result screen of a job done in 01:02 pays exactly its three task rows, with no bonus line (`images/034-result-screen-with-money.jpg`): **unproven**. Players who want peace are stressed by the clock all the same (N240, N140).''')
e(f, r'''at Halloween pumpkins and candles, in November football, in February hearts. The special jobs stay in the game all year.''',
  r'''The season looks came with the updates: pumpkins and candles for Halloween (Steam post, 26 October 2022), for the football update a garage turf with a ball you can kick (17 November 2022), hearts for Valentine's Day (14 February 2023). Of the football update the developer wrote: "The mission, store items, and repair table tasks stay with us permanently and are not a time-limited event." (post, 17 November 2022). Whether the garage looks come back by the calendar was not found.''')
e(f, r'''more cannot be bought there, and whoever drives home starts the job again''',
  r'''more could not be bought there (no computer in that house, guess), and whoever drives home starts the job again''')
e(f, r'''Exact time bonus per job, exact range''', r'''Whether there is a time bonus at all (only N140), exact range''')

# ---------- 02 content
f = '02-content.md'
e(f, r'''Turn on the cable detector, follow ten lines to a fuse box''', r'''Turn on the cable detector, follow nine lines to a fuse box''')
e(f, r'''## 5. House jobs that came free with the seasons (6)
''', r'''## 5. House jobs that came free with the seasons (6)

They arrive while the story still runs, not only after its end (`images/079-inbox-with-many-jobs.jpg`; N630).
''')
e(f, r'''only three in ten finish the four lessons, and fewer than one in twenty sees the end.''',
  r'''only three in ten finish the four lessons, and fewer than one in twenty has finished all jobs (4.8%). That is not the same as seeing the end: in a mail picture of 25 September 2022 the father's letter lies in the inbox while the console job is still open (steamah.com/?p=96139).''')

# ---------- 03 progression
f = '03-progression-and-economy.md'
e(f, r'''One player: "What's the experience points for? For your reputation level. What does it do? Advanced the story, more or less." (N694)''',
  r'''One player, of the reputation level: "What does it do? Advanced the story, more or less." (N694)''')
e(f, r'''- Fast work gives a time bonus (N140); its size was not found.''',
  r'''- A time bonus is **unproven**: one player writes of it (N140), no other review or page does, and the result screen of a job done in 01:02 pays exactly its three task rows (200 + 50 + 120 = 370 experience, 50 + 10 + 100 = 160 dollars) with no bonus line (`images/034-result-screen-with-money.jpg`).''')
e(f, r'''| Capacitor, small light | 5 to 7, 1 | player reviews |
| Electrical box | 5, on offer 1 | shop advert |
| Extension cord, 5 outlets | 15, on offer 4 | shop advert |
| Desk lamp | 40, on offer 8 to 16 | shop advert |
| Paper ceiling lamp | 49, on offer 5 | shop advert |
| Metal ceiling lamp | 60, on offer 6 to 24 | shop advert |
| Ceiling lamps, other | 62 to 80, on offer 8 to 18 | shop advert |
| Smart tube lamp | 16, on offer 2 | shop advert |
| Alarm clock | 80, on offer 24 | shop advert |
| Ceiling fan / table fan | 110, on offer 22 / 135, on offer 14 to 40 | shop advert |''',
  r'''| Capacitor, small light or diode | 5 to 7, 1 | P845 (capacitor), P147 (LED), P877 (diode) |
| Electrical box | 5, on offer 1 | advert, picture 079 |
| Extension cord, 5 outlets | 15, on offer 4 | advert in a mail picture of 25 Sept 2022 on steamah.com/?p=96139 |
| Desk lamp | 40, on offer 8 to 16 | adverts, picture 081 and the steamah picture |
| Paper ceiling lamp | 49, on offer 5 | advert, picture 081 |
| Metal ceiling lamp | 60, on offer 6 to 24 | adverts, picture 080 and the steamah picture |
| Ceiling lamps, other | 60 to 80, on offer 8 to 18 | adverts, pictures 080, 082 |
| Smart tube lamp | 16, on offer 2 | advert, picture 082 |
| Alarm clock | 80, on offer 24 | advert, the steamah picture |
| Ceiling fan / table fan | 110, on offer 22 / 135, on offer 14 to 40 | adverts, pictures 079, 080, 082 |''')
e(f, r'''Players finish with 3,600 to 5,300 dollars (pictures 040, 041; GameGrin: 5,000).''',
  r'''Pictures of finished games show what piles up: 5,107 dollars at the end of the first release (`images/080-archive-with-best-time.jpg`, 25 September 2022; the father's letter of the same save is in a picture on steamah.com/?p=96139) and 7,853 at the end with the free extras and the add-on (`images/082-last-mail-from-father.jpg`); with five jobs still open one player already had 7,897 (`images/081-mail-with-season-icons.jpg`). GameGrin names 5,000 for the first release.''')
e(f, r'''| Stretch | What you do | How it feels |
|---|---|---|
| 0-1 h |''', r'''**The table is a guess:** no source times the single stages. The order of the jobs comes from the mail archive (02), the feelings from my reading of the reviews; the hours are for the game with the free extras.

| Stretch (guess) | What you do | How it feels (guess) |
|---|---|---|
| 0-1 h |''')
e(f, r'''| 1-3 h | Lessons 2 and 3, sockets, vampire house, garage |''',
  r'''| 1-3 h | Lessons 2 and 3, sockets, vampire house, garage; the free seasonal jobs begin to arrive (a player met the Christmas lights within 2.7 hours, N630) |''')
e(f, r'''| 5-8 h | Talking lights, final job, seasonal jobs |''', r'''| 5-8 h | Talking lights, final job |''')
e(f, r'''At release the story took 3 to 5 hours.''',
  r'''**At release**, before the free extras, the story took 3 to 5 hours (most Steam reviews of 2022 that name a time, for example N23, N53 and N77; GameGrin: four hours).''')
e(f, r'''It paid: all costs were back eight days after release (Strefa Inwestorow).''',
  r'''Whether these cuts paid is not known: all costs were back 8 days after release (30,000 copies, 800,000 zl; Strefa Inwestorow, 29 September 2022), when only the 20% launch discount had run and no free update was out.''')
e(f, r'''size of the time bonus,''', r'''whether there is a time bonus,''')

# ---------- 04 art
e('04-art-and-look.md', r'''a battery "may cause nuclear explosion" and is "Made in Poland" (`images/060-gamepad-good-send-item.jpg`, `images/063-hair-dryer.jpg`, `images/090-tv-box-board-and-parts-list.jpg`).''',
  r'''a battery "may cause nuclear explosion" and is "Made in Poland" (`images/058-small-gamepad-board.jpg`). Other labels show in `images/060-gamepad-good-send-item.jpg` (PLAY IT!), `images/063-hair-dryer.jpg` (Dryit) and `images/090-tv-box-board-and-parts-list.jpg` (MIXXAO).''')

# ---------- 05 story
f = '05-story-and-characters.md'
e(f, r'''**After the end** the free seasonal jobs carry on two threads:''',
  r'''**The free seasonal jobs arrive in the middle of the story,** not after it: a Switch inbox of January 2024, with 22 mails in the archive, shows "New old house", "Best lighting contest (mine)" and "Queue for presents" waiting beside the still open "Plant lover" and "Electrician at the construction site" (`images/079-inbox-with-many-jobs.jpg`), and one player met the Christmas lights within 2.7 hours of play (N630). Only those who had finished before an update got its jobs after the end. They carry two threads:''')
e(f, r'''| Others | Jair Santan (cap, plants), Nuru Temitope (curly hair), Thomas Roschell (white helmet), Engel Bohn (woman in a straw hat who stumbles over the word "carbon monoxide"), Manuel Scarn, Mixxao Support | One trait each | One job each | - |''',
  r'''| Jair Santan | Man in a dark knitted cap and an orange hooded top (`images/079-inbox-with-many-jobs.jpg`) | Not found (his letter was not seen); keeps plants in a dark cellar behind a curtain | "Plant lover": hang four lamps over rows of plants | A cellar garden that players read as a drugs joke (P565) |
| Nuru Temitope | Woman with a big head of curls, hands folded under her chin (`images/080-archive-with-best-time.jpg`) | Not found (letter not seen) | "There's something still missing": lamps and a wall television for a furnished house (`images/043-bedroom-with-snow-indoors.jpg`) | Little: the job of finishing somebody's home (guess) |
| Thomas Roschell | Bearded man in a white hard hat (`images/079-inbox-with-many-jobs.jpg`) | Not found (letter not seen) | "Electrician at the construction site": about 40 sockets and switches in an empty new house | The job with the most sockets and switches; one forgotten wire means a long search (P402) |
| Engel Bohn | Woman with reddish hair in a straw hat (`images/078-bench-mail-gas-sensor.jpg`) | Friendly and worried: trips over the words "carbon monoxide", heard from friends that you are a beginner | Bench: "Sensor in my bathroom", 50 dollars | She no longer feels safe in the bath |
| Manuel Scarn | Dark-haired man in a brown jacket and tie with a laptop (`images/081-mail-with-season-icons.jpg`) | A boss who wants to watch his staff and play a trick on them | Add-on job "I want to see (and prank) them!": cameras in his office (P404) | A customer who orders a prank on his own people |
| Mixxao Support | Young woman with glasses and a telephone headset (`images/081-mail-with-season-icons.jpg`) | Not found; the name is that of a help desk, not of a person | Add-on bench repair "MX004 - Smart Camera" | A firm's help desk as a customer |
| "Ed Bread" (name from the Russian version) | Not found (no picture of his mail) | His letter about a toaster repeats a text about a vacuum cleaner (P404) | A toaster for the bench | The letter that talks about the wrong device |''')

# ---------- 06 sound
f = '06-sound-and-music.md'
e(f, r'''| Soundtrack for sale | Only for the VR version ("Electrician Simulator VR Soundtrack"): "modern, electronic-inspired ambient tracks", 0.99 USD | Steam, 2026-12-25 |''',
  r'''| Soundtrack for sale | Only for the VR version, two albums: "Electrician Simulator VR - Original Soundtrack" (13 May 2025, 1.99 USD, no description seen) and, for the VR add-on, "Electrician Simulator VR - Smart Devices Original Soundtrack" (4 September 2025, 0.99 USD), whose text speaks of "modern, electronic-inspired ambient tracks" for smart homes. The base game's store page offers none | Steam, 2026-12-25 |''')
e(f, r'''27 of 1,869 reviews speak of music and nearly all complain: it is annoying, it repeats, it "will drive you to the edge of madness" (a critical player).''',
  r'''37 of 1,869 reviews speak of music (word search in all languages): about 22 complain, 8 like it, the rest only mention it. It is annoying, it repeats, it "will drive you to the edge of madness" (N257).''')

# ---------- 07 controls
f = '07-controls-and-interface.md'
e(f, r'''| Action | PC (mouse and keys) | Xbox layout (Gamecell) | Switch* |
|---|---|---|---|
| Walk, look | WASD, mouse | Sticks | Sticks |
| Use, pick up | Left click | RT | A in close-up |
| Ring with up to four choices, among them the close-up | Hold left button about 1 to 2 seconds* | Hold RT | Hold |
| Precision mode | not found | LT | not found |
| Zoom in close-up | Mouse wheel | LT / RT | ZL / ZR |
| Leave close-up | Esc, cannot be changed* (N415, N524) | B | B |
| Tool wheel (torch, cable detector, line-up, help book, wireless view) | Tab* | X | X |
| Bag | I (N81), delete an item with Z* | Y | Y |
| Three quick slots | 1, 2, 3* | D-pad left / right | D-pad left / right |
| Drop | not found | D-pad down | D-pad down |
| Turn a thing | R and mouse* | LB / RB | not found |
| Cable at right angles | R* | not found | not found |
| Jump, crouch | not found | A, R3 | not found |
| Aim help on / off | - | Yes, can be switched | R |''',
  r'''| Action | PC (mouse and keys) | Xbox layout (Gamecell) | Switch* | PlayStation, PS4 and PS5* |
|---|---|---|---|---|
| Walk, look | WASD, mouse | Sticks | Sticks | Sticks (guess) |
| Use, pick up | Left click | RT | ZR; A in close-up (pictures 017, 025) | R2 (pictures 013, 033) |
| Ring with up to four choices, among them the close-up | Hold left button about 1 to 2 seconds* | Hold RT | Hold ZR, "Inspection mode (hold)" (picture 017) | Hold R2 (guess) |
| Precision mode | not found | LT | not found | not found |
| Zoom in close-up | Mouse wheel | LT / RT | ZL / ZR (picture 025) | not found |
| Leave close-up | Esc, cannot be changed* (N415, N524) | B | B (picture 025) | Circle (guess: "Return" on bench and tool wheel, pictures 075, 032) |
| Tool wheel (torch, cable detector, line-up, help book, wireless view) | Tab* | X | X | Square (picture 032) |
| Bag | I (N81), delete an item with Z* | Y | Y | Triangle (Knoef) |
| Three quick slots | 1, 2, 3* | D-pad left / right | D-pad left / right | D-pad left / right (pictures 012, 013) |
| Drop | not found | D-pad down | D-pad down | not found |
| Turn a thing | R and mouse* | LB / RB | not found | not found |
| Cable at right angles | R* | not found | not found | not found |
| Jump, crouch | not found | A, R3 | Jump on A (A-to-J); crouch not found | not found |
| Run | not found | not found | not found | not found |
| Aim help on / off | - | Yes, can be switched | R | R1 (picture 075) |

**Precision mode** is only a name here: Gamecell lists it on LT, and no source read says what it does (guess: a slower aim for small screws). A-to-J Connections says that you can run, dash and crouch; no source names the key for running.''')
e(f, r'''| Action | PC* | Gamepad* |
|---|---|---|
| Turn the device | Right button or wheel button held, mouse | Right stick |
| Move | WASD | Left stick |
| Zoom | Wheel | LT / RT |
| Choose one of five tools | 1 to 5 | D-pad left / right |
| Change between taking apart and putting together | Tab | Triangle on PlayStation |
| Tip | Space, or the button with the i | D-pad up |
| Test | Button at the top | R3 on PlayStation |
| Back | Esc (older versions: back arrow key) | B |''',
  r'''| Action | PC* | Gamepad* (PlayStation: picture 075; Switch: picture 063) |
|---|---|---|
| Turn the device | Right button or wheel button held, mouse | Right stick |
| Move | WASD | Left stick |
| Zoom | Wheel | LT / RT; PlayStation L2 / R2, Switch ZL / ZR |
| Choose one of five tools | 1 to 5 | D-pad left / right |
| Change between taking apart and putting together | Tab | Triangle on PlayStation, X on Switch |
| Tip | Space, or the button with the i | D-pad up |
| Show or hide the parts list | not found | L1 on PlayStation, L on Switch |
| Aim help off | - | R1 on PlayStation, R on Switch |
| Test | Button at the top | R3 on PlayStation; on Switch a round R sign, the right stick (guess) |
| Back | Esc (older versions: back arrow key) | B; circle on PlayStation |

**On the laptop** with a gamepad: PlayStation L1 / R1 choose, cross accepts, triangle opens the archive, R3 turns hints off, L2 / R2 change tabs (picture 081); Switch A accepts, X opens the archive, L mail categories, R photos, ZL / ZR change tabs (picture 079).''')
e(f, r'''Picture proof: `images/059-red-gamepad-opened.jpg` (PC bench), `images/068-soldering-side-outlines.jpg` (gamepad bench), `images/023-bathroom-switch-in-the-wall.jpg` (Switch).''',
  r'''Picture proof: `images/059-red-gamepad-opened.jpg` (PC bench), `images/068-soldering-side-outlines.jpg` (gamepad bench), `images/017-training-fuse-box.jpg`, `025-bathroom-screwing-in-a-wire.jpg`, `063-hair-dryer.jpg`, `079-inbox-with-many-jobs.jpg` (Switch), `images/013-own-home-fuse-box.jpg`, `032-tool-wheel-and-cable-lines.jpg`, `033-cabinet-to-push-aside.jpg`, `075-hand-console-closed.jpg`, `081-mail-with-season-icons.jpg` (PlayStation).''')

# ---------- 08 liked
f = '08-what-players-liked.md'
e(f, r'''about as many say it is too little (09-16). 94% of Steam players have placed at least one thing there.''',
  r'''about as many say it is too little (09-16). The achievement for placing a first item at home is held by 94.1% (Steam), but that shows no liking: it is as common as unpacking the car (94.6%) and commoner than the first lesson (85.7%), so it is probably earned in the opening (guess).''')
e(f, r'''- The dirty and dull parts of the trade are left out: no dust, no drilling, no driving, "at least here I don't have to clean up the entire place just to start working" (P853).
- One click turns the whole screw; one click buys everything the job needs.
- The garage changes with the season; free extras for almost a year.
- Text in the own language from day one: Turkish and Polish players thank for it by name; the studio answered reviews in the language of the writer (P6).
- It shows a skilled trade as something to be proud of (P567).''',
  r'''- **What exactly:** the dirty and dull parts of the trade are left out (no dust, no drilling, no driving); one click turns a whole screw and one click buys all a job needs; the garage changes with the season; free new content came from 26 October 2022 to 4 April 2023, about half a year (a developer's post of 22 November 2024 calls it "almost a year"); the text speaks the player's own language from day one, and the studio answered a review in the writer's language (P6).
- **How often:** small and scattered praise: about ten Turkish reviews thank for the Turkish text (among them P28, P80, P162, P554; word search); single ones are glad that nothing has to be cleaned (P853) or that a skilled trade is shown (P567).
- **Why:** each of these takes away a chore or a hurdle: players come to relax, not to tidy up, and they can read in their own language (P853, P162; partly my own reading, guess).
- **Voices:** "at least here I don't have to clean up the entire place just to start working" (P853). "It's fantastic to see a game promote career paths like skilled trades" (P567).
- **For a new game:** cut the chores that are not the fun, translate well from the start, and plan small free gifts for the whole first year.''')

# ---------- 09 disliked
f = '09-what-players-disliked.md'
e(f, r'''- **What exactly:** at release 30 jobs in 3 to 7 hours for 18 dollars; the story stops without warning.
- **How often:** about 125 of 882, nearly all before Endless Mode came in April 2023.''',
  r'''- **What exactly:** at release 30 jobs in 3 to 5 hours for 18 dollars (03, section 7); the story stops without warning.
- **How often:** about 125 of 882 (hand count), mostly before Endless Mode came in April 2023. It became much rarer after that but did not stop: a word search finds at least 20 plain complaints later, among them N215, N267, N303, N666, N873 and N879 (the last two from December 2026).''')
e(f, r'''- **How often:** about 16 of 882, but with strong feelings.''',
  r'''- **How often:** about 16 of 882, but with strong feelings.
- **Why:** leaving the site ends the job and the game keeps neither the built work nor the material (N246, N588), while cable is used up per straight stretch, so the suggested amount runs out for careful players (N429); more can be bought only where the house has a computer (Gamecell, N533).''')
e(f, r'''- **How often:** at least 15 critical reviews.
- **Voices:** "I play these simulator games for relaxation. The timer makes that impossible." (N240).''',
  r'''- **How often:** at least 15 critical reviews.
- **Why:** money and reputation open only goods and decoration, nothing that changes how you work: "Money is just a number and has no real value." (N694)
- **Voices:** "I play these simulator games for relaxation. The timer makes that impossible." (N240).''')
e(f, r'''- About 27 reviews on music, nearly all negative, and several on single loud sounds: "TOO LOUD, the SOLDERING IRON is TOO LOUD it breaks the calm atmosphere" (P588). See `06-sound-and-music.md`.''',
  r'''- **What exactly:** one short melody that loops through every job, and loud single sounds, above all the soldering iron.
- **How often:** 37 of 1,869 reviews mention the music (word search, all languages); about 22 complain and 8 like it. Single ones complain of loud sounds.
- **Why:** the loop is very short (about 45 seconds, N260) and there is no volume for single tools (`06-sound-and-music.md`).
- **Voices:** "TOO LOUD, the SOLDERING IRON is TOO LOUD it breaks the calm atmosphere" (P588). "The music will drive you to the edge of madness." (N257)
- **For a new game:** several calm pieces with silence between them, a separate volume for tools, and a radio that can be switched off (11, improvement 20).''')
e(f, r'''- **Voices:** ""your home" doesn't even feel like yours" (P117, 2023, shortened).''',
  r'''- **How often:** a handful: about six reviews miss a bed or bedroom (P117, P483, P590, P635, P872, N821), three miss people to meet or talk to (N648, N694, P891), one cannot go out to see his own lights (N630); a word search, so a lower limit.
- **Why:** a customer is only a photo and a letter, and the own home is a room to hang lamps in, not to live in (P117, N648; guess: a small studio saved on people and rooms).
- **Voices:** "'your home' doesn't even feel like yours." (P117, 2023). "There are no NPCs. It would be good if there were and we could interact with them." (P891, translated from Turkish)''')
e(f, r'''Players who hoped for VR in the game were asked to buy it a second time (N415, N468).''',
  r'''Players who hoped for VR in the game were asked to buy it a second time (N415, N468).
- **Why:** the lessons explain the links too thinly (P404, N386), the work moves away from the hands, and VR came as a separate purchase, not as an update (N415, N468).''')
e(f, r'''- About 15 reviews, most of them Chinese: machine-like text, "Sale" translated as "sell", so people try to sell their goods there; loudspeaker as "speaker of words". Unclear tasks become riddles. Some players also dislike pictures they take for machine-made (N563).''',
  r'''- **What exactly:** machine-like text, "Sale" translated as "sell", so people try to sell their goods there; loudspeaker as "speaker of words". Unclear tasks become riddles. Some players also dislike pictures they take for machine-made (N563).
- **How often:** about 20 reviews, most of them Chinese (19 Chinese reviews name translation, word search; not all of them complain).
- **Why:** players call it machine translation (N399, N578, N658, N752), and the task text is the only guide, so a wrong word stops a job (N693).
- **Voices:** "Much of the Chinese text is wrong, at the level of machine translation." (N658, translated). "Weird tasks plus poor machine translation often leave you stuck on house jobs." (N693, translated, shortened)''')
e(f, r'''- A small group: hot graphics card without frame limit, low frame rates in close-up or with many lamps, crashes on highest settings (N253, N361, P6). Others praise the smooth run.''',
  r'''- **What exactly:** a hot graphics card, low frame rates in close-up or with many lamps, crashes on the highest settings (N253, N361, P6). Others praise the smooth run.
- **How often:** about eight critical reviews (N32, N112, N253, N361, N552, N564, N612, N857; word search).
- **Why:** weak optimisation, players say, and many real lamps cost much computing (N253: graphics card use rises from 25-40% to 50-55% with all lamps on); one card ran at 100% until its owner set a frame limit outside the game (P941).
- **Voices:** "this game is horribly optimized" (N361). "There are some serious optimisation issues with the game." (N253)
- **For a new game:** a frame limit on from the first start, few real lights at once, tests on weak machines and in the fullest level (11, "On PC").''')
e(f, r'''31% finish the four lessons, under 5% see the end (Steam, 2026-12-25).''',
  r'''31% finish the four lessons, under 5% have finished all jobs (Steam, 2026-12-25).''')

# ---------- 10 similar
e('10-similar-games.md', r'''an old-time web browser in which you hunt for spare parts; real, well remembered devices under licence (Steam).''',
  r'''an old-time web browser in which you hunt for spare parts; devices "inspired by iconic game consoles, handhelds, phones, cameras, music players, and home appliances", with officially licensed Atari consoles as the only licence named (Steam).''')

# ---------- 11 ours
e('11-how-ours-could-be-better.md', r'''### 2. Two people, one book
One plays with the hands, the other holds Father's old wiring book on a second phone or on paper: drawings, colours, jokes in the margin. They only succeed if they talk. Works for parent and child, and without any danger or countdown.''',
  r'''### 2. Notes inside the fuse box door
Every old house carries pencil notes from those who wired it before you: a date, a little drawing, a warning, now and then a joke, some in Father's hand. They are true clues (*kitchen socket runs on the hall fuse, sorry, ran out of cable*). Before you close the door you add your own line, and chapters later the next fault in that house is solved with it, by you or by your apprentice. The town's memory of its wires grows with you. None of the games in file 10 advertises such a thing (guess).''')

# ---------- 12 sources
e('12-sources.md', r'''| https://store.steampowered.com/app/3978580/?cc=us | VR soundtrack |''',
  r'''| https://store.steampowered.com/app/3978580/?cc=us | VR Smart Devices soundtrack (4 September 2025, 0.99 USD) |
| https://store.steampowered.com/app/3639400/Electrician_Simulator_VR_Original_Soundtrack/ | VR original soundtrack (13 May 2025, 1.99 USD) |''')

# ---------- images index
f = 'images/index.md'
e(f, r'''six cardboard boxes on the bed of the pickup, the one you look at''',
  r'''five of the six cardboard boxes on the bed of the pickup (one is already carried out, the list reads 1/6), the one you look at''')
e(f, r'''behind it ten black lines with blue dashes''', r'''behind it nine black lines with blue dashes''')
e(f, r'''| Ten parallel lines make the player curious''', r'''| Nine parallel lines make the player curious''')
e(f, r'''Result screen of the first certificate:''', r'''Result screen of the first certificate ("[VR]" in the title means the goggles lesson; this is the Switch version, not the VR game):''')
e(f, r'''Result screen of certificate 4 "Installations":''', r'''Result screen of certificate 4 "Installations" ("[VR]" in the title means the goggles lesson; this is the Switch version, not the VR game):''')
e(f, r'''For study only: never use these in a game, a shop page or anything public.''',
  r'''For study only: never use these in a game, a shop page or anything public.

"[VR]" in the title or task list of a lesson means the goggles lesson inside the base game, not the separate VR version (only 096 shows that).''')

# ---------- apply
fail = 0
for f, pairs in E.items():
    p = base + f
    s = io.open(p, encoding='utf-8', newline='').read()
    crlf = '\r\n' in s
    s2 = s.replace('\r\n', '\n')
    done = 0
    for old, new in pairs:
        c = s2.count(old)
        if c != 1:
            fail += 1
            print('FAIL', f, 'count', c, '|', old[:80].replace('\n', ' / '))
            continue
        s2 = s2.replace(old, new)
        done += 1
    if crlf:
        s2 = s2.replace('\n', '\r\n')
    if '--write' in sys.argv:
        io.open(p, 'w', encoding='utf-8', newline='').write(s2)
    print(f, done, 'of', len(pairs))
print('fails', fail)
