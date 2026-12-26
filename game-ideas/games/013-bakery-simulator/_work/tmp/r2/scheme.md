# Rules for the codes (second repair, 2026-12-26)

One line per review: number, tab, codes. A complaint is coded whether the review is bad or good, and so is praise.
A code is given only for what the review itself says; no guess from the mark.

## Complaints
bp things fly, get stuck, hang in the air, vanish, cannot be put down or taken because of a fault
bc crash, freeze, game or world does not start (other than after the tutorial)
bx any other fault, or "bugs" without saying which
tb thrown back to the first or an older bakery
ls lost progress, save, levels, orders, money or bought things in another way
dr driving disliked (steering, city, view, forced trip); wish to skip it
tu stuck in the tutorial, or "new game" dead after it
ab left alone by the studio: no updates, abandoned, support ended
re always the same, monotonous, boring
en over too soon, nothing left to do, no aim, level cap
cl exact clicking: tiny hit areas, a click counts twice or not, hard to pick up or put down where wanted (no plain fault)
ct controls or interface clumsy in general
ex machines, score, steps or menus not explained; help book useless
hu orders too big for hand work, dozens of croissants or puzzles by hand
bm misses or asks for a bagel or pretzel machine
bl motion blur, dizzy, narrow view, head movement
sh no own shop, counter, guests; only a supplier
tr bad translation, language missing or mixed
ms money stuck: broke, loan, no way on
mm too much money, nothing to buy, money or levels come too fast
rb baking wrong or steps missing for people who know bread (no resting, no cooling ...)
mg shaping puzzles weak, silly, nothing to do with dough
cs no cloud save | ck keys, mouse speed | cf text small | cu units | cg gamepad | cz wish to play without the clock | co other comfort (save button, second try, cancel an order, settings)
pr too dear, not worth the full price, only in a sale
la room badly laid out, long ways, machines cannot be moved
pf slow, stutters, hot computer, long loading
tm time pressure too hard
gr poor graphics, ugly city
mb music or sound bad
ea too easy, no challenge
uf unfinished, early-access feel
wc wish: cakes, biscuits, icing | wp playing together | we employees | wr own recipes, free experiments | ww people, weather, day and night outside | wf photo mode, closer look | wu more content in general

## Praise
wk the work itself: weighing, mixing, kneading, shaping, baking, puzzles, the chain is fun or satisfying
cm calm, relaxing, cosy, healing, good for the nerves
up growth: machines, upgrades, automation, levels
lk look of dough and bread, oven, looks tasty
gf graphics or look of the rooms good
rc many recipes, variety of goods
or planning several orders at once, time management
sp spice riddle
pe client tracks, perks, reputation
fg forgiving: undo, snapping, tolerance, skipping a day, no hard punishment
bk writer says they are or were a baker or worked in a bakery, and finds it right
rl realistic, true to life, taught me something (said by anybody)
fi easy to finish completely, achievements fun, good length
sa worth it at the sale price or cheap
so small sounds, joke texts, names of achievements
ma music good
dl driving liked or missed
st studio listened, patches praised
ad addictive, hours fly by
ez easy to learn, good tutorial
fb faults are funny
hg makes hungry, makes you want to bake
gd good or fun in general, no reason
po good idea, potential
jk joke, wish or groan without praise or complaint
no nothing that can be coded

## Added while reading
pw a patch or update made it worse
od only one order a day at first, too few orders, long way to the truck or courier
au automation takes the play away
wa too much waiting
nf not fun, no reason given
rb also: not a real simulator, does not feel like baking
tx tutorial tedious, wordy or badly made (without being stuck)
bk changed: writer says they work or worked in a bakery or pastry trade, whatever the verdict; with rl = finds it right, with rb = finds it wrong
ax achievement does not unlock
pr / sa: "only in a sale", "not at full price" = pr; "at that price it was worth it" = sa; both possible
wr widened: more freedom (own recipes, own shapes, sandbox)
ns no story, no people to know
ui interface, menus praised
fp price found fair without speaking of a sale
sn says without blame that you are only a supplier or bread factory (sh is only for blame, disappointment or the wish for an own shop)
cm includes "good for body or mind" (rehabilitation, sleep, autism)
rb includes reviews that see the missing resting of the dough and forgive it

## From code to point (used by count.py)
09-1 bp bc bx | 09-2 tb ls | 09-3 dr | 09-4 tu | 09-5 ab | 09-6 re en | 09-7 cl ct | 09-8 ex | 09-9 hu bm | 09-10 bl | 09-11 sh (sn apart) | 09-12 tr | 09-13 ms mm | 09-14 rb mg | 09-15 cs ck cf cu cg cz co | 09-16 pr | 09-17 la | 09-18 pf | 09-19 ea od | 09-20 uf
08-1 wk | 08-2 cm | 08-3 up (au is its "but") | 08-4 lk hg | 08-5 rc | 08-6 or | 08-7 sp | 08-8 pe | 08-9 fg | 08-10 rl (bk apart) | 08-11 fi | 08-12 sa (fp apart) | 08-13 so (ma apart) | 08-14 dl | 08-15 st | 08-16 gf | 08-17 ad | 08-18 ez | 08-19 po
Reviews without a number are M1 to M309, in the order of the list.
