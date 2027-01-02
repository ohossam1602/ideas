import sys,os
D=sys.argv[1]
S={}
def r(f,o,n):
    p=os.path.join(D,f); s=S.get(f) or open(p,encoding='utf-8').read()
    c=s.count(o)
    if c!=1: print('!!',c,f,o[:90]); sys.exit(1)
    S[f]=s.replace(o,n)
f='00-overview.md'
r(f,'| one extra chapter that plays earlier, in the father\'s winter house, with a furnace monster |','| one extra chapter that plays earlier, in the father\'s winter house, without Teddy and with a furnace monster; promised to the backers as a stretch goal (Steam news, 2014-10-31) |')
r(f,'| 2 November 2017 | Enhanced Edition, free','| 2014 to 2016 | small patches: 1.0.1 (31 May 2014), 1.1 (5 June 2014), 1.2.0 (23 July 2014), 1.2.1 (5 August 2014, Linux only), 1.3.1 (3 December 2014), 1.3.2 (11 February 2015), 2.0.1 (June 2016) | repairs above all. 1.1: dot can be hidden, crank and valve easier; 1.2.0: 5.1 sound, depth of field; 1.3.1: Czech and Hungarian; 1.3.2: Norwegian voices; 2.0.1: Arabic, Dutch, Brazilian Portuguese, Simplified Chinese, and the forest monster no longer falls through the ground (Steam news) |\n| 2 November 2017 | Enhanced Edition, free')
f='01-gameplay.md'
r(f,'| Gives light when hugged | everywhere |','| Gives light when hugged | everywhere in the main story; in the Prologue the child does not have him yet |')
r(f,'| Prologue | a house in snow with ground floor, upper floor and basement |','| Prologue | a house in snow with ground floor, upper floor and basement; the least linear chapter (player, 2016) |')
f='02-content.md'
r(f,'| Memories to bring back | 4 |','| Memories to bring back | 4; touching one shows the mother in white, and one hears a line of speech or voices (players, 2020 and 2025) |')
r(f,'| cold as task, furnace monster,','| cold as task, no Teddy, furnace monster,')
r(f,'so there is no friend and no hug (player, 2018).','so there is no friend, no hug and none of his light (player, 2018); what gives light instead was not found (looked in the reviews, Wikipedia and the patch notes).')
r(f,'Teddy is the guide and tells what the makers thought (two players, 2018 and 2019); boards and spoken comments add more. The boards also tell of dropped ideas: Teddy fitted with different toys that give him skills, a forest level that switches between two scenes, the drowned woman of the forest as a story of her own about another child (player, 2021), a boss made of a hill of garbage (player, 2019).','By two players\' accounts (2018, 2019) Teddy is the guide here: one follows him, and he tells what the makers thought. There are also texts to read and spoken comments of the makers (player, 2020), and ideas that were dropped (listed in section 8).')
r(f,'| Last level of drawers to climb; cut because all the pulling was frustrating | player reports on the museum, 2025 |','''| Last level of drawers to climb; cut because all the pulling was frustrating. The makers call it "a lesson in not getting too attached to the ideas we personally love" | player reports on the museum, 2025 |
| Teddy fitted with different toys, each giving him a skill | player report on the museum, 2021 (Chinese) |
| Forest level as two scenes, in two times or places, between which one switches | the same player, 2021 |
| The drowned woman of the forest as a story of her own, about another child | the same player, 2021 |
| A boss, in the player's words a "hill of garbage" | player report on the museum, 2019 |
| The swamp as a place right behind the house; there was no time for it | the same player, 2019 |''')
r(f,'turquoise with an animal face on the belly; the total was not found','turquoise with an animal face on the belly. On Xbox One there was also something "Xbox themed" (We Got This Covered, June 2016). The total was not found')
r(f,'| finish the story | - | hidden |','| finish the story | one player noted in August 2014 that 32.8 % had finished the game | hidden |')
r(f,'| Teddy | everywhere | light,','| Teddy | everywhere in the main story, not in the Prologue | light,')
f='03-progression-and-economy.md'
r(f,'A player read on Steam in August 2014 that only 32.8 % of all players had finished the game; today Steam hides that share.','The only figure found: a player noted in August 2014, ten weeks after release, that "only 32,8% of all players completed the game" (the review does not say where this was read; probably in Steam\'s achievement list, guess). Today Steam hides that share (02, section 6).')
r(f,'19 negative reviews are about this','21 negative reviews are about this')
f='05-story-and-characters.md'
r(f,'Printed writing is gibberish (players and one press review);','Printed writing is gibberish (players and one press review; a single German player of 2016 takes it for Norwegian);')
r(f,'in one scene she falls and **he hits her**.','in one scene she falls and **he hits her** (Wikipedia reads the blow as an attempt to protect the child from the drunken mother).')
r(f,'a quarrel over who keeps the child, heard in a memory (Windows Central, 2016), photos of the parents torn down the middle (player, 2018), drawings of a small figure cowering before a tall one.','a quarrel over who keeps the child, heard in a memory (Windows Central, 2016), blurred speech that sounds like a quarrel (the same), drawings of a small figure cowering before a tall one (the same), photos of the parents torn down the middle (player, 2018).')
r(f,'The five dolls of the Prologue, the rabbit among them;','The five dolls of the Prologue, who can speak, the rabbit among them;')
f='06-sound-and-music.md'
r(f,'a river, creaking doors (player, 2023) |','a river, creaking doors (player, 2023); crunching bones when the child goes into the water, as if something ate it (player, 2014) |')
r(f,'| Voices | Teddy, mother, father |','| Voices | Teddy, mother, father; the toys in the Prologue (Steam news, 2015-02-11) |')
f='07-controls-and-interface.md'
r(f,'field of view (60 to 90),','field of view (60 to 90; more only through the console, see section 1),')
r(f,'another says it changes nothing)','another says it changes nothing; the slider ends at 90, more than 90 goes only through the console, see section 1)')
r(f,'| Lean round a corner | Q left, E right | not found | - |','| Lean round a corner | Q left, E right | not found | - |\n| Developer console | **no key until one is set** ("Console: None") | - | not found |')
r(f,'A player of 2026 got his lost progress back by editing this file by hand (reachedCheckpoints, completedMainLevels, currentLevel, currentCheckpoint and others).','''A player of 2026 got the lost progress back by editing this file in a text editor: `reachedCheckpoints` shows how far one had come; `completedMainLevels`, `persistentCompletedMainLevels`, `lastCompletedMainLevel`, `currentLevel` and `currentCheckpoint` are then set to match. A second way out is the console, which unlocks chapters (section 1).''')
f='08-what-players-liked.md'
r(f,'(word search in twelve languages, each hit looked at)','(word search in fourteen languages, each hit looked at: 54 of 66 hits mean the bear; word list in 12, section 11)')
r(f,'84 positive reviews mention crawling (word count).','85 positive reviews use a word for crawling (word search, list in 12, section 11).')
r(f,'40 positive reviews mention the museum (word count)','41 positive reviews mention the museum (word search, list in 12, section 11)')
r(f,'- **What:** Prologue, new edition, languages, all free.','- **What:** Prologue, new edition, languages, all free. Two of these gifts, the Prologue and the spoken comments, were stretch goals of the Kickstarter campaign, so a promise kept rather than a pure gift (Steam news, 2014-10-31; Wikipedia).')
f='09-what-players-disliked.md'
r(f,'A brightness question at the start is not enough: this game asks it (Common Sense Media; player, 2018), and even with high gamma one player saw barely anything (2019).','A brightness question at the start is not enough: this game asks it (Common Sense Media; player, 2018), yet three players saw too little even with the setting turned up (2017, 2019, 2022), and for one the setting that looked good at the beginning later hid key items (2020).')
r(f,'19 of 901 (word search, each read). By date: 7 before 22 September 2015,','21 of 901 (word search, each read). By date: 9 before 22 September 2015,')
r(f,'Only four of the early ones surely came before it (February to June 2015: the newer DK2 did not work, the promise was still open). The other three (May 2014, January 2015)','Six of the early ones surely came before it (December 2014 to June 2015: the newer DK2 did not work); one of these already guesses that the DK2 plan was given up, and a later note in it, dated "4/5/15", calls it cancelled. The other three (May 2014, January 2015)')
f='10-similar-games.md'
r(f,'(number of reviews among 1,899): Amnesia 81, Outlast 37, Alice (games or book) 22, Slender 17, Penumbra 12, Papo & Yo 11, Layers of Fear 10,','(number of reviews among 1,899; word search with Russian and Chinese spellings, list in 12, section 11): Amnesia 85, Outlast 43, Alice (games or book) 24, Slender 18, Penumbra 14, Layers of Fear 13, Papo & Yo 11,')
f='11-how-ours-could-be-better.md'
r(f,'19 of 901 bad reviews','21 of 901 bad reviews')
r(f,'| the months they came had more and better reviews (08-15) |','| the months they came had more and better reviews; two of them had been promised to the backers (08-15) |')
r(f,'ours tests it with three pictures taken from real places of the game, and the test can be repeated in the pause menu.','ours tests it with three pictures from the darkest real places of the game, asks once more in the first dark room, and the test can be repeated in the pause menu.')
f='12-sources.md'
r(f,'funding, Kickstarter, scores |','funding, Kickstarter and three of its stretch goals (marked there as lacking a source; the Steam news confirm the extra chapter), scores |')
r(f,'Prologue release, tenth anniversary |','Prologue release (a stretch goal), toys that speak in it, chapters unlocked by console, tenth anniversary |')
r(f,'field of view, sound and input options, save file,','field of view and how the console widens it, sound and input options, save file,')
r(f,'| Xbox controls, sound, weak threat |','| Xbox controls, sound, weak threat, the quarrel over the child heard in a memory |')
S[f]=S[f].rstrip('\n')+'''

## 11. Word lists behind the word counts

Searched in the collected review texts (998 positive, 901 negative with usable text), capitals ignored; each review counts once. `_work/tmp/r2_count.py` repeats a search. Counts called "rough" or "by hand" in 08 and 09 were made while reading and have no word list.

| Count | Where used | Words or parts of words searched | Result |
|---|---|---|---|
| Hugging Teddy, positive reviews | 08-8, 11 | hug, hugs, hugged, hugging, cuddl, squeez, hold him / teddy / the bear / your; обним, обня, обнять, обій, прижать, прижим; 抱; 안아, 껴안; 抱き; sarıl; abraz, abraç; abbracc; umarm, kuschel, knuddel, drück; câlin, serrer; przytul; kram; ölel | 66 hits, 54 of them mean hugging the bear; left out: carrying or merely holding him, the mother's hug, "cuddly" as a word for the look, parts of other words |
| Crawling, positive | 08-11 | crawl, ползат, ползан, ползти, ползаю, ползает, 爬行, emekl, gatea, gatinh, engatinh, krabb, ramper, rampant, raczk, gattona | 85; a few mean something else, such as shadows that crawl |
| Museum, positive | 08-14 | museum, музе, 博物, müze, museo, museu, musée, muzeum | 41 |
| Headset, negative | 09-13, 03, 11 | VR, oculus, DK1, DK2, rift, headset, virtual, vive, виртуальн, 虚拟现实 | 48 hits, each read: 21 complain about missing or cancelled support |
| Games named, all reviews | 10 | amnesia, амнези, 失忆症; outlast, аутласт, 逃生; alice, алис (with Russian endings), 爱丽丝; slender, слендер; penumbra, пенумбр; papo; layers of fear, 层层恐惧; little nightmares, 小小梦魇; gone home; soma | as in 10; without the Russian and Chinese spellings Amnesia 81, Outlast 37, Alice 22, Slender 17, Penumbra 12, Layers of Fear 10 |
| Sound, positive | 06, 08-4 | words for sound, music or voices; the exact list was not kept | 218 hits, 45 read by chance |
'''
for f,s in S.items():
    open(os.path.join(D,f),'w',encoding='utf-8',newline='\n').write(s)
print('ok',len(S))
