def ed(p,R):
    t=open(p).read()
    for a,b in R:
        if t.count(a)!=1: print(p,t.count(a),'x',a[:70])
        t=t.replace(a,b)
    open(p,'w').write(t)
ed('07-controls-and-interface.md',[('set the chosen unit | P223, N965 |','set the chosen unit | N128 |')])
ed('05-story-and-characters.md',[
('makes smacking noises while he bites (P705) | thief of life |','makes smacking noises while he bites (P705) | quick attacker |'),
('a frozen battle in the menu','a slow-motion battle in the menu'),
('(One review tells of a hero called Lord Wonkey Eye and a plot with chapters, N497. It is a joke; nothing else supports it.)\n\n',''),
])
ed('03-progression-and-economy.md',[('P31 and P366 agree.','P31 agrees.')])
ed('06-sound-and-music.md',[('- The sound can be muted when the game is in the background only since 2019-04-18, and the ballista ignored the volume slider at first (news 2019-04-08).\n','')])
ed('10-similar-games.md',[('\nSearch results name more lists of similar games (table in 12); they were not opened.\n','')])
ed('00-overview.md',[('''- The great weakness: "gets boring" is the most frequent complaint. 191 of the 1,000 bad reviews read use words of boredom (count and words in 12).
- The second weakness is technical: battles of more than about 100 soldiers slow down even strong computers (N252, N783, N903).
''','''- The great weaknesses: it gets boring (191 of 1,000 bad reviews use such words), and more than about 100 soldiers slow down even strong computers (N252, N783, N903).
''')])
ed('04-art-and-look.md',[('- Walking like a tired drunk, knees soft, arms dangling. P35 finds an even ruder comparison.','- Walking like a drunk, knees soft, arms dangling (P750).'),
('| Marks on things | a catapult is violet all over while a crow bursts beside it (guess: hit by the crow\'s power) |','| Coloured hit | a catapult is violet all over while a crow flies beside it (guess: hit by the crow) |')])
ed('08-what-players-liked.md',[(' "Friggin Slo-Mo" (P339).','')])
ed('images/index.md',[('A hit unit changes its colour for a moment, so the player sees who was struck','Guess: a struck thing takes the colour of the attack for a moment, so the player sees who was hit')])
