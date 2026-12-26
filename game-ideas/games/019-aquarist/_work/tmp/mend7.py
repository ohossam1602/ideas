import io
base='D:/Omar Games/games/019-aquarist/'
def mend(f,pairs):
    p=base+f; s=io.open(p,encoding='utf-8').read()
    for old,new in pairs:
        c=s.count(old)
        assert c==1,(f,c,old[:80])
        s=s.replace(old,new)
    io.open(p,'w',encoding='utf-8',newline='\n').write(s)
NEW700='"I have almost 700k by now, what am I supposed to do with it?"'
mend('00-overview.md',[
 ('| Kind of game | Job and shop simulator','| Platforms | PC with Windows (Steam; "Verified" on Steam Deck), Nintendo Switch, Xbox One and Series X and S, PlayStation 4 (runs on 5); a separate VR version. A gog.com page turned up in a search and was not opened | Steam; Nintendo, Xbox and PlayStation stores |\n| Kind of game | Job and shop simulator'),
 ('own count over all 1,179 Steam reviews','own count over the 1,174 reviews collected'),
 ('978 good, 201 bad (83%). All were read for this manual','978 good, 201 bad (83%). We hold 1,174 of them; the 1,037 with a real text (844 good, 193 bad) were read, the rest are a word, a number or a sign')])
mend('08-what-players-liked.md',[
 ('All Steam reviews that could be read were read: 978 good and 201 bad, 1,174 of them with text (Steam, 2026-12-25). "How often" is','Steam shows 978 good and 201 bad reviews (2026-12-25). We hold 1,174 of them; the 1,037 with a real text (844 good, 193 bad) were read. *How often* is')])
mend('09-what-players-disliked.md',[
 ('All 201 bad and 978 good Steam reviews were read (2026-12-25). "How often" is','Steam shows 201 bad and 978 good reviews (2026-12-25); those with a real text were read (193 bad, 844 good). *How often* is'),
 ('"I now have almost 700k, what shall I do with it?" (N118, translated)',NEW700+' (N118, translated)')])
mend('03-progression-and-economy.md',[
 ('"I have almost 700k now, what should I do with it?" (N118, translated from German)',NEW700+' (N118, translated from German)'),
 ('The tick "sell only fish" ends that','A tick that limits the sale to fish ends that')])
mend('01-gameplay.md',[
 ('Two ticks per tank: "for sale" and "sell only fish".','Two ticks per tank: one puts it up for sale, one limits the sale to its fish (P340).'),
 ('**Algae** grow on every pane','**Plants are alive.** Each kind has its own temperature range (the shop can filter plants by it since March 2026; three ranges were changed in August 2026). Plants grow (a fault that let them grow through the glass was mended in March 2024) and they can die (Arctic plants died in ordinary tanks until a repair in December 2025). Light or fertiliser as a need: not found.\n\n**Algae** grow on every pane')])
mend('02-content.md',[
 ('| Plants | Hygrophila polysperma','| Plants | each with its own temperature range; they grow and can die. Hygrophila polysperma')])
mend('05-story-and-characters.md',[('promises a "special guest" whom','promises a special "guest" whom')])
mend('06-sound-and-music.md',[('P30, P59, GameGrin, Metacritic extract of Tech-Gaming','P30, P59, GameGrin, Tech-Gaming')])
mend('07-controls-and-interface.md',[
 ('| LT up, LB keep height | |','| not found | not found |\n| Weightless in the space station | not found | left stick moves, LT up, LB keeps height (`067`) | not found |'),
 ('| Torch | F | right stick | right stick |','| Torch | F (`027`) | not proven | not proven |'),
 ('pad on or off, sprint switch, depth key. In Designer mode: "realistic" on or off.','pad on or off, sprint switch, depth key. In Designer mode: "realistic" on or off. Steam lists these marks for the game: Camera Comfort, Custom Volume Controls, Playable without Timed Input (store page).')])
mend('10-similar-games.md',[
 ('"Better" and "worse" always mean: compared with Aquarist.','*Better* and *worse* always mean: compared with Aquarist. They rest mostly on each game\'s store page, its review figures and what players of Aquarist said; only Megaquarium was also checked against a press test. Judging lines are our reading, not proof.'),
 ('tanks are blocks from a list, less beauty of your own; few people feel "I am there", though the view can go down to eye level.','tanks are blocks from a list, so there is less beauty of your own making; you watch from above, not from inside the room, though the view can go down to eye level.'),
 ('- **Better:** plays with one thumb, grows fast without effort, a new friend appears every day (store text).','- **Better:** needs only taps or waiting, grows by itself, new animals appear every day (store text).'),
 ('- **Worse:** nothing to care for or to build; adverts.','- **Worse:** the store page names no care and no building; it shows adverts and sells inside the game.'),
 ('- **Not for ours:** surprise rewards in "Mystery Chests" and "Mysterious Eggs" are paid or free random boxes. Clean replacement','- **Not for ours:** surprise rewards such as *Mystery Chests* and *Mysterious Eggs* are chance boxes (the page does not say whether money buys them). Clean replacement')])
mend('11-how-ours-could-be-better.md',[
 ('"09-3" means point 3 in `09-what-players-disliked.md`, "08-1" point 1 in `08-what-players-liked.md`.','`09-3` means point 3 in `09-what-players-disliked.md`, `08-1` point 1 in `08-what-players-liked.md`.'),
 ('with an "all stay alive" switch','with a switch *all stay alive*'),
 ('Who likes haste chooses "busy day" and gets','Who likes haste chooses a *busy day* and gets'),
 ('somebody has a problem, and you answer "show me" or "I know this".','somebody has a problem, and you answer *show me* or *I know this*.'),
 ('Customers admire the show tank and order "one like this".','Customers admire the show tank and order *one like this*.'),
 ('In the "true to life" mode an animal can die of age','In the *true to life* mode an animal can die of age'),
 ('Answers 09, "What people miss". *Would it be happy in tank 2?*','Answers 08-7, 09-11 and 09, *What people miss*. *Would it be happy in tank 2?*'),
 ('Answers 08-13 and 09, "What people miss". A second player','Answers 08-13 and 09, *What people miss*. A second player')])
mend('12-sources.md',[
 ('all 1,179 reviews with votes, hours, language and developer answers','the Steam reviews (1,174 held of the 1,179 Steam counts; 1,037 with a real text) with votes, hours, language and developer answers'),
 ('"N12" or "P345" = bad or good Steam review','`N12` or `P345` = bad or good Steam review'),
 ('"own count" = counted by us','`own count` = counted by us'),
 ('| https://aywren.com/2025/11/11/backlog-blogging-aquarist |','| https://80.lv/articles/dive-into-a-wonderful-underwater-world-in-this-sandbox-sim-game | 2026-12-25 | short news of 1 April 2024; nothing new used |\n| https://aywren.com/2025/11/11/backlog-blogging-aquarist |'),
 ('| https://games-stats.com/steam/game/aquarium-designer/ | missing | nothing: found under another address |','| https://games-stats.com/steam/game/aquarium-designer/ | missing | nothing: found under another address |\n| https://steamcommunity.com/app/1430760/discussions/ | paused (queue of the site), not read | what players report on the forum |\n| https://www.mobygames.com/company/28324/freemind-sa/ | refused | the maker\'s credits: names of artists or composer |\n| https://www.gog.com/en/game/aquarist | not opened (GOG refuses programs) | whether and since when it is sold on GOG |'),
 ('| Names of artists, composer, voices | store pages, news, press; no picture of the credits was found |','| Names of artists, composer, voices | store pages, news, press; no picture of the credits was found; MobyGames refuses our tool; one search found no credits page |'),
 ('| Price of the museum, formulas for income, growth and mood | guides, reviews, developer answers |','| Price of the museum, formulas for income, growth and mood | guides, reviews, developer answers; one search on the museum price gave nothing |'),
 ('| Complete list of keys on PC and pads | pictures, patch notes, guides; no manual found |','| Complete list of keys on PC and pads | pictures, patch notes, guides; no manual found; one search gave nothing |')])
p=base+'12-sources.md'; s=io.open(p,encoding='utf-8').read()
i=s.index('**Search engine:**')
s=s[:i]+'**Searches:** three searches made at the end of the work (credits and composer, price of the museum, list of keys) gave no answer to these questions. Earlier searches on the same day looked for the Kickstarter sum, the team, interviews and sales; those questions stayed open. For part of the work the search budget shared by all teams was used up. A few tests in small magazines may exist that we have not seen.\n'
io.open(p,'w',encoding='utf-8',newline='\n').write(s)
print('ok')
