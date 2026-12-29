def ed(f,pairs):
    t=open(f,encoding='utf-8').read()
    for a,b in pairs:
        assert t.count(a)==1,(f,t.count(a),a[:80]); t=t.replace(a,b)
    open(f,'w',encoding='utf-8').write(t)
ed('12-sources.md',[('https://steamcommunity.com/stats/815370/achievements','https://steamcommunity.com/achievements/815370')])
ed('02-content.md',[
('| Drug lab of a cartel | 50W 27S | microwave','| Drug lab of a cartel (`020-drug-lab-under-tin-roof.jpg`) | 50W 27S | microwave'),
('| Refugee camp on Anaconda Island | 35W 26S |','| Refugee camp on Anaconda Island (`056-camp-with-giant-snake.jpg`, guess) | 35W 26S |'),
('| Airport | 29W 22S |','| Airport (`048-airport-radio-room.jpg`) | 29W 22S |'),
('| Medical camp (WHA) | 26W 34S |','| Medical camp (WHA; `075-overgrown-tents-in-the-rain.jpg`) | 26W 34S |'),
('| Great village | 32W 35S |','| Great village (`054-great-village-by-day.jpg`) | 32W 35S |'),
('Map from the top room of the steamboat (36W 42S).','Map from the top room of the steamboat (36W 42S; `053-steamboat-in-the-forest.jpg`).'),
])
ed('01-gameplay.md',[
('Then the player opens the body view, turns each limb, and lays the remedy on the spot.','Then the player opens the body view, turns each limb, and lays the remedy on the spot (`023-arm-with-deep-cut.jpg`).'),
('- **Kinds of house.** Ready small shelters;','- **Kinds of house** (`007-floating-house-on-lake.jpg`, `009-large-camp-bamboo-wood-and-mud.jpg`, `010-tree-house-against-blue-sky.jpg`). Ready small shelters;'),
('- Clear a Waraha village, build the **Eternal Flame**, a totem of skulls with a fire bowl.','- Clear a Waraha village, build the **Eternal Flame**, a totem of skulls with a fire bowl (`002-ritual-of-flame-night-warriors.jpg`).'),
('**Stable** (since 1 August 2022).','**Stable** (since 1 August 2022; `001-pen-with-armadillo-and-anteaters.jpg`).'),
('- Text chat, name and health above the head,','- Text chat, name and health above the head (`029-co-op-friend-in-the-tin-hut.jpg`),'),
])
ed('04-art-and-look.md',[
('Use the finished level a second time in false colours for dreams or memories. Four of our strongest pictures were made so.','Use the finished level a second time in false colours for dreams or memories: nearly free, and it makes the strongest pictures of the game (our view).'),
('The fishers and hunters differ by masks and ornament (`012-warrior-with-lizard-mask.jpg`).','The three peoples of Spirits differ by masks and ornament (guess from `012-warrior-with-lizard-mask.jpg` and the elders).'),
])
ed('08-what-players-liked.md',[
('come up in few papers. Nobody in the press writes about playing together but Bonus Stage ("The multiplayer was brilliant."), since most tests are older than April 2020.','come up in few of these papers, as far as they came back to us. Only Bonus Stage praises playing together ("The multiplayer was brilliant."); half of the tests are older than April 2020, when it came.'),
])
