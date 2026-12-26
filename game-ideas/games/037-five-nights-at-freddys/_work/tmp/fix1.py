import io, sys
sys.stdout.reconfigure(encoding="utf-8")
BASE = "D:/Omar Games/games/037-five-nights-at-freddys/"
E = []
def e(f, old, new):
    E.append((f, old, new))

f = "01-gameplay.md"
e(f, 'where the camera has no picture. That noise means "the right door is free now".', 'where the camera has no picture. While you hear them, the right door is free.')
e(f, 'A whole night is 535 seconds, or 8:55. It fits the 89 minutes that P425 needed for ten tries. The clock shows only full hours.', 'A whole night is 535 seconds, or 8:55. The phone versions may run faster: one unverified page says about 45 seconds an hour, so a night of about 4:30 (wiki-en.org). The clock shows only full hours.')
e(f, '| The wall for many: one player spent 80% of his time here (P416) |', '| A wall for some: one player spent 80% of his time here (P416) |')

f = "02-content.md"
e(f, '"HELP WANTED ... Family pizzeria looking for security guard to work the nightshift ... $120 a week"; the blurred filler columns joke too:', '"HELP WANTED ... Family pizzeria looking for security guard to work the nightshift ... $120 a week", 12 am to 6 am, with the phone number 1-888-FAZ-FAZBEAR; the blurred filler columns joke too:')
e(f, '| Four newspaper cuttings | 4B, in place of the rules poster | Tell the crime story: see `05-story-and-characters.md` |', '| Four newspaper cuttings | 4B, in place of the rules poster | Headlines on vanished children, a suspect, a sanitation threat and the closing; story in `05-story-and-characters.md` (`057-newspaper-cuttings-four.jpg`) |')
e(f, '"IT\'S ME" and Freddy\'s face with human eyes, with robot murmurs |', '"IT\'S ME" and Freddy\'s face with human eyes, with robot murmurs (`058-its-me-vision.jpg`) |')
e(f, 'now and then all spare heads backstage look at the lens (TV Tropes) |', 'now and then all spare heads backstage look at the lens (TV Tropes; `059-backstage-heads-look-at-camera.jpg`) |')

f = "04-art-and-look.md"
e(f, 'One reviewer still saw "wallpaper in a tube" (N29, our words)', 'One reviewer still saw "just a wallpaper wrapping the inside of a tube" (N29)')
e(f, 'The printed things (advert, pay check, dismissal slip) are paper in serif type and handwriting.', 'The printed things (advert, pay check, dismissal slip, newspaper cuttings in typewriter letters, `057-newspaper-cuttings-four.jpg`) are paper in serif type and handwriting; the visions flash words in large pixel letters (`058-its-me-vision.jpg`).')
e(f, '- **Taking light out of the eyes** (`048-rare-bonnie-empty-eyes.jpg`)', '- **Eyes turned on you.** In a rare backstage picture every spare head and the metal frame look into the lens (`059-backstage-heads-look-at-camera.jpg`).\n- **Taking light out of the eyes** (`048-rare-bonnie-empty-eyes.jpg`)')

f = "05-story-and-characters.md"
e(f, '''**Before the game** (from the phone calls and four rare newspaper cuttings in the east hall corner; TV Tropes, Wikipedia):
1. A man in a mascot costume lures five children into a back room. He is caught, but the bodies are never found. A date is given: 26 June.
2. The restaurant goes on. Guests complain that the robots smell and that something like blood and mucus runs from their eyes and mouths.
3. In 1987 one of the robots bites a person. "It's amazing that the human body can live without the frontal lobe, you know?" says the caller. Since then the robots may not walk about by day.
4. The health office steps in; the place will shut at the end of the year.
''', '''**Before the game** (four rare newspaper cuttings in the east hall corner, `057-newspaper-cuttings-four.jpg`, and the first phone call; GameSkinny, TV Tropes):
1. First cutting: on the night of 26 June two children are lured into a back room. Video identifies the man, who is caught the next morning; the children are never found. Police think he dressed as a company mascot.
2. Second cutting: five children are now linked to the case. The headline says the suspect was convicted; the bodies are still not found.
3. Third cutting: after reports of a foul smell and of what looked like blood and mucus around the robots' eyes and mouths, the health department threatens a shutdown. One parent calls them "reanimated carcasses".
4. Last cutting: many years after the tragedy the place announces that it will close by the year's end; no buyer was found. Its boss says: "These characters will live on."
5. From the first call: in 1987 one of the robots bit a person. "It's amazing that the human body can live without the frontal lobe, you know?" says the caller. Since then the robots may not walk about by day. The game does not say how this bite belongs to the children's case.
''')
e(f, '**What it adds up to:** the robots are most likely moved by the murdered children', '**What it adds up to** (the usual reading; the game never states it): the robots are most likely moved by the murdered children')

f = "07-controls-and-interface.md"
e(f, '"(c)2014 Scott Cawthon"', '"\u00a92014 Scott Cawthon"')
e(f, 'a scale "easy, med, hard, extreme", Ready', 'a scale "[0-2]easy [3-6]med [7-12]hard [13-20]extreme", Ready')

f = "09-what-players-disliked.md"
e(f, '''- **What exactly:** people came because of videos and expected more.
- **How often:** about 115.''', '''- **What exactly:** people came because of videos and expected more.
- **How often:** about 100.''')
e(f, 'one line from inside the world: "He came in while you looked at the kitchen."', 'one line from inside the world, such as *He came in while you looked at the kitchen.*')
e(f, 'A Chinese player finds the sting at the lit door worse than the attack itself (N976, *tr.*).', 'A Chinese player finds the very loud moment of discovering a robot more frightening than the attack itself (N976, *tr.*).')

f = "10-similar-games.md"
e(f, 'The mask turns "keep them out" into "let them in and stay calm".', 'The mask turns *keep them out* into *let them in and stay calm*.')
e(f, 'answers "too little to do" completely', 'answers point 8 of `09` completely')
e(f, 'a clear answer to "every night is the same".', 'a clear answer to point 1 of `09`.')
e(f, 'the best answer to "the cameras lose their purpose".', 'the best answer to point 7 of `09`.')
e(f, '- **Worth learning:** "one enemy, one sentence" works without cameras too.', '- **Worth learning:** *one enemy, one sentence* (`08`, point 8) works without cameras too.')

f = "11-how-ours-could-be-better.md"
e(f, 'offer "from 4 AM with the power you had" or "from the start".', 'offer *from 4 AM with the power you had* or *from the start*.')
e(f, 'in the voice of the place: "03:42. Someone used the east steps while you watched the tunnel."', 'in the voice of the place: *03:42. Someone used the east steps while you watched the tunnel.*')
e(f, 'that refer to last night ("You burned a lot of light. Was it the steps again?").', 'that refer to last night (*You burned a lot of light. Was it the steps again?*).')
e(f, '("fog, one lamp broken")', '(*fog, one lamp broken*)')
e(f, 'the logbook warns politely: "You always look left first."', 'the logbook warns politely: *You always look left first.*')

ok = True
texts = {}
for fn, old, new in E:
    t = texts.get(fn)
    if t is None:
        t = io.open(BASE + fn, encoding="utf-8", newline="").read()
    n = t.count(old)
    if n != 1:
        ok = False
        print("FAIL", fn, n, old[:90])
        texts[fn] = t
        continue
    texts[fn] = t.replace(old, new)
for fn, t in texts.items():
    io.open(BASE + fn, "w", encoding="utf-8", newline="").write(t)
print("done", len(E), "edits, all ok" if ok else "SOME FAILED")
