import sys; sys.path.insert(0, 'D:/Omar Games/games/019-aquarist/_work/tmp')
from edit import apply
G = 'D:/Omar Games/games/019-aquarist/'
apply(G+'09-what-players-disliked.md', [
('''*How often* is our own count of keywords: first the share of the 201 bad reviews, then of the 958 good ones with text. It is rough; one review can count several times.''',
 '''*How often* is our own count among these: first the bad reviews (of 193), then the good ones (of 844). The reviews were found by words in many languages and the hits read, all of them or a sample; an estimate is called one. It is rough; one review can count several times.'''),
('''- **How often:** 59 of 201 (29%), 113 of 958 (12%). First place in both groups.''',
 '''- **How often:** 37 of 193 bad reviews (19%) and 35 of 844 good ones (4%), read by hand. Faults (point 2) are named a little more often; placing stands first because it hits the heart of the game.'''),
('''- **How often:** 40 of 201 (20%), 104 of 958 (11%).''',
 '''- **How often:** words for bugs, crashes or freezes stand in 39 of 193 bad reviews (20%) and in about 90 of 844 good ones (11%), not counting those that say they met none.'''),
('''- **How often:** 16 of 201 (8%), 29 of 958 (3%), but it holds the most helpful review of all.''',
 '''- **How often:** 4 of 193 bad reviews (N38, N42, N43, N64) and about 10 good ones (1%) complain of the time pressure (read by hand), but one of them (N43) is the most helpful review of all.'''),
('''- **How often:** 33 of 201 (16%), 39 of 958 (4%).''',
 '''- **How often:** 33 of 193 bad reviews (17%); 38 good ones name the lessons, about a dozen of them with a complaint.'''),
('''- **How often:** "repetitive" or "boring" 25 of 201 (12%), algae and cleaning 20 of 201 (10%); 64 good reviews each (7%).''',
 '''- **How often:** "repetitive", "tedious" or "boring" as a complaint: 25 of 193 bad reviews (13%) and about 40 of 844 good ones (5%). Algae and cleaning are named in 19 bad ones (10%); of the 63 good ones that name them, about 16 grumble.'''),
('''slow, no jumping to buttons; only one kind of pad; the Deck version''', '''slow, no jumping to buttons; only Xbox pads until August 2026; the Deck version'''),
('''- **How often:** 14 of 201 (7%), 12 of 958 (1%). On PlayStation, 71% of 289 ratings give one star (PS Store).''',
 '''- **How often:** 14 of 193 bad reviews (7%) and about 9 of 844 good ones (1%), read by hand. On PlayStation, 71% of 289 ratings give one star (PS Store).
- **Why it hurts:** the "Verified" mark for the Steam Deck raised hopes that broke (N86, N96, N113); a pointer pushed by a stick creeps and can't jump through the menus (N182), and one can't switch between pad and keyboard (N145).'''),
('''- **How often:** 16 of 201 (8%), 33 of 958 (3%); 83 votes for one of them.''',
 '''- **How often:** 15 of 193 bad reviews (8%) and about 20 of 844 good ones (2%), read by hand; one of the good ones has 83 votes (P433).
- **Why it hurts:** hours of hand work are gone (P433), nobody can save when he wants (P566), and the lessons allow no save at all (N43, N138, P687).'''),
('''- **How often:** in about 25 reviews (own estimate from reading), many from 2022.''',
 '''- **How often:** about a dozen reviews found by word search (own count), several of them from 2022 and 2023.
- **Why it hurts:** hours of decorating are paid with a still picture and a sum (N57, N64), and then the tank has to be built again.'''),
('''- **How often:** 20 reviews, but heavy: 82 votes for the first quote, 68 for a hobbyist who explains why flushing spreads illness (P172).''',
 '''- **How often:** about 11 reviews complain, most of them about flushing (read by hand), but they weigh heavy: 82 votes for the first quote, 68 for a hobbyist who explains why flushing spreads illness (P172).
- **Why it hurts:** keepers find it plainly wrong (P172, P391), and others find it upsetting (N108).'''),
('''- **How often:** about 40 reviews (own estimate); nearly all long ones.''',
 '''- **How often:** about 25 reviews complain (word hits, read), nearly all of them longer than the usual review.
- **Why it hurts:** the game is bought for the tanks, and the side work takes much of the time (N151, N160, P836).'''),
('''- **How often:** lack of realism in about 30 bad reviews; behaviour in about 20 good ones (own estimate).''',
 '''- **How often:** wrong rules or lifeless fish in about 17 bad reviews; about 10 good ones wish for better fish behaviour or truer rules (word hits, read).
- **Why it hurts:** people who keep fish notice every wrong rule, and fish that only slide about don't feel alive (P564, N109).'''),
('''- **How often:** more content wished in 53 good reviews (6%); disappointed trust in about 10 bad ones.''',
 '''- **How often:** more content is wished in about 50 good reviews (6%); about 5 bad ones say the trailer or store text promised something else (N72, N109, N135, N184).
- **Why it hurts:** the trailer raises hopes of a big shop (N184), and when the story ends there is little left to do (N158, P189).'''),
('''- **What exactly:** staring faces, twins, no reaction; made of bought parts, as many believe.
- **How often:** about 25 reviews; every second press article.''',
 '''- **What exactly:** staring faces, twins, no reaction; some call the whole game built from bought parts (N73, N103).
- **How often:** about 10 reviews (word search, read); 6 of the 15 press reviews we read (3rd-strike, LadiesGamers, MKAU Gaming, PSX Extreme, Rapid Reviews UK, WayTooManyGames).
- **Why it hurts:** the people look poor beside the fine fish (N144, P718).'''),
('''Some pictures were made with AI (N149, 33 votes).''',
 '''One player also suspects generative AI, not in pictures but in 3D things: the hybrid fish of the Laboratory, the deluxe auto feeder, a fountain ornament (N149, 33 votes).'''),
('''- **How often:** 13 reviews, one with 23 votes.''',
 '''- **How often:** about 9 reviews (read by hand), one of them with 23 votes (P772).
- **Why it hurts:** people who have paid feel that they are being sold to again (P772, P761, N165).'''),
('''### 15. Machine translation
- **How often:** about 26 reviews.''',
 '''### 15. Machine translation
- **What exactly:** texts that read as if a machine made them, wrong fish names, small translated letters; complaints about German, Turkish, French, Spanish, Romanian, Polish, Chinese and Japanese.
- **How often:** about 23 reviews (5 bad, about 18 good), read by hand.
- **Why it hurts:** a wrong word, above all a fish name, misleads in a game that people use to learn about fish (P382, P727, N123).'''),
('''- **What exactly:** after the oceanarium money piles up.
''',
 '''- **What exactly:** after the oceanarium money piles up.
- **How often:** said outright in one review that we found (N118, a long-time player).
- **Why it hurts:** there is hardly anything new left to buy, above all no new equipment (N118).
'''),
('''- **How often:** 9 reviews.''',
 '''- **How often:** 10 reviews (N54, N101, N139, N146, P99, P260, P423, P675, P769, P804).
- **Why it hurts:** the camera and the view move in a way that some eyes can't take (N54, P99).'''),
('''playing together (8 reviews)''', '''playing together (5 reviews)'''),
('''20 bad reviews (10%) name it.''', '''11 bad reviews (6%) name it.'''),
])
apply(G+'08-what-players-liked.md', [
('''*How often* is our own count of keywords in the 958 good reviews that hold at least one word, in more than ten languages; it is rough and one review can count several times.''',
 '''*How often* is our own count among the 844 good ones: reviews found by words in many languages and the hits read, all of them or a sample; an estimate is called one. It is rough and one review can count several times.'''),
('''- **How often:** 223 of 958 (23%), by far the first topic.''', '''- **How often:** about 190 of 844 good reviews (23%), the most frequent topic, just ahead of building.'''),
('''- **How often:** 122 of 958 (13%).''', '''- **How often:** about 100 of 844 (12%).'''),
('''praised in about 60 good reviews (own estimate from reading); strongest in those who played over 20 hours.''', '''praised in about 60 good reviews (own estimate from reading).'''),
('''- **How often:** building or arranging named in about 113 good reviews, about half of them with a wish for better handling.''',
 '''- **How often:** building, designing or decorating is named in about 180 good reviews (21%); about 35 good reviews complain about placing (see `09`, point 1).'''),
('''If placing is a joy, half of the bad reviews vanish.''', '''If placing is a joy, one of the biggest complaints is gone (19% of the bad reviews).'''),
('''- **How often:** progress and growth named in some dozens of reviews; long reviews nearly always.''', '''- **How often:** progress, unlocking or new places are named in about 60 good reviews (7%), mostly as praise.'''),
('''- **How often:** 58 of 958 (6%), often warm and personal.''', '''- **How often:** about 14 good reviews (under 2%) say it outright (read by hand), often warm and personal.'''),
('''- **How often:** learning 39 (4%); realism praised or discussed in 70 (7%).''', '''- **How often:** about 25 good reviews (3%) praise what they learnt; about 55 (7%) praise or discuss how real it is.'''),
('''- **How often:** 78 of 958 (8%). Several''', '''- **How often:** about 40 good reviews (5%) praise the studio or its developers (read by hand). Several'''),
('''- **How often:** 77 of 958 (8%).''', '''- **How often:** about 54 good reviews (6%) call the price fair or good value (read by hand).
- **Why:** many hours of play for little money (P485, P718), and far cheaper than a real tank (P630).'''),
('''- **How often:** 32 of 958 (3%) use words such as addicted;''', '''- **How often:** about 30 good reviews (4%) use words such as addictive or hooked;'''),
('''- **How often:** cleaning appears in 64 good reviews, about half with pleasure.''', '''- **How often:** cleaning or algae are named in 63 good reviews (7%); about 10 of them say they enjoy it, about 16 grumble, the rest only mention it.'''),
('''- **How often:** 30 of 958 (3%), but many of the best loved lines.''', '''- **How often:** the dad is named in about 25 good reviews (3%), many in the best loved lines.
- **Why:** he gives the small jobs somebody to be done for, and his odd ways make lines that people retell (P215, P234) (guess).'''),
('''- **How often:** about ten reviews (P187, P287, P295, P340, P435, P824).''', '''- **How often:** about ten reviews (P187, P287, P295, P340, P435, P824).
- **Why:** the jobs are simple (P187), a parent can play along (P435), and in the free mode fish can't die (P824).'''),
('''- **How often:** about 20 good reviews name it with joy (own estimate).''', '''- **How often:** about 15 good reviews name diving or the sea with joy (word hits, read).
- **Why:** after the work at the tanks it is a change of view and pace (P584, P539) (guess).'''),
('''### 15. Soft jazz and water sounds
- **How often:** 23 of 958 (2%).''', '''### 15. Soft jazz and water sounds
- **What exactly:** slow jazz with a saxophone in the background, water and bubble sounds (see `06-sound-and-music.md`).
- **How often:** about 25 good reviews (3%) praise music or sounds (word hits, read).
- **Why:** it stays in the background and adds to the calm (P265, P435).'''),
])
