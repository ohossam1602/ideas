# Coding scheme, second repair, 2026-12-26

Every review with usable text was read in full (raw.jsonl) and coded by hand. One review can hold several codes. A code is given when the review itself says the thing, not when it can be guessed.
Numbers: N1..N301 and P1..P884 as in the tool; the 113 reviews that hold only a word or a sign are called M1..M113 here (M1-M18 negative, M19-M113 positive, in the order of raw.jsonl) and are counted apart.

## Complaints (points of 09)
- D1 support: the studio has stopped / given up / is silent / faults stay for ever / fans cannot repair it. Not: "I hope they patch it".
- D2 bugs: says that the game has faults (one named fault is enough). D2e = a fault of pump, chiller/cooler or tube. DC = crash, freeze or game does not start (also D2).
- D3 waiting and repeating: real-time waiting, slow pace, grind, same steps again. D3t = the slow tap.
- D4 measuring: no scale/measuring tool, or pouring too coarse/fiddly/hard to do exactly. T = asks for a timer/alarm (counted apart).
- D5 clumsy controls, too many clicks, bad menus.
- D6 jobs/goals unfair, too narrow, hidden rules, judged wrongly.
- D7 recipe or amounts not visible where needed; ticks lost.
- D8 machine/method/lesson not explained; stuck in the lesson = D8s.
- D9 "not enough room" and dead ends (soft lock, no tokens, story step blocked).
- D10 nothing left to do / no aim / nothing at stake / money worthless.
- D11 real methods missing or wrong for people who know brewing.
- D12 no customers, selling, business, people, company.
- D13 end is numbers / drink cannot be tasted. D13j = only the joke "I cannot drink it".
- D14 hard to find the ingredient in the shelf / look-alike packs.
- D15 narrow view, wide screens, sickness from the camera.
- D16 official recipe misses its own style or is wrong.
- D17 too much / too complicated for beginners.
- D18 runs slowly, stutters, loud fans, long loading. (Crash = DC, not D18.)
- D19 styles, ingredients or kits from home missing.
- D20 small comforts: label templates, notes, save overwritten, radio/music, walking slowly, moving fixed things, sorting. 
- DL language missing or translation bad. DP too dear. DU feels unfinished / early access. DB says boring. DF "not for me/no fun" without other reason.

## Praise (points of 08)
- L1 one learns brewing / educational / informative.
- L2 calm, relaxing, cosy, no hurry.
- L3 true to life, realistic, detailed simulation. B = says that they brew / have brewed / work in a brewery or bar trade with own brewing.
- L4 does not drink or does not like beer, yet enjoys it. ND = says they do not drink/like beer (any).
- L5 free mixing, experiments, own recipes.
- L6 the product looks good: liquid, foam, bottle, glass; or it makes thirsty (then also TH).
- L7 hitting the goal, feeling of success, satisfying.
- L8 own name, label, bottle, glass, show shelf.
- L9 magazine, jobs, articles, Brewpedia, story letters as content.
- L10 dull work left out / shortened, time can be sped up.
- L11 cannot really fail, mistakes cheap.
- L12 furnishing the house.
- L13 time flies, cannot stop, addictive.
- L14 brings to the real hobby (started, returned, wants to start, bought a kit).
- L15 price fair / worth it in a sale.
- L16 Steam Deck / weak machine / runs well.
- New candidates: G looks of the game in general (graphics, house, mood); V variety (many ingredients, styles, tools); TU good lesson, easy to enter; DEV praise for the studio's care or repairs; SND music/sound; POT good idea / potential; REC recommends or likes it without a reason; C controls good.
- X = only a joke, groan or remark, no praise and no complaint.
- Added while reading: TH = looking/playing makes thirsty (point 8-6 is counted as L6 or TH); SUB = plays because they cannot brew at home; OTH = wishes for other drinks (wine, whisky, cider, soda); TP = tap gives no water; SALE = advises to buy only in a sale; PATCH = a patch made it worse; MOD = closed to modders; MODN = neutral word on modding; STORY = likes the story; POL = dislikes political posters; GN = finds it ugly; O = other; PN = "bad" without a reason.
- D10 also when finished work earns too little or ingredients without end make it pointless; D9 also when tokens run out or a needed thing cannot be had.
- L14 also when the review says that the game wakes the wish to brew at home, in the writer or in others.
- DMP = wishes for playing together. ND without L4 = says that they hardly drink, but does not say that they enjoy the making.
- SD = names the Steam Deck (part of L16). D1d = says that the game is NOT abandoned but finished. PATCH = a patch made it worse. PS = the sound of a pump or another tool never stops (part of D2e where a pump, cooler or tube is named). MODP = thanks for mod support.
- D19 also when lager or lagering is asked for by name (the missing cold method itself is D11).
- G counts looks and mood of the house and of the graphics in general; praise of the drink alone is L6.
- D4 without T where only a timer is missed; T alone is not in the figure of 09-4.

## After the reading
Word lists in many languages (`words.py`, `ctx.py`) were laid over all 1,185 texts for every point with fewer than about 60 reviews and for price, calm, idea/potential, waiting, controls, measuring, support, sounds, look, lesson and small comforts; every hit without the code was read and the codes mended. The files for the counting are `codes-neg.tsv`, `codes-pos.tsv` and `codes-short.tsv` (M numbers); `count.py` writes `_work/counts.md`, `build.py` puts the figures into 08 and 09 from `tpl/`, `quotes.py` tests that every review cited or quoted in a point carries its code.
