def edit(p, pairs):
    s=open(p,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(p,a)
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s)
edit('images/index.md',[
 ('New York at animal height: a grey cat with a glowing yellow-green outline (it can be clicked); note at the right: robbed by a thief, only 16.97 dollars left',
  'London, day 1 of the mission, seen at animal height (German): a grey cat with a glowing yellow-green outline (it can be clicked); note at the right says that a thief has just robbed you and asks about hiring security; 16.97 dollars in the till'),
 ('The outline shows what can be clicked; the thief can empty a beginner\'s till on day 1',
  'The outline shows what can be clicked; the threat that the mission introduces strikes on its first day, when the till is nearly empty'),
])
edit('01-gameplay.md',[
 ("the till shows $16.97 after a theft on day 1 (`068-cat-outline-and-robbery-note.jpg`)","a note says a thief has struck on day 1 of London while the till holds $16.97 (`068-cat-outline-and-robbery-note.jpg`)"),
])
edit('05-story-and-characters.md',[
 ('Story remarks are rare: 46 positive and 12 negative reviews of 1,361 use a word for story or plot, several only as a heading in a check-list template (own word search).',
  'Story remarks are rare: about 56 of 1,361 reviews use a word for story or plot, and several of those only as a heading in a check-list template (own word search).'),
 ('Liked: "The story is funny and informative" (player); several call','Liked: "The story is funny and informative" (P892); several call'),
 ('"The whole \'It\'s a prize you won!\' storyline falls very flat" (player, 2024-07-15); "the campaign was just one long obnoxious tutorial" (player, 2024-04-29, who also found the Friends nods far too heavy).',
  '"The whole \'It\'s a prize you won!\' storyline falls very flat" (N96); "the campaign was just one long obnoxious tutorial" (N83, who also found the Friends nods far too heavy).'),
 ('A few like her: "I love the font and Kim." (player, 2024-10-07). One asked whether she is supposed to be scary; the developers said no.',
  'A few like her: "I love the font and Kim." (P707). One asked whether she is supposed to be scary (P166); the developers said no. One player with 47 helpful votes on his review disliked the content of her talk: remarks about hipsters in plaid shirts and about people who doubt self-driving cars and drone deliveries, and guests drawn as stereotypes (N146).'),
 ('and the mission asks you to hire a barista called Rachel (player review, 2024-04-29).','and the mission asks you to hire a barista called Rachel (N83).'),
 ('| Kim | Dark hair in a high bun with a fringe, large eyes, grey roll-neck, white cup in her hands; a glossy, machine-made portrait, unlike the 3D figures around her (`015`, `001-key-art-kim-golden-cafe.jpg`) |',
  '| Kim | Dark hair in a high bun with a fringe, large eyes, grey roll-neck, white cup in her hands; a glossy, machine-made portrait, unlike the 3D figures around her (`015`, `001-key-art-kim-golden-cafe.jpg`). The portrait changes between windows: smiling in `015`, stern in `018`; one player wrote that the portraits change from picture to picture (N112) |'),
 ('| The thief | A figure with a bag | Takes a piece of furniture or money and runs; hiring a guard stops it |',
  '| The thief | A figure with a bag | Takes a piece of furniture and runs; a note then suggests hiring security, and a guard lowers the risk |'),
 ('A player saw him carry off a huge sofa in a tiny bag; the developers answered that this is a simplification |',
  'A player saw him carry off a huge sofa in a tiny bag (P166); the developers answered that this is a simplification |'),
 ('One player wrote that he never got to see her play |','One player wrote that he never got to see her play (P201) |'),
 ('one player found this reference subtle enough |','one player found this reference subtle enough (N83) |'),
 ('"the star of the show is the moonwalking pigeon" (player) |','"the star of the show is the moonwalking pigeon" (P574) |'),
])
