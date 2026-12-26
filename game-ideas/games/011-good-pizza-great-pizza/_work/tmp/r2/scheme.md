# Coding scheme for the recount (2026-12-26)

Every review of `_work/reviews/raw.jsonl` was read in its full text and given codes. `c` = complaint, `p` = praise; both kinds can stand on any review (a positive review can carry `c` codes and the other way round). One review can carry several codes; each code counts once per review. A code is given only when the review says it itself, not when it can be guessed.

Reviews without a number in raw.jsonl (only a word or a sign) got one here, in the order of the file: M1 to M42 negative, M43 to M79 positive.
Portions as read: `p/neg-NN.txt`, `p/pos-NN.txt` (full text, only line breaks replaced by " / " and very long runs of one sign cut).

## Complaints (file 09)
- c1 sold to again: in-app purchases, paid packs/DLC, paid pass, gems for money, shop pop-ups or adverts inside the bought game.
- c2a the same game as on the phone: free there, nothing added here, play it there instead.
- c2b the PC version is said to be slower, dearer, harder or poorer than the phone version (balance, helpers for 500 dollars, fewer gems, missing content).
- (c2 = c2a or c2b)
- f2 the opposite: PC said to be faster, richer or easier than the phone (not a complaint; counted for the conflict).
- c3 money comes too slowly / upgrades, toppings, decoration too dear / grind.
- c4 too many clicks, hands or wrists or fingers hurt, laborious handwork, no quick placing.
- c5 repetitive, monotonous, gets boring, no variety.
- c6 orders unclear or contradictory, guests complain or want money back without a fair or explained reason.
- c7 stressful, hectic, patience meter too quick, not relaxing.
- c8c crash, freeze, does not start, black screen that stops play. c8o other faults (graphics, buttons, quests stuck, input).
- c9l progress lost or reset, cannot get back into the account. c9s no sync or transfer between devices, no second save, no Steam Cloud.
- c10 achievements (cannot be had, do not unlock, changed, too many, asking years).
- c11g real-time waiting (garden plants, one visit per day). c11e events or passes: end dates, too many, fear of missing. c11h event stages without helpers or too hard.
- c12 chapter 5 long, unclear, tedious.
- c13p a phone game put on the PC without fitting it (controls, menus, gems and timers, feel of a phone game). c13w window, resolution, full screen, stretched picture. c13m view moves by itself, panning, things land in the bin.
- c14 what you buy has no effect, nobody sits down, decoration useless, machines earn nothing.
- c15 translation bad or orders broken by translation. c15x own language missing.
- c16 no help for people who need it: no slower time, easier mode, clear orders, larger text, colour help, one-button play.
- c17 start too slow or too long, tutorial or introduction annoying or useless.
- c18 too little to do: shallow, too simple, ends soon, nothing left late in the game.
- c19 sound, music or voices annoying.
- c20 look disliked.
- c21 handling imprecise or awkward: spreading, sauce, cutting, placing, stretching, scroll. (not the count of clicks)
- c22 studio's conduct: no answer, ignores faults, greed as such, promises, deletes posts.
- c23 needs internet, log-in or account, collects data, asks for permission.
- c24 price too high for what it is, without naming the phone version.
- c25 content rejected: politics, religion, sexuality, homeless guests, drug or occult hints, violence, jokes.
- c26 bad luck and running costs: break-ins, broken oven or lock, rent, dearer goods, theft.
- c27 story or characters disliked, lines repeat.
- c28 too hard, or cannot go on.
- c29 updates made it worse, it used to be better.
- c30 a mistake or a missed chance cannot be made good (no undo, pizza not to be taken back, chapter or prize missed for ever).
- c31 menus and comfort: order slip not visible, no volume control, cannot leave when wanted, clumsy lists.
- c0 only "bad", no reason, joke, or nothing that can be used.

## Praise (file 08)
- p1 calm, relaxing, cosy, good for the head.
- p2 look, drawings, colours.
- p3 people, characters, story.
- p4 feeding the poor, being kind.
- p5 orders as riddles, word games, humour.
- p6 the handwork feels good (spreading, laying, cutting, satisfying). p6s sound or music praised.
- p7 one more day, addictive, cannot stop, long evenings.
- p8 growth: helpers, upgrades, saving up, getting better.
- p9 decorating the shop.
- p10 updates, events, new chapters.
- p11 bought once, no adverts, compared well with the phone version; p11b knew the phone version and bought it on PC because of it.
- p12 names a food or service job of their own (or finds the guests true to such a job).
- p13 people of all kinds.
- p14 childhood, Papa's games, flash games, nostalgia.
- p15 makes hungry.
- p16 simple, easy to learn, simple controls.
- p17 good value, cheap, worth it.
- p18 played with or by the family, children, a partner; for all ages.
- p19 a good challenge, one has to think.
- p20 much to do, long.
- p21 praise of the studio.
- p22 handling said to be better on PC than on the phone.
- p0 only "good", "fun", a joke, or nothing that can be used.

## Added while reading the positive reviews
- p11b knew the phone version and bought (or liked) the PC version because of it. Counted apart from p11.
- p12 = the reviewer names a food, shop or service job of their own; p12b = finds guests or work true to life, without naming a job of their own.
- j6 = the review only jokes or groans about the guests' orders, without a clear praise or complaint (many short Korean and Turkish ones). Not added to c6 or p5; named apart.
- w1 wish to play together (co-op).
- f2 also counts in positive reviews.
- p11b widened: the reviewer says they played it on the phone before (or still do) and plays the PC version too, whatever the reason.

## Put right after the third check
- c31 also holds: settings that are forgotten at every start, the closed kitchen, pop-up windows in the way.
- 26 single codes corrected (checks/011-3.md).
