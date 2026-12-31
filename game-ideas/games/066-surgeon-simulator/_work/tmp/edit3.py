import re
src=open('/home/claude/gmwork/games/066-surgeon-simulator/_work/tmp/edit1.py',encoding='utf-8').read()
exec(src.split("ed('00-overview.md'")[0])
ed('05-story-and-characters.md',[("Every won operation closes with \"Looks","The result card says \"Looks"),("(picture 040); the letter","(picture 040, in Russian also 042); the letter")])
ed('07-controls-and-interface.md',[(" It holds only roughly and tires the finger |"," It holds only roughly |")])
t=open(B+'_work/tags.txt',encoding='utf-8').read()
for k,m in (('P607','M'),('P316','A'),('P583','A')):
    t,n=re.subn(rf'(?m)^({k} .*)$',rf'\1 {m}',t); assert n==1
open(B+'_work/tags.txt','w',encoding='utf-8').write(t)
c=open(B+'_work/counts.md',encoding='utf-8').read()
c=c.replace("- **M** 8: P22 P43 P121 P303 P334 P345 P752 P902","- **M** 9: P22 P43 P121 P303 P334 P345 P607 P752 P902").replace("- **A** 16: P414 P495 P501 P526 P795","- **A** 18: P316 P414 P495 P501 P526 P583 P795")
open(B+'_work/counts.md','w',encoding='utf-8').write(c)
ed('12-sources.md',[
("every hit was read and 139 marks were added.","every hit was read and 139 marks were added; the first repair added three more (P316, P583, P607)."),
("| 09-16 achievements | A | 21 | 16 |","| 09-16 achievements | A | 21 | 18 |"),
("| 09-21 together | M | 6 | 8 |","| 09-21 together | M | 6 | 9 |"),
("| 08-1 humour | h |","| 09-21 music, too much or too few pieces | u, for good reviews by words | 5 | 4 (P68, P158, P453, P898) | music, soundtrack, BGM, музык, 音乐, música, müzik with annoy, loop, repeat, turn off, mute, only one |\n| 09-22 settings | by words, read | 7 | 2 | setting, options, настройк, 设置, ayar, einstellung, opciones, configura, ustawie, paramètre, opzioni; the numbers stand in 09-22 |\n| 02 the million-dollar bill | by words, read | 4 | 10 | small loan, million, 1,000,000, 100w, trump achievement, достижение с Трампом; the numbers stand in 02 |\n| 01 left or right hand | by words, read | - | - | left hand, left arm, левая рука, 左手, main gauche, mano izquierda; left: N52 P23 P31 P39 P126 P154 P156 P272 P314 P344 P394 P471 P507 P769 P909 P993 P1024; right: P102 P190 N448 |\n| 08-1 humour | h |"),
("Similar games in 10 were counted by name (word hits, each read).","Similar games in 10 were counted by name (word hits, each read). I am Bread, 26: N206 N220 N245 N249 N309 N391 N416 N519 N533 N557 N723 N828, P186 P295 P314 P345 P360 P364 P402 P441 P467 P479 P525 P596 P638 P910. Operation, 8: N14 N18 N96 N132 N358 N542 N729 P800."),
("Twelve searches on 1 January 2027. Only","Twelve searches on 1 January 2027, three more in the first repair on the same day (the last three rows). Only"),
("| Music | blackheron.bandcamp.com; lightintheattic.net; vgmdb.net (103353) | Soundtrack by Black Heron |",
 "| Music | blackheron.bandcamp.com; lightintheattic.net; vgmdb.net (103353) | Soundtrack by Black Heron |\n| iPad version | engadget.com/2014/03/12 and its page for the tag surgeon-simulator-touch; thesixthaxis.com; gamespark.jp/article/2014/05/07; pocketgamer.com; toucharcade.com/2014/05/30 | \"Surgeon Simulator Touch\" on iPad from 12 or 13 March 2014; a large update with twelve languages and the alien in May 2014 |\n| BAFTA | bafta.org (nominations 2014, category strategy and simulation); dualshockers.com | Papers, Please won that category in 2014; no title names Surgeon Simulator |\n| Achievement list | exophase.com/game/surgeon-simulator-2013-steam/achievements; cheatcc.com | A list exists; no name seen |"),
("| Names of 97 achievements | The saved Steam page shows 26 |","| Names of 97 achievements | The saved Steam page shows 26; reviews give some more names (see 02) |"),
("| Picture of the corridor,","| The end of the story and the credits | Reviews in all languages (credits, ending, титры, エンディング, 结局 and so on): only P901 names credits |\n| What the cassette \"Nigel's Research\" shows | Reviews, news; seen only as a label in picture 012 |\n| Picture of the corridor,"),
])
rows=[
("clipboard with Ambulance Mode, Bob, personal bests and red grade stamps; a note from Trisha; a pad with a player's pen drawing; cassette, clock, pills","clipboard with Ambulance Mode, Bob, personal bests and red grade stamps; a note from Trisha about liver, onions and gravy for tea; a pad with a player's pen drawing; a cassette labelled Nigel's Research, clock, pills"),
("The best known workaround: a silly tool that beats the hand","A workaround several players name (P507, P209, P453 on the stubborn left kidney): a silly tool that beats the hand"),
("The hand is caught under the bed rail and the arm bends backwards","The hand is caught under the rail of the tool table and the arm bends backwards"),
("The arm collides with the furniture and can stay stuck there","The arm collides with the furniture and can stay stuck there"),
("this is the joke behind several achievements","one achievement asks for the bowel round the neck (P293, P576)"),
("shows exactly where the tool works: the clearest aim in the whole game","shows exactly where the tool works: a clear aim without any aim point"),
("quiet","quiet"),
]
rows=[r for r in rows if r[0]!=r[1]]
rows[1]=(rows[1][0],"A workaround several players name (P507, P209, P577): a silly tool that beats the hand")
ed('images/index.md',rows)
k=open(B+'_work/keep.txt',encoding='utf-8').read()
kr=rows+[("The arm collides with the furniture: the most frequent reason for a restart after dropped tools","The arm collides with the furniture and can stay stuck there"),("After three minutes nothing has been done: a picture of how long beginners need","The open window in the cloth shows at once where the work is; the hand makes the rude gesture")]
for o,n in kr:
    if k.count(o)!=1: print('keep !!',k.count(o),o[:60])
    k=k.replace(o,n)
open(B+'_work/keep.txt','w',encoding='utf-8').write(k)
