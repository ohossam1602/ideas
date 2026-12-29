import re
B='/home/user/gmwork/games/091-grounded/'
A8={
1:(['"I made a huge zipline from one end of the garden to the other", and sailed over the yard "looking at the garden from above" (P974, 89 h)','"It is breathtakingly beautiful and the underwater Lab is totally worth exploring." (P40, 35 h, August 2020)'],"Choose a place everybody knows and show it from a height nobody has. Build it by hand, keep it small, fill every ten steps."),
2:(['"Everyone used to have this type of imagination when we were kids, you have to admit that!" (P54, 62 h)'],"Look for an old wish of children that no game has yet fulfilled, and tell it in one sentence on the shop page."),
3:(['"It\'s easy enough for kids to play, and it\'s complex and challenging enough for adults to enjoy." (P66, 95 h)'],"Work for four different characters in every outing: one looks, one carries, one holds the shield, one builds. And a way in without any account."),
4:(['"No Jumpscare comes even remotely close to the ones in this game." (P552)'],"Few frightening creatures, each with a sound, a home and an hour. The first victory over one is a scene of its own."),
5:(['"I cannot, even if I try to ignore them, stop looking at the ants in this game." (P170, with a phobia of ants)'],"A slider for what frightens belongs into the very first menu, with a picture of each step."),
6:(['"Figure out perfect blocks and you are good to go." (P728, 391 h)','"Having perfect block, parry and attack conditions that are simple and fun." (P386, 94 h)'],"Three moves for each creature, shown clearly, the same on every level of difficulty; numbers may change, rules not."),
7:(['"typically if you do something enough you end up with a mutation to help you do that thing better or easier" (P654)'],"Habits in place of points; the player reads in the morning what yesterday has made of him."),
8:(['"establishing a zipline network to any point of the garden - and more" (P500, 77 h, on what building gives)'],"First the free plan, then the work; parts that show what they are made of; one use of the house that is not defence."),
9:(['"it automatically pulls out what you need when you craft something" (P433)'],"These four comforts on the first day: making from chests, building from chests, one key for sorting, moving things with their content."),
10:(['"start using ziplines as soon as you get them" (P800, 88 h)'],"Let the player build his own ways, and let them be seen from far. The first one after one hour, not after ten."),
11:(['"Hunger and thirst mechanics is quite realistic too." (P102, 22 h)'],"Two needs are enough. Food by the way, better food as a present to oneself."),
12:(['"Predictable story, but fun all the same." (P562)','"The story is pretty fun, can be corny, but that\'s kinda the point." (P964, 268 h)'],"One question on the first screen, one voice that changes, the rest told by things."),
13:(['"you can actually set early on in the game to degrade slowly or faster" (P222, on hunger and thirst)'],"All switches on one page, for each player apart, without a price."),
14:(['"What I think makes it stand out is the visuals." (P34, 186 h)'],"One strong idea of light (shining through leaves) is worth more than many details."),
15:(['"I can honestly say this seems more polished than any of its main competitors after years of development on day one of its EA." (P18)'],"Release little, but whole. Tell four dates a year and keep them."),
16:(['"I love the NG + system the devs have added." (P811, 376 h)','"keep everything you\'ve built, all your weapons and upgrades and start all over" (P767, 574 h)'],"A second round is worth making if its rules are new; stop when they are used up."),
17:(['"what happens when you activate all of the MIX.Rs" is one thing, own yards another: "place most terrain pieces" calls P415 the freedom of the editor (own words)'],"An editor is a gift for a few and a stage for all: only after the main game stands, with a good shelf for finding."),
18:(['"It\'s cute but not childish" (P348, 294 h)'],"One small animal that can be touched, in the first quarter of an hour."),
19:(['"For parents looking for a clean game for their kids, this game is a home run." (P22)'],"No swearing, no blood, a peaceful mode with the full story."),
20:(['"I think this game is worth every cent." (P217, 159 h)'],"One fair price, few and moderate sales, never paid boxes."),
}
A8[17]=(['"Place most terrain pieces and points of interest, down to each individual blade of grass" (P415)'],A8[17][1])
A9={
1:(['"Sometimes only one person would get kicked and all people would have to leave because they couldn\'t get back in alone." (N10)','"In the one hour I tried" is how short such evenings are told (own words); P511 with 343 thumbs, a good review, warns too'],"Playing together is the first thing to build and the first to test (11-1, 11-2)."),
2:(['"In the one hour I tried playing this morning, the game crashed 7 times" (N25, 9 h, August 2020)','"It still randomly crashes constantly." (N59)'],"Count the moving bodies and set a limit from the start; every thing the story needs comes back to its place by itself."),
3:(['"Enemies are all damage sponges" (N590)','"You do barely any damage and everything nearly one shots you." (N211, 75 h)'],"Two attackers at most, clear signs, one step aside (11-4, 11-5)."),
4:(['"Now the game is such a grind fest just to keep armor and weapons repaired it has lost the pure fun of exploration" (N96)','"Realistically, this should be called \'Grinded\'." (N86)'],"Prices for one player, repair at home in seconds, no waiting clocks (11-8, 11-9)."),
5:(['"Had a save where a buddy and i were at the end part of the game and the save got corrupted." (N438, 113 h)','"All of that grinding and time-wasting for nothing." (N525, 196 h)'],"One kind of world, four old copies, a sentence when something is hidden (11-3)."),
6:([],"Never ask a full price for a first chapter (11-27)."),
7:(['"no real direction in the game that lets you know where to find what you need to do" (N144)'],"Hide the answer, never the question; a list with empty places from the first hour (11-10, 11-11)."),
8:(['"The game, once the world is explored, is just boring." (N69, 46 h)'],"Every hall brings a new act, not a larger number (11-17)."),
9:([],"Each finished area opens one lasting short cut (11-13)."),
10:(['"Jumping feels awful yet they felt the need to include jumping puzzles" (N644, 65 h)','"Good game, with bullshit parkour and bullshit enemies" (N400, 160 h)'],"Jumping tests only as a side way, with ropes to hold on to; a fall costs seconds, not the way back."),
11:(['"If you kill too many of a type of critter, they\'ll raid your base that you spent hours building" (N541)','"112h of resources completely destroyed entirely in 10 minutes." (N987)'],"A siege has a date, a use and a limit of damage, and it can be switched off freely (11-15)."),
12:(['"It feels like the game ultimately does not want you to beat it on your own" (N984)'],"The end tests what has been practised, in the size of the group, and thanks for more than half a minute (11-16)."),
13:(['"Inventory is tiny and CANNOT be expanded." (N98)','"managing 100 items with 20 inv spots just gets old" (N141)'],"Tools on the belt, stuff in the bag, more room with every chapter (11-14)."),
14:(['"it turns in to a custom game which you can\'t earn achievements on" (N10)'],"Comfort never costs anything (11-26)."),
15:(['"NG+ Is awful with barely any changes" (N630, 443 h)','"have almost no desire to return to pick up the last three achievements" (N803, 86 h)'],"New rules or none (11-20)."),
16:([],"Twelve creatures with twelve rules in place of seventy with ten (11-17)."),
17:(['"i just want to be able to play the game and not have my bases destroyed by one invincible wasp" (N582)'],"Flyers come down, weakness fades, no healing by hitting (11-18, 11-19)."),
18:(['"i find it inexcusable that there are multiple perks that are rendered useless if you are playing solo" (N858)'],"Decide early whether one alone is welcome; if yes, scale and give a companion (11-6, 11-7)."),
19:(['"Just about everything revolving around pets" is on the list of annoyances of N525'],"An animal must never stand where the player wants to go (11-21)."),
20:(['"I love the goofy setting and while the characters\' voice lines do get annoying" (N85)'],"Many lines, long rests, one slider (11-22)."),
21:(['"The game forces the headset mode on bluetooth headphones, EVEN IF YOU HAVE A SEPARATE MICROPHONE" (N467)'],"Touch no device before the player has asked for it (11-23)."),
22:(['"The building is super finicky" (N71)'],"Show what bears what; keep the ghost where it was set (11-24)."),
23:(['"There are four different characters to play and they all have their annoying texts but it\'s impossible to sympathize with them." (N130)'],"Own face, own clothes, one habit that matters (11-25)."),
24:(['"This game lacks the ability to check in on achievement progress" (N435, 170 h)'],"Show what is missing; nothing by luck alone (11-11)."),
}
A9[1]=([A9[1][0][0],'"playing Grounded with your friends will have you struggle with desyncs, crashes, disconnects, and rubberbanding" (N247, 81 h)'],A9[1][1])
def work(fn,A,tail):
    s=open(B+fn,encoding='utf8').read()
    parts=re.split(r'(?m)^(?=### \d+\. |## )',s)
    out=[]
    for p in parts:
        m=re.match(r'### (\d+)\. ',p)
        if m and '**For our game:**' not in p:
            q,f=A[int(m.group(1))]
            body=p.rstrip('\n')
            if q: body+='\n\n'+'\n'.join('- '+x for x in q)
            body+='\n\n**For our game:** '+f+'\n\n'
            p=body
        out.append(p)
    open(B+fn,'w',encoding='utf8').write(''.join(out))
work('08-what-players-liked.md',A8,'')
work('09-what-players-disliked.md',A9,'')
