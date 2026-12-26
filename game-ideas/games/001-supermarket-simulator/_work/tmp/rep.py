# rep.py : repairs for check 001-1; each old text must occur exactly once
import io,sys,os
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
G='D:/Omar Games/games/001-supermarket-simulator/'
E={}
def r(f,old,new): E.setdefault(f,[]).append((old,new))

f='00-overview.md'
r(f,'''5. **It is fun to watch.** The change for a 100-dollar note, in cents, as a tower to the ceiling: streamers carried the game around the world in two weeks.''',
'''5. **It is fun to watch.** Streamers around the world took it up, one reason for its success in the first two weeks (GameWorldObserver, 2024-03-05). It also allows silly sights: change for a 100-dollar note paid in cents, stacked to the ceiling (GameSpew).''')

f='01-gameplay.md'
r(f,'''about 40 at level 26, about 105 to 130 at the top (P86, N338, P810, P816).''',
'''about 105 to 130 a day at the top in recent builds (N338, P810, P816). In a build of spring 2024 one player counted about 40 at level 26 and 51 to 53 at level 100, and 125 after a later update (P86).''')
r(f,'''The till is a small game of its own and the part most people name when they say it is fun (08-10).''',
'''The till is a small game of its own, and those who praise it say they love being the cashier (08-10: about 30 of 998 positive reviews, tenth of the 14 points in 08, behind for example growth of the shop, own layout and playing together).''')
r(f,'''- Giving too little costs a point and is counted''',
'''- **Taking back a wrong note:** the notes already picked lie on the counter (`016-till-drawer-night.jpg`). At first they could not be taken back; a German review, revised in January 2025, adds that one can now shout "I want my money back" and it works (P156, translated). Which key or click that is was not found in the patch notes or the saved guides.
- Giving too little costs a point and is counted''')
r(f,'''Players retell this scene more than any other.''',
'''GameSpew describes it and a few players retell it (P288, P301, P707); jokes about the unpaid job or the bat are far more common.''')
r(f,'''Seven kinds; the numbers''','''Eight kinds, two of them only with paid packs; the numbers''')
r(f,'''About 35 of 998 positive reviews tell such a joke.''',
'''About 20 of 998 positive reviews speak of the bat or of hitting somebody, many of them as a joke (own recount; for example P135, P475, P824).''')
r(f,'''"Use the computer to order goods" (`001-first-screen-computer.jpg`) |''',
'''"Use the computer to order goods" (translated; `001-first-screen-computer.jpg` shows it in Japanese) |''')
r(f,'''| 3 to 5 | Hold the button: pasta lines up by itself (`004-tutorial-stock-shelf.jpg`). Empty box into the bin.''',
'''| 3 to 5 | Hold the button: the goods line up by themselves (cereal in `004-tutorial-stock-shelf.jpg`). The tutorial then asks to throw the empty box into the bin outside (same picture, in Japanese).''')
r(f,'''First customer lays bread and oil on the counter, *beep*, gives a note (`009-first-cash-customer.jpg`). Then a card. In one press picture 11 of the 25 are served at 3:14 pm. Now''',
'''Customers put their goods on the counter: click each one, *beep*, then take notes or a card. In one press picture (`009-cash-customer-at-till.jpg`) 11 of the 25 are served at 3:14 pm, and the man at the till has only flour (4.00 $) and holds out notes. Now''')

f='02-content.md'
r(f,'''- **Buying prices do not climb with level.** A licence for 22,000 $ brings chocolate and cake for 2 to 6 $.''',
'''- **Buying prices climb with level, but not much and unevenly.** The mean starting price per piece is about 3.7 $ up to licence 9 and about 5.9 $ for licences 20 to 29 (own count from the table). Cheap goods still arrive late (a chocolate bar at 1.39 $ in licence 28), dear ones early (dishwasher tablets at 13.25 $ in licence 5), and licences 25 and 28 (22,000 $ each) hold cakes bought at about 24 $.''')
r(f,'''Since 28 September 2026 every helper has levels: restocker from level 1 to 2 needs 400 points and gains 5 % speed, 10 seconds of boost, and costs 2 $ more per day (same picture).''',
'''Since 28 September 2026 (patch 1.7.0) every helper has levels, and the boost was reworked: a boost level is chosen in the Hiring tab, stays until changed and has a fixed daily price, paid only for time really worked boosted (Steam news). The preview of 1.6.0 (20 August 2026, `028-human-resources-app.jpg`) showed a restocker at level 1 needing 400 points for level 2 (+5 % speed, a 40-second boost instead of 30, 2 $ more wage a day), still with the old timed boost for 3 $; whether those figures stayed was not found.''')
r(f,'''1. Use the computer to order goods''','''1. Use the computer to order goods (translated from the Japanese screen, `001-first-screen-computer.jpg`)''')

f='03-progression-and-economy.md'
r(f,'''| level 20 | 14 | N1066 |''','''| level 20 | about 13 | N1066 |''')
r(f,'''| level 27 | 17 | N136 |''','''| level 27 | about 16 | N136 |''')
r(f,'''| level 40 to 46 | 40 to 54 | N203, P31, P756 |''','''| level 40 to 46 | about 36 to 42 | N203, P31, P756 |''')
r(f,'''| level 54 to 59 | 40 to 59 | N436, P691 |''','''| level 54 to 59 | about 37 to 59 | N436, P691 |''')
r(f,'''| level 75 | about 119 (day 200) | N529 |''','''| level 75 | about 76 (near day 200) | N529 |''')
r(f,'''| P466, P974, N1034, P780 |''','''| P466, P974, N1034, P780 |

Hours are the writer's Steam playtime when the review was written, not the total today.''')
r(f,'''boosts 3 $ per click,''','''the helpers' boost (3 $ a click until 27 September 2026; since patch 1.7.0 a fixed daily price per boost level, paid only for time worked boosted, Steam news),''')
r(f,'''three times the daily profit in one test (P490)''','''three times the daily turnover in one test (P490)''')

f='05-story-and-characters.md'
r(f,'''people who work in shops all day come home and do it again for fun (about 85 of 998 positive reviews)''',
'''players come home from work and go to work again, for fun (about 85 of 998 positive reviews make this joke; of those listed by number only about a third say the job is in a shop or with customers)''')
r(f,'''Nobody complains about the mix; the parodies are one of the most praised details (Thumb Culture; 3rd-strike.com).''',
'''Nobody complains about the mix. Thumb Culture calls every item "a cute parody of a real product, which is a charming and fun touch"; a word search of the 2,096 reviews found none that praises the parodies (P945 only asks for more own-brand jokes).''')
r(f,'''| the only people with names |''','''| the only ones who come with names (the player can name staff since 28 September 2026) |''')
r(f,'''It is the most quoted joke of the reviews and also the most disliked change of tone.''',
'''About 20 of 998 positive reviews speak of hitting (the coin tower is in 3 of all 2,096), and only two of 1,098 negative reviews object to it (N345, N489).''')
r(f,'''6. **Dry titles:** achievements such as "That's a lot of change giving" or "These Floors Are Made For Walking" (Steam, 2026-12-25),''',
'''6. **Dry wording:** an achievement called "These Floors Are Made For Walking", another ("Hardworking Cashier") whose description ends "That's a lot of change giving" (Steam, 2026-12-25),''')

f='06-sound-and-music.md'
r(f,'''| The biggest complaint | the same few phrases and the birdsong come back every few minutes and could not be switched off alone |''',
'''| The sharpest complaint | the same few phrases and the birdsong come back every few minutes and could not be switched off alone (only about four reviews: N71, P478, P902, N955) |''')
r(f,''', "I want my money back" (P156). The words also appear as a text line on the screen.''',
'''. The words also appear as a text line on the screen. ("I want my money back" in P156 is not a customer's line but the player's own shout to get wrong change back; see 01, section 8.)''')
r(f,'''| Cardboard: opening, closing, dropping, throwing | with every box | makes boxes feel light or heavy; part of the comedy | 3rd-strike.com |''',
'''| Cardboard box being opened | when a box is opened | with the beeps and the outside noise it is what one hears before buying speakers; the effects are called realistic and good for the atmosphere | 3rd-strike.com |''')
r(f,'''This is the most emotional sound complaint in the reviews:''','''Few reviews name it, but one calls it maddening:''')
r(f,'''| No sound settings at all | at launch and until summer 2024 (N137, July 2024) |''',
'''| No sound settings at all | from launch until the Tablet Update of 4 October 2024 (still none in July 2024, N137) |''')

f='07-controls-and-interface.md'
r(f,'''money (cents drawn much smaller), clock | every picture |''','''money (cents drawn much smaller), clock | most pictures (not `011-early-shop-morning-sun.jpg` or `080-night-street-fog.jpg`) |''')
r(f,'''| bottom right | version number, always | every picture |''','''| bottom right | version number, always | most pictures (not `011-early-shop-morning-sun.jpg` or `080-night-street-fog.jpg`) |''')
r(f,'''cleaning, first thief, first fruit.''','''cleaning, first thief, first fruit. (The tablet task was read from a candidate picture that is not among the 100.)''')

f='08-what-players-liked.md'
r(f,'''- **What exactly:** people who work in shops go home and play working in a shop, and laugh about themselves. The two most helpful reviews of all are this joke.''',
'''- **What exactly:** players laugh at themselves for going to work again after work, or for paying to work. Some are shop staff (P19 and P41, the two most helpful reviews of all), many are not or do not say (P73, P116, P689).''')
r(f,'''- **How often:** about 85 of 998.''',
'''- **How often:** about 85 of 998 (all forms of the joke). Of the 76 such reviews listed by number in the working notes, only 28 say or clearly show that the writer works or worked in a shop or with customers, so shop staff are not the whole audience.''')
r(f,'''The updates that put real burdens back in (mopping, windows, couriers) are the ones players complained about most (09-9).''',
'''Updates that put real burdens back in (mopping, windows, couriers) drew complaints of their own (09-9: about 55 of 1,098 negative reviews, ninth of 16 points; restocking, crashes, the packs and slow staff weigh far more).''')
r(f,'''Keep the comedy away from cruelty: several players dislike hitting people at all (09-9).''',
'''Keep the comedy away from cruelty: the bat draws little complaint (two of 1,098 negative reviews, N345 and N489), but ours can do without hitting people.''')

f='09-what-players-disliked.md'
r(f,'''A tip of 3 dollars makes one person faster for about 30 seconds, so good staff means running round and tipping.''',
'''Until patch 1.7.0 (28 September 2026) a tip of 3 dollars made one person faster for about 30 seconds, so good staff meant running round and tipping; since then a boost level is set for each helper in the Hiring tab and paid by the day (Steam news).''')
r(f,'''| 16 | Dizziness | about 16 | first person, turning, low frame rate |''',
'''| 16 | Dizziness | about 16 | first person, turning, low frame rate |

The order follows the counts down to rank 12. Below that it is a judgement of weight for a new game, so 13 (about 40) and 15 (about 45) stand under smaller counts; the numbers stay because other files cite them as 09-N.''')

f='10-similar-games.md'
r(f,'''  - Shelves hold far more: over 200 pieces of an item where Supermarket Simulator holds about 8, so filling is quicker (P238, translated).''',
'''  - Shelves hold far more: even goods of which Supermarket Simulator takes about 8 at most can take 200 or more there, so storage, refilling and shelving take far less (P238, translated). Here one shelf place holds 2 to 32 pieces, median 12 (own count from `02-content.md`).''')
r(f,'''  - Alone it soon gets dull; most of its fun is the friends (players say).''',
'''  - Alone it can wear off: a machine digest of its reviews (Vaporlens) finds it fun both alone and with friends (weight 0.42), but also lists boredom, above all solo (0.25), and solo play that loses the charm (0.13).''')
r(f,'''the card terminal opens by itself, one button leaves the till (N583).''',
'''the card terminal opens by itself, cash and card are confirmed with the same key (Space), and walking away is enough to leave the till; here the player has to press Escape (N583).''')
r(f,'''(Nindie Spotlight, 2026-11-12).''','''(Nindie Spotlight, 2026-11-23).''')

f='images/index.md'
r(f,'''a park behind the window.''','''a city street with trees behind the window.''')
r(f,'''| 009-first-cash-customer.jpg |''','''| 009-cash-customer-at-till.jpg |''')
f='04-art-and-look.md'
r(f,'''`009-first-cash-customer.jpg`''','''`009-cash-customer-at-till.jpg`''')
r('_work/cand.json','"009-first-cash-customer.jpg"','"009-cash-customer-at-till.jpg"')
# 07 names picture 009 twice
TWICE={('07-controls-and-interface.md','009-first-cash-customer.jpg'):'009-cash-customer-at-till.jpg'}

bad=0; out={}
for f,l in E.items():
    t=open(G+f,encoding='utf-8',newline='').read()
    crlf='\r\n' in t
    for old,new in l:
        if crlf: old=old.replace('\n','\r\n'); new=new.replace('\n','\r\n')
        c=t.count(old)
        if c!=1: print('PROBLEM',f,c,old[:90]); bad+=1; continue
        t=t.replace(old,new)
    out[f]=t
for (f,old),new in TWICE.items():
    t=out.get(f) or open(G+f,encoding='utf-8',newline='').read()
    print(f,'009 replaced',t.count(old),'times'); out[f]=t.replace(old,new)
if bad: sys.exit('nothing written: %d problems'%bad)
for f,t in out.items():
    open(G+f,'w',encoding='utf-8',newline='').write(t)
os.rename(G+'images/009-first-cash-customer.jpg',G+'images/009-cash-customer-at-till.jpg')
print('written',len(out),'files,',sum(len(v) for v in E.values()),'replacements')
