import re
def ed(f,rows):
    s=open(f,encoding='utf-8').read()
    for a,b in rows:
        n=s.count(a)
        if n!=1: print('!!',n,f,a[:80]); continue
        s=s.replace(a,b)
    open(f,'w',encoding='utf-8',newline='\n').write(s)
ed('images/index.md',[
 ('a minotaur holding a small red farmer in his arm','a minotaur holding a small red hooded archer in his arm, a second archer with his bow at the right'),
 ('behind it a catapult glows purple before the fairy castle','behind it a catapult glows purple before the grey castle of picture 024'),
])
ed('_work/keep.txt',[
 ('a minotaur holding a small red farmer in his arm','a minotaur holding a small red hooded archer in his arm, a second archer with his bow at the right'),
 ('A blue unit peeps over a wooden shield made of house doors on the Farmer map, farmers with forks run past | Protection made from rubbish suits a poor faction and is funny','A blue unit peeps over a shield made of broken wooden doors; blue musketeers with long rifles run past, and the tower on the left belongs to the castle of picture 024 | Protection made from rubbish is funny at first sight, without a word'),
 ('dozens of knights and archers fly about in the white town','dozens of knights and shamans with antler masks fly about in the white town, and bone spikes stand in the street'),
 ('overgrown with green trees and a huge brown root |','overgrown with green trees and a huge brown root; most likely the Medieval 2 map (guess) |'),
])
ed('04-art-and-look.md',[
 ('| Farmer | hay forks, hoods, coarse cloth | `016-victory-minotaur-hug.jpg`, `013-pitchfork-shadows.jpg` |','| Farmer | pitchfork, long scythe, wheelbarrow, bale of hay (tools by the unit list in 02; only the fork is seen in a picture) | `013-pitchfork-shadows.jpg` |'),
 ('| Medieval | cross on the shield, hood, crown | `010-king-in-the-crowd.jpg` |','| Medieval | cross on the shield, crown; the archers wear hoods | `010-king-in-the-crowd.jpg`, `021-hooded-archer-close.jpg`, `016-victory-minotaur-hug.jpg` |'),
 ('| yellow lamps | `037-winter-farm-at-night.jpg` |\n','| yellow lamps | `037-winter-farm-at-night.jpg` |\n| Medieval 2 (guess) | light green grass, red-brown path | turquoise | grey stone, blue pointed roofs, brown root | `024-fairy-castle.jpg`, `058-crow-and-purple-catapult.jpg`, `047-shield-bearer-behind-boards.jpg` |\n'),
 ('in high bows;','in high arcs;'),
])
ed('00-overview.md',[('makes people laugh without a story,','makes people laugh without a told story,')])
s=open('02-content.md',encoding='utf-8').read()
i=s.find('The only hint at a place'); print(s[i:i+260])
s=s.replace(s[i:s.find('is a guess.',i)+len('is a guess.')],'The one hint at a place that was found comes from P223: "check the doors under the bridges, they are already open" (translated). Whether it means a hidden map is a guess; the review is of December 2020, before Good and Evil came (April 2021), unless its text was changed later.')
open('02-content.md','w',encoding='utf-8',newline='\n').write(s)
s=open('07-controls-and-interface.md',encoding='utf-8').read()
for k in ('In China it','On other Linux'):
    i=s.find(k); print(s[i:i+420],'\n')
s=s.replace('On other Linux computers (through Proton) N435 reports','On Linux through Proton N435 reports')
s=s.replace('N993 less than one picture a second even in the menu.','N993 less than one picture a second after about a minute, even in the menu.')
i=s.find('In China it could'); j=s.find('There 18 yuan',i)
s=s[:i]+'In China it was very likely out before the release of 7 August 2025 (guess): P705 already sends readers to the shop TapTap for it in October 2024, P707 says three days later that it is about to come out, and N781 compares it with the PC version in March 2025. '+s[j:]
open('07-controls-and-interface.md','w',encoding='utf-8',newline='\n').write(s)
ed('09-what-players-disliked.md',[
 ('**How often:** 47 of 1,000. A few of them wrote before the release about slow updates (N33, N248).','**How often:** 51 of 1,000. A few of them wrote before the release (N176 and N248 about slow updates, N33 that the makers had left the game for another one).'),
 ('| February 2020 | levels','| December 2019 | most units lost so much life that they fell after one or two hits, shooters and the soldiers\' sense became stronger, and many levels came with a tight budget and shooters all round (translated). One player\'s view; the patch notes of October to December 2019 name only small changes of life for single units | N95; news 2019-10-14, 2019-11-06, 2019-12-09 |\n| February 2020 | levels'),
 ('| April 2021 | saves deleted,','| February 2021 | the editor for own units no longer opens and the saved units are gone | N237 (17 February) |\n| April 2021 | saves deleted,'),
 ('| Faces with one eye or many','| About 600 MB of players\' maps on the disk that were never ordered and stay after the game is removed | 1 of 1,000 (N671) | load only what the player picks, and tidy up |\n| Faces with one eye or many'),
])
s=open('12-sources.md',encoding='utf-8').read()
m=re.search(r'\| Left alone, no more updates \(09-12\) \| 98 \| 47 \| ([\d, ]+) \|',s)
L=sorted(set(map(int,m[1].split(', ')))|{176,261,297,645}); print(len(m[1].split(', ')),len(L))
s=s.replace(m[0],f'| Left alone, no more updates (09-12) | 98 | {len(L)} | {", ".join(map(str,L))} |')
open('12-sources.md','w',encoding='utf-8',newline='\n').write(s)
ed('_work/notes.md',[('four places in pictures have no proven name (024, 032, 040, 041)','three places in pictures have no proven name (032, 040, 041); 024, 047 and 058 are named Medieval 2 as a guess only'),
 ("what the Twitch link does".capitalize(),"What the Twitch link does")])
