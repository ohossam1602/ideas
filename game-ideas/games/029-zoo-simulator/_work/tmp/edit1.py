import io,sys
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
base='D:/Omar Games/games/029-zoo-simulator/'
E=[]
def r(f,old,new): E.append((f,old,new))

# 00
r('00-overview.md','| Metacritic, OpenCritic | no score found |',
  '| Metacritic, OpenCritic | Metacritic: no critic review and only one user score (8 of 10, September 2024), too few for an average; nothing found on OpenCritic |')
r('00-overview.md','| Followers | about 3,860 | both |\n',
  '| Followers | about 3,860 | both |\n| Owners on Steam | between 0 and 20,000 (the lowest band of that service, so it says little) | steamspy.com, 2026-12-25 |\n')

# 01
r('01-gameplay.md','| Thirst | water in the basin | drops |','| Thirst | water in the basin | a water drop (guess: the sign used on the pages) |')
r('01-gameplay.md','Together they make **Happiness** in percent. Around it stand wishes for water, food type and temperature. Happiness feeds the rating of the enclosure.',
  'Together they make **Happiness** in percent. The card of an animal shows each need as a bar with a percentage (green good, orange middling), and below them the wishes (litres of water, kind of food, best temperature) and three traits (`045-animal-card-of-a-rhino.jpg`, `046-animal-card-of-an-elephant.jpg`). Happiness feeds the rating of the enclosure.')
r('01-gameplay.md','- They can be sprayed with the washer. They do not complain (not mentioned anywhere).',
  '- They can be sprayed with the washer; no source says how they react.')

# 02
r('02-content.md','Categories: Food and Water, Shelter, Enclosure decorations, Toys.',
  'Categories as on the screen in `039-decoration-mode-with-hay.jpg`: Food and Water, Beds and Shelters, Enclosure Enrichments, Toys, All. The diary text of 24 October 2023 calls the second and third "Shelter" and "Enclosure decorations".')
r('02-content.md','| Tiger | `057`, `058` | eats from the fish plate |','| Tiger | `057`, `058` | eats from a round feeding plate; asks for a "medium" pen (forum) |')

# 03
r('03-progression-and-economy.md','One player saw 90% of his animals with red sleep bars and never found the "favourite place to sleep".',
  'One player saw 90% of his animals with red sleep bars and never found out what the hint "Free favorite place to sleep" asked for.')
r('03-progression-and-economy.md','| German player | "from the middle of the game", which is after two hours, only earning and small repairs; everything reached after four hours |',
  '| German player (got it free) | "from the middle of the game" (translated), which is after two hours, only earning and small repairs; everything reached after four hours |')
r('03-progression-and-economy.md','"Simulator of running in a circle", as one Russian review is titled in its first line.',
  '"Simulator of running in a circle" (translated), as one Russian review begins.')

# 04
r('04-art-and-look.md','| People | true to life, low detail, one walk for all | `008-visitors-at-the-map-board.jpg` |',
  '| People | true to life, low detail, plain clothes | `008-visitors-at-the-map-board.jpg`, `085-visitors-on-the-deck.jpg` |')
r('04-art-and-look.md','But the pens are so wide that small animals vanish (`006-sunny-savannah-at-eye-level.jpg`, `014-gazelle-in-the-rocky-enclosure.jpg`).',
  'But the pens are so wide that even a big animal looks small from across the pen (`006-sunny-savannah-at-eye-level.jpg`) and a small one nearly vanishes (`014-gazelle-in-the-rocky-enclosure.jpg`).')
r('04-art-and-look.md','- Guests glide past stands with a food cloud over the head instead of eating (`084-guest-wants-food.jpg`).',
  '- A guest at a stand gets a food cloud over the head (`084-guest-wants-food.jpg`); players say guests glide past without eating.')
r('04-art-and-look.md','Store pictures such as `005` show the older, richer look, so buyers see something else than they get.',
  'Store pictures such as `005` still show the richer look (guess: taken from an older build), so a buyer may expect more than he gets.')

# 05
r('05-story-and-characters.md','Several players tell their own small comedies: two red pandas eat "like a team of builders", hyenas laugh at you while you weld. The game gives the stage; the players bring the jokes.',
  'Players tell their own small comedies: one Russian writes that two red pandas eat "like a crew of builders" (translated) and that the hyenas laugh at him. The game gives the stage; the players bring the jokes.')
r('05-story-and-characters.md','once the card game Solitaire.','once the card game Solitaire (both seen in players\' pictures).')

# 06
r('06-sound-and-music.md','| "the chill music fits the relaxed mood perfectly" (French, got it free) | same |',
  '| "the chill music fits the relaxed mood perfectly" (translated) (French, got it free) | same |')
r('06-sound-and-music.md','| "pretty good, but I think there is not much choice of music" (Portuguese, got it free) | few pieces that repeat |',
  '| "pretty good, but I think there is not much choice of music" (translated) (Portuguese, got it free) | few pieces that repeat |')
r('06-sound-and-music.md','| "weak, in fact there is none here (...) something relaxing in the background is missing" (Russian, got it free) |',
  '| "weak, in fact there is none here (...) something relaxing in the background is missing" (translated) (Russian, got it free) |')

# 07
r('07-controls-and-interface.md','| Previous and next object in Building Mode | Q and E, buy with the left mouse button | `078-building-mode-hot-dog-stand.jpg` |',
  '| Previous and next object in Building Mode | Q and E, buy with the left mouse button | `081-rhino-shaped-bench.jpg`, `083-trash-bin-choice.jpg` |\n| Choosing in Decoration Mode | mouse wheel: category; left and right mouse button: previous and next object; E: take it | `039-decoration-mode-with-hay.jpg` |')
r('07-controls-and-interface.md','In Building Mode the left mouse button *buys*; in Decoration Mode it *turns*, and E buys. Q is "previous object" in one place and "show dirt" in another.',
  'In Building Mode the left mouse button *buys*; in Decoration Mode it leafs and *turns*, and E buys. Q is "previous object" in one place and "show dirt" in another. Diary pictures of February 2024 still use the left button for "previous" and E for "buy" in Building Mode (`078`, `080`), so the keys changed once before release (guess).')
r('07-controls-and-interface.md','| Label with the next action | beside the aim | "Weld, hold LMB to weld" |',
  '| Label with the next action | beside the aim | a title and a line under it, such as "Weld" and "Hold LMB to weld" (`022`) |')
r('07-controls-and-interface.md','| Name plate | over the animal | name, picture, "More information press E" |',
  '| Name plate | over the animal | name, picture and the line "More Info Press" with the key (`045`; in the Portuguese pictures "Mais informações pressione E", `049`) |')
r('07-controls-and-interface.md','| Cloud over an animal | in the world | fork and knife, drops, small z; black means hungry, red means nothing there |',
  '| Cloud over an animal | in the world | fork and knife (black means hungry, red means nothing there, `062`, `063`), a small z for sleep (`056`); a drop for thirst (guess, no picture) |')
r('07-controls-and-interface.md','Pretty on a desk, but it costs a fifth of the space.','Pretty on a desk, but the frame takes about a quarter of the picture (own measuring on `065`).')
r('07-controls-and-interface.md','"Do you want to buy a Bars for 500ħ?"','"Do you want to buy a Bars for 500ħ?" (`065`)')

# 08
r('08-what-players-liked.md','"adopt animals and name them after your friends 10/10" (Spanish, got it free).','"adopt animals and name them after your friends 10/10" (translated) (Spanish, got it free).')
r('08-what-players-liked.md','"A light, calm game for children and adults" (Ukrainian).','"A light, calm game for children and adults" (translated) (Ukrainian).')
r('08-what-players-liked.md','"surroundings, plants, houses and so on look extremely good", writes','"surroundings, plants, houses and so on look extremely good" (translated), writes')
r('08-what-players-liked.md','"This game treats you like a slave until you discover that teleporting is no longer a problem" (Portuguese)','"This game treats you like a slave until you discover that teleporting is no longer a problem" (translated) (Portuguese)')
r('08-what-players-liked.md','the feeling "they liked it, so they gave" is strong.','the feeling *they liked it, so they gave* is strong.')

# 09
r('09-what-players-disliked.md','The makers answer that the game was "by design intended to be repetitive and relaxing".',
  'The makers answer that the game "by design was intended to be repetitive and relaxing".')
r('09-what-players-disliked.md','"it gets boring after about an hour because you always do the same, no matter which animal it is" (German) / "Simulator of running in a circle." (Russian)',
  '"it gets boring after about an hour because you always do the same, no matter which animal it is" (translated) (German) / "Simulator of running in a circle." (translated) (Russian)')
r('09-what-players-disliked.md','"There\'s basically only filling troughs, mending gates, taps and boards (...) no care, no stroking, no cleaning" (French, shortened).',
  '"no care, no stroking, no cleaning (...) the only actions are limited to filling troughs, mending barriers, taps and boards" (translated) (French, shortened).')
r('09-what-players-disliked.md','"you stand and wait until money drips in for a new animal" (Russian, shortened)','"you stand and wait until money drips in for a new animal" (translated) (Russian, shortened)')
r('09-what-players-disliked.md','is completely ignored by the game itself" (German, shortened).','is completely ignored by the game itself" (translated) (German, shortened).') if False else None
r('09-what-players-disliked.md','are completely ignored by the game itself" (German, shortened).','are completely ignored by the game itself" (translated) (German, shortened).')
r('09-what-players-disliked.md','hire keepers who look after the animals" (German).','hire keepers who look after the animals" (translated) (German).')
r('09-what-players-disliked.md','only about five people walk around" (German, shortened).','only about five people walk around" (translated) (German, shortened).')
r('09-what-players-disliked.md','you do not manage to set up a new enclosure" (German)','you do not manage to set up a new enclosure" (translated) (German)')

# 10
r('10-similar-games.md','Zoo Simulator has the same function ("move to another zoo") but shows no feeling in it.',
  'Zoo Simulator has the same function (the button "Move to another Zoo", `069`) but shows no feeling in it.')

# 11
r('11-how-ours-could-be-better.md','*Answers the standing clock in file 04.* Morning','*Answers 09-1, builds on 08-1 and 08-5; the clock of this game stands still (file 04).* Morning')
r('11-how-ours-could-be-better.md','Its promise: **"They know you."**','Its promise: **They know you.**')
r('11-how-ours-could-be-better.md','("the bear likes to lean here")','(*the bear likes to lean here*)')
r('11-how-ours-could-be-better.md','Then a small notebook with "what I could do next", never an order one must do.','Then a small notebook headed *what I could do next*, never an order one must do.')
r('11-how-ours-could-be-better.md','Example: "Three shy animals eat from your hand."','Example: *three shy animals eat from your hand*.')
r('11-how-ours-could-be-better.md','A list "done, next, not planned" for a year','A list *done, next, not planned* for a year')
r('11-how-ours-could-be-better.md','- **Together:** two players in one zoo. Here one review and one forum topic ask for it; of the eleven rivals in file 10, three already offer it, two of them with many reported faults. Plan the code for it from the start, even if it comes later.',
  '- **Together:** two players in one zoo. Here one review and one forum topic (only its title was seen) ask for it; of the eleven rivals in file 10, three already offer it, two of them with many reported faults. Plan the code for it from the start, even if it comes later. A smaller first step: two friends swap an animal, and with it goes a page with its name, what it likes and the trick it has learned, which it really still does in the other zoo. No chat, no strangers, no market.')
r('11-how-ours-could-be-better.md','\n### 6. A letter travels with the animal\nTwo players who know each other swap an animal. With it goes a page: what it is called, what it likes, which trick it has learned. In the other zoo it really still does that. No chat, no strangers, no market: only a friend\'s animal that waves its trunk the way he taught it.\n','')
r('11-how-ours-could-be-better.md','Of the eleven games only Planet Zoo touches the subject (animals age, and one career level takes in retired elephants); none was seen to make it a time of special care.',
  'Of the eleven games only Planet Zoo was seen to touch the subject (one career scenario takes in retiring elephants, according to its trophy list); none was seen to make old age a time of special care.')

# 12
r('12-sources.md','| https://www.metacritic.com/game/zoo-simulator-prologue/details/ | page exists for the Prologue only, no score |',
  '| https://www.metacritic.com/game/zoo-simulator/ and https://www.metacritic.com/game/zoo-simulator/user-reviews/ | no critic review; one user score (8 of 10, 6 September 2024) |\n| https://www.metacritic.com/game/zoo-simulator-prologue/details/ | the page of the Prologue, no score |')
r('12-sources.md','| https://gamebrain.co/game/zoo-simulator | 8 hours middle play time |',
  '| https://gamebrain.co/game/zoo-simulator | 8 hours middle play time |\n| https://steamspy.com/api.php?request=appdetails&appid=2129220 | owners between 0 and 20,000 |')
r('12-sources.md','| pcgames.de | refuses programs | second view on Planet Zoo 2 |',
  '| pcgames.de | refuses programs | second view on Planet Zoo 2 |\n| exophase.com, xboxachievements.com | refused | shares and solutions for the achievements |\n| pushsquare.com, purexbox.com | refused | console press and player scores |\n| steamcharts.com | the page could not be fetched | player numbers over time |\n| thexboxhub.com (tag page) | no such page | a possible Xbox test |')
r('12-sources.md','| steamcommunity.com | asked for two pauses of an hour (00:35 and 01:36) | part of the smaller forum topics |',
  '| steamcommunity.com | asked for pauses of about an hour several times (in the night and morning of 2026-12-25) | the smaller forum topics, page 2 of the wish list, more players\' pictures |')

# index
r('images/index.md','the rhino tiny in the middle, boulders','one big dark animal (guess: a hippo), seen head-on, tiny in the middle, boulders')
r('images/index.md','The same room after buying the first furniture sets: bright cupboards in white, blue and yellow, books, plants and a blue carpet, while walls and floor are still old.',
  'The same room with new furniture (bright cupboards in white, blue and yellow, books, plants, a blue carpet) while walls and floor are still old; a developer picture of the renovation system.')

from collections import OrderedDict
files=OrderedDict()
for f,old,new in E: files.setdefault(f,[]).append((old,new))
bad=0
for f,pairs in files.items():
    s=open(base+f,encoding='utf-8',newline='').read()
    crlf='\r\n' in s
    if crlf: s=s.replace('\r\n','\n')
    for old,new in pairs:
        c=s.count(old)
        if c!=1:
            bad+=1; print('NOT ONCE',f,c,old[:90]); continue
        s=s.replace(old,new)
    if crlf: s=s.replace('\n','\r\n')
    open(base+f,'w',encoding='utf-8',newline='').write(s)
print('pairs',len(E),'problems',bad)
