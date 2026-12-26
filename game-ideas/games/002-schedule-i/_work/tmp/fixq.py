# one-off: repair the quotes that gm quotes flagged in files 00 to 08
import io
base='D:/Omar Games/games/002-schedule-i/'
fx={
'00-overview.md':[
 ('group "Tactile Job, Food, Renovation, Animal & Craft Simulators"','group Tactile Job, Food, Renovation, Animal & Craft Simulators'),
 ('50 hours in a couple of weekends, "then fell off hard"','50 hours in a couple of weekends, then she "fell off hard"'),
 ('laundering becomes "getting a stamp for every coin"','laundering becomes getting a stamp for every coin'),
],
'01-gameplay.md':[
 ('fear of "I have not finished"','fear of not having finished'),
 ('"you quickly realize that the better quality ... mix you worked tirelessly for is for nothing"','"the better quality weed mix you worked tirelessly for is for nothing"'),
 ('("if A is there and B is not, A becomes B")','(if A is there and B is not, A becomes B)'),
 ('- On screen the order then reads like "2x OG Kush, behind the laundromat (Begins in 6 hrs)" and turns green with "(Expires in 3 hrs)".','- On screen the order shows product, amount, place and time: first the minutes until it begins, then in green the hours until it expires.'),
 ('a "favourite of the week" or craving','a favourite of the week or craving'),
 ('such as "behind the motel office"','such as behind the motel office'),
 ('"coins must be counted and stamped at a counter before a big shop takes them"','coins must be counted and stamped at a counter before a big shop takes them'),
 ('- They remember little. "Nobody in town reacts to you" (P572) is a common wish for more: the town does not change through what you sell (N156).','- They remember little: one player writes at length that the whole town must know what you do and nobody cares (P572, in our words), and another wants the town to change through what you sell (N156).'),
 ('"You\'re constantly on the edge of your seat trying to make ends meet" (N824)','"youre constantly on the edge of your seat trying to make ends meet" (N824)'),
],
'02-content.md':[
 ('"what do I do with a million"','what to do with a million'),
 ('the notice board shows "Lauren DeWalt, Botanist, 200 a day", "Jon Schmingleton, Logistics, 200 a day", "Allan Grey, Chemist, 300 a day": picture','the notice board shows Lauren DeWalt (botanist, 200 a day), Jon Schmingleton (logistics, 200 a day) and Allan Grey (chemist, 300 a day): picture'),
 ('| "Favourite of the week": a taste','| A favourite of the week: a taste'),
],
'03-progression-and-economy.md':[
 ('"Congratulations, you\'ve got a job. Only for free."','"Congratulations, you\'ve got a job. Only for free." (P920, translated)'),
],
'04-art-and-look.md':[
 ('but "the eyes change with what you sold" is worth keeping','but the idea that eyes change with what you sold is worth keeping'),
],
'05-story-and-characters.md':[
 ('"angry pawn shop seller when you ask 2 USD too much" (P944, in our words)','"the angry seller in the pawn shop when you wanted to sell a television for 2 hryvnias more than he expected" (P944, translated)'),
 ('do not remember you ("Nobody in town reacts to you", P572, translated)','do not remember you (one player: the whole town must know what you do and nobody cares, P572, in our words)'),
 ('A critic: "no judgement and no celebration" (Multiplayer.it, in our words).','A critic notes that the game neither judges nor celebrates (Multiplayer.it, in our words).'),
],
'07-controls-and-interface.md':[
 ('green handshake = order with "4x Fruity Rhino, Behind Thrifty Threads (Expires in 3 hrs)", blue = parcel to fetch','green handshake = order with product, amount, place and time left, blue = parcel to fetch'),
],
'08-what-players-liked.md':[
 ('mostly the same one ("I sold drugs, was chased by the police, came home and played this game")','mostly the same one: the writer deals drugs or runs from the police all day and then comes home to play this'),
 ('Keep "few ingredients, strange results, visible on people".','Keep this: few ingredients, strange results, visible on people.'),
 ('"Forbidden sweets in a town ruled by a soda company" does the same.','Forbidden sweets in a town ruled by a soda company does the same.'),
 ('often as "ugly at first, then I loved it".','often in the sense of ugly at first, then loved.'),
],
}
for f,pairs in fx.items():
    p=base+f
    t=io.open(p,encoding='utf-8',newline='').read()
    for a,b in pairs:
        if a not in t:
            print('NOT FOUND in',f,'|',a[:70]); continue
        t=t.replace(a,b,1)
    io.open(p,'w',encoding='utf-8',newline='').write(t)
print('done')
