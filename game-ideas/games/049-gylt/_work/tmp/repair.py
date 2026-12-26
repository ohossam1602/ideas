import io, sys

EDITS = {
'00-overview.md': [
 ('GameSkinny says "about two years"', 'GameSkinny interview: "Around two years"'),
 ('| April to May 2025 | Rights are auctioned; 15,500 EUR bid for Gylt when reported | PlayStation LifeStyle 2025-04-21 |',
  '| April to May 2025 | Rights are auctioned; high bids for most of the published games, Gylt among them, stood at 10,000 to 20,000 EUR when PC Gamer reported | PC Gamer; PlayStation LifeStyle 2025-04-21 (the auction, no sum) |'),
 ('| Nintendo eShop (Europe) | 29.99 EUR | 9.89 EUR |', '| Nintendo eShop (Europe; from DeVuego, not read in the shop) | 29.99 EUR | 9.89 EUR |'),
 ('Sources: the shop pages; Destructoid and Film Stories (Stadia);', 'Sources: the shop pages (Nintendo eShop: DeVuego only, the shop page gives no price as text); Destructoid and Film Stories (Stadia);'),
],
'01-gameplay.md': [
 ('(Noisy Pixel: "death costs little")', '(Noisy Pixel: "even if you do die, you won\'t lose much of your progress")'),
 ('The controller vibrates when her health runs low (Steam review P1019),', 'The controller vibrates when her stamina runs low (Steam review P1019, which writes "histamina", most likely "estamina"; guess),'),
 ('## 12. The first 15 minutes\n', '## 12. The first 15 minutes (and on to about minute 20)\n'),
 ('Sally climbs over wrecks to Bachman School', 'Sally walks over wrecks, in places on planks (`images/014-wrecked-street-first-view-of-school.jpg`), to Bachman School'),
 ('Some parents share it with their children, handing over the controller (P107).', 'Some parents play it with their children: one writes that he played it with his 6-year-old daughter (P107).'),
],
'02-content.md': [
 ('where names or places differ, both are given.', "where names or places differ, both are given. Task texts and Sally's map notes are read off the map screens in the PowerPyx guide's pictures; not all of those screens are among the 100 kept pictures."),
 ('searches with its light. Pictures:', 'searches with its light. Finds: 1 Blood Quartz (No. 4) and none of the other kinds (the map counters show quartz 0/1 and the rest 0/0, `047`). Pictures:'),
 ('Finds outdoors in all (street and courtyard): 6 diaries, 4 Inhabitants, 1 canary, 1 picture, 3 quartz.',
  'Finds outdoors in all (street and courtyard): 6 diaries, 4 Inhabitants, 1 canary, 1 picture, 3 quartz. These take in what lies on the Gym roof (diary 19, Inhabitant 9) and in the secret station under the statue (diaries 17 and 18, Inhabitant 8): only so do the area totals add up (own reckoning).'),
],
'03-progression-and-economy.md': [
 ('stealth attack about 30 % (P22), driving machines', "stealth attack about 30 % (one player's estimate, P22; see below), driving machines"),
 ('A good idea lies unused: the quiet attack is six times dearer than the open one, which should make the player think.',
  'A good idea lies unused: the quiet attack costs more battery than the open one, which should make the player think. How much more is not sure: one player estimates about 30 % against 5 % (P22), some six times as much; P46, N3 and Indie Games Devel also say it costs more, without figures; GameSpew says it takes no charge, and Noisy Pixel calls it "extremely effective and economical".'),
 ('(P251: 100 % in 5.7 hours, second run 2 hours)', '(P251: 99 % in 5.7 hours, second run 2 hours)'),
 ('About 45 positive reviews wish for a sequel, more chapters or a hard mode (own rough count).',
  'About 25 positive reviews wish for more (a sequel, an add-on) or for a hard mode (word search, the hits read).'),
],
'05-story-and-characters.md': [
 ('the task notes read off the map screens, two guides', "the task notes read off the map screens (in PowerPyx's guide; not all of these screens are among the kept pictures), two guides"),
 ('A sign in the hidden station says:', 'A sign of the mine company TOMM in the secret room below the Arts Center lift says:'),
 ('"There she is! Emily! Can you see me? Emily! Don\'t run away, I\'m coming!"', '"There she is! ... Don\'t run away, I\'m coming!"'),
 ('"Sally, you know why you\'re here. Give Emily your ticket. Make things right."', '"Sally, you know why you\'re here. Give Emily your ticket."'),
],
'06-sound-and-music.md': [
 ("soundtrack page; search summary of the label's page", "soundtrack page; the label's page of the album (Materia Collective)"),
 ('silence is used "masterfully" (Revogamers)', 'silence is used "masterfully" (translated, Revogamers)'),
],
'07-controls-and-interface.md': [
 ('| Turn the camera round | up/down only, according to P918 |', '| Invert the camera | up/down axis only; left/right cannot be inverted (P918) |'),
],
'08-what-players-liked.md': [
 ('contain words for this subject (word search in about ten languages, so slightly too low). To name something is not yet to praise it; the tone was judged while reading.',
  'contain words for this subject. These are keyword hits from a word search in about ten languages: too low where a language or wording is missed, too high where a word has a second meaning ("jump" in "jump scare"). "N of 12 read" says how many of a dozen hits of a like word list, drawn at random, really meant the subject. To name something is not yet to praise it; the tone was judged while reading.'),
 ('story or bullying named in 514 / 35.', 'story or bullying named in 514 / 35 (11 of 12 read meant it).'),
 ('look, graphics, art or design named in 372 / 18.', 'look, graphics, art or design named in 372 / 18 (11 of 12 read).'),
 ('and the like named in 269 / 11.', 'and the like named in 269 / 11 (12 of 12 read).'),
 ('children, family or beginners named in 116 / 13 (in the negative texts as a reproach).', 'children, family or beginners named in 116 / 13 (in the negative texts as a reproach). Of 12 read, 9 meant the audience (the others a children\'s choir, "kid gloves", child psychologists), so about 90 / 10.'),
 ('named in 167 / 7.', 'named in 167 / 7 (12 of 12 read).'),
 ('words for easy or hard named in 287 / 16.', 'words for easy or hard named in 287 / 16 (9 of 12 read meant the difficulty of the game or its puzzles).'),
 ('sneaking named in 192 / 11, the torch in 72 / 5.', 'sneaking named in 192 / 11, the torch in 72 / 5 (12 of 12 read of each).'),
 ('named in 220 / 10.', 'named in 220 / 10 (12 of 12 read).'),
 ('the map in 36 / 5.', 'the map in 36 / 5 (11 of 12 read).'),
 ('"short" named in 122 / 5; about half say it as praise or without complaint (guess from reading).', '"short" named in 122 / 5. Of 12 read, 9 meant the length of the game, and 7 of those 9 say it as praise or without complaint.'),
 ('named in 97 / 7.', 'named in 97 / 7 (11 of 12 read).'),
 ('monsters named in 181 / 23;', 'monsters named in 181 / 23 (12 of 12 read);'),
 ('named in 65 / 10, mixed.', 'named in 65 / 10 (12 of 12 read), mixed.'),
 ('named in 37 / 2; Stadia in 63 / 3.', 'named in 37 / 2 (11 of 12 read speak of it); Stadia in 63 / 3 (a name, no other meaning).'),
 ('Coraline and Laika (20 / 0).', 'Coraline and Laika (20 / 0); names, keyword hits not read.'),
 ('**For a new game:** say this clearly in the shop, so that nobody expects something else.',
  '**For a new game:** say this clearly in the shop, so that nobody expects something else.\n- **Why:** no gore and no severe shocks; the gentle frame lets the audience take in a real horror that many have lived through (God is a Geek).'),
 ('**For a new game:** do not hand out the cure for the best monster right after the monster.',
  '**For a new game:** do not hand out the cure for the best monster right after the monster.\n- **Why:** the dolls look like Sally, speak in her voice (GameLuster) and move in a fidgety, unnatural way (GamingTrend).'),
 ('**For a new game:** see `06-sound-and-music.md`.',
  '**For a new game:** see `06-sound-and-music.md`.\n- **Why:** the music follows the moment and sometimes stops; the sudden silence leaves the player unsure what comes (Revogamers, translated).'),
 ('**For a new game:** stop one hour before the player is tired.',
  '**For a new game:** stop one hour before the player is tired.\n- **Why:** about seven hours with most finds is just long enough to tell a complete story (MonsterVine).'),
],
'09-what-players-disliked.md': [
 ('| No jumping over small obstacles | about 5 |', '| No jumping over small obstacles | 4 |'),
 ('words for easy or hard in 287 / 16 texts, batteries and inhalers in 41 / 2; 26 positive texts name a hard mode or difficulty choice.',
  'words for easy or hard in 287 / 16 texts (of 12 read, 9 meant the difficulty of the game or its puzzles); batteries or inhalers in 31 / 2 (all read: 15 positive and 1 negative say they lie about in plenty, 5 positive that they run short); at least 6 positive texts ask for or miss a hard mode or a difficulty choice (P9, P22, P76, P429, P1069, P1077).'),
 ('Fighting costs about 5 % of the battery, the clever stab from behind about 30 % (P22), so the game rewards the duller way.',
  "By one player's estimate (P22) burning a monster costs about 5 % of the battery and the clever stab from behind about 30 % (GameSpew says the stab is free); if he is right, the game rewards the duller way."),
 ('monsters named in 181 / 23;', 'monsters named in 181 / 23 (12 of 12 read meant them);'),
 ('endings named in 167 / 14; collecting in 97 / 7; 49 positive texts name a guide or a search on the net.',
  'endings named in 167 / 14 and collecting in 97 / 7 (of 12 read of each, 11 meant it); about 14 positive texts say they used or advise a guide, a video or a web search, 10 of them for the hidden finds or the endings (word hits read one by one).'),
 ('boring or repetitive in 26 / 14.', 'boring or repetitive in about 10 positive and all 14 negative texts that the word search found (26 / 14 hits; the other positive ones say it never got boring, or mean something else).'),
 ('film scenes or comics named in 41 / 4, most of them critical; some love them.',
  'film scenes or comics named in 41 / 4. Read: about 16 criticise the drawn scenes, about 13 praise their drawn style, the rest only mention scenes; so among those who judge, somewhat more are against.'),
 ('jumping or climbing named in 32 / 3.',
  'only 5 positive and 4 negative texts complain that she cannot jump, climb or step over things (P94, P275, P552, P1068, P1077; N2, N35, N47, N61; word hits read, most of the other "jump" hits are "jump scare").'),
 ('price or sale named in 109 / 10, short in 122 / 5.', 'price or sale named in 109 / 10 (12 of 12 read meant the price), "short" in 122 / 5 (9 of 12 meant the length of the game).'),
 ('named in 65 / 10, mixed.', 'named in 65 / 10 (12 of 12 read meant the bosses), mixed.'),
 ('no reliable count for each; 26 positive texts name difficulty choice or a hard mode.', 'no reliable count for each; at least 6 positive texts ask for or miss a difficulty choice or a hard mode (see point 1).'),
 ('often to say that there were none. Reported:', 'often to say that there were none (of 12 read, 6 report a fault and 6 say there were none). Reported:'),
 ('| Door with three locks in the gym: opening the middle one first can swallow the key | P295 |',
  '| Door with three padlocks to the gym basement: open the middle one first, or the game can bug, the only key is gone and you cannot go on | P295 |'),
 ('| Good ending does not start although all are freed | P170, P621 |',
  '| Good ending cannot be reached: a bug locks it (P170); after another ending was chosen first, even 100 % no longer gives it in that save (P621) | P170, P621 |'),
 ('Eight of the 69 writers took their money back.', 'Nine of the 69 writers took their money back (8 of the 64 with text).'),
 ('gave up after an hour). Also N22, N49. The lamp that kills comes too late for them.',
  'gave up after an hour). The lamp that kills comes too late for such players. Two who played longer name the same trouble: N22 (14.1 hours) and N49 (4.5 hours, quit after about a third).'),
 ('**For a new game:** depth in one mechanic instead of six simple ones.',
  '**For a new game:** depth in one mechanic instead of six simple ones.\n- **Why:** once monsters are easy to dispatch and dying costs little, no tension is left (Noisy Pixel); the monsters turn into nuisances, and no further building, boss or multi-use tool follows (VGChartz).'),
 ('**For a new game:** test bosses with people who are not told anything.',
  '**For a new game:** test bosses with people who are not told anything.\n- **Why:** the fights are simple, with weak points in plain view (WayTooManyGames); SideQuesting found them neither exciting nor difficult.'),
 ('"anticlimactic way to end" (Tom\'s Guide). See point 14.',
  '"anticlimactic way to end" (Tom\'s Guide). See point 14.\n- **Why:** weak monster AI and plentiful supplies could not make a hard end, so the tools are taken away (GamingBolt\'s reading); that leaves the player few choices (Tom\'s Guide).'),
 ('**For a new game:** two layers: simple on the main way, hard ones for extras.',
  '**For a new game:** two layers: simple on the main way, hard ones for extras.\n- **Why:** the way is largely linear, so the answer is always in the room at hand (GamingBolt).'),
 ('**For a new game:** one idea nobody has seen early in the game, and one drawing style from start to end.',
  '**For a new game:** one idea nobody has seen early in the game, and one drawing style from start to end.\n- **Why:** the play is built from parts known from older games (Games Asylum, Film Stories), and the comic scenes do not match the art of the game itself (Game Rant).\n\n### 23. Shadows too harsh\nNoisy Pixel: "the shadows often feel too harsh and all-consuming", and "the flashlight doesn\'t help you enough in this regard". Of the saved press reviews only this one was found to complain of it (word search), and a search of the player texts for "too dark", "hard to see" and like words in several languages found no such complaint. **For a new game:** keep the dark for mood, but the way, the enemy and the thing to use must stay readable.\n- **Why:** darkness is a tool of horror, but here the critic found it "difficult to see for the sake of it" (Noisy Pixel).'),
],
'11-how-ours-could-be-better.md': [
 ('In Gylt the clever way costs six times as much as the loud one.',
  "In Gylt the clever way costs more battery than the loud one: by one player's estimate some six times as much (P22: about 30 % against 5 %), though GameSpew says the stealth attack takes no charge and Noisy Pixel calls it economical."),
 ('**Answers 09-22; keeps 08-2.**', '**Answers 09-23; keeps 08-2.**'),
],
'12-sources.md': [
 ('| https://store.steampowered.com/app/2484210/ | soundtrack: 20 tracks with lengths, orchestra, singer, mixing |',
  '| https://store.steampowered.com/app/2484210/ | soundtrack: 20 tracks with lengths, orchestra, singer, mixing |\n| https://www.materiacollective.com/music/gylt-original-game-soundtrack | the label\'s page of the album: 20 tracks, 48 minutes, first out 26 November 2019 |'),
],
}

bad = []
new_texts = {}
for name, edits in EDITS.items():
    with io.open(name, encoding='utf-8', newline='') as f:
        text = f.read()
    for old, new in edits:
        n = text.count(old)
        if n != 1:
            bad.append('%s: %d times: %s' % (name, n, old[:90]))
            continue
        text = text.replace(old, new)
    new_texts[name] = text

if bad:
    print('NOTHING WRITTEN')
    print('\n'.join(bad))
    sys.exit(1)

for name, text in new_texts.items():
    with io.open(name, 'w', encoding='utf-8', newline='') as f:
        f.write(text)
    print('written', name, len(EDITS[name]))
