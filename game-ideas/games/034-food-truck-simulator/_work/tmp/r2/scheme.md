# Coding scheme of the second repair (2026-12-26)

Basis: all 1,353 reviews in `_work/reviews/raw.jsonl` (425 negative, 928 positive), each read in full, in its own language.
The 146 short ones have no number there; here they are called NS1 to NS17 and PS1 to PS129 in the order of raw.jsonl.
One line per review in `codes-neg.tsv` and `codes-pos.tsv`: number, codes, remark. A question mark behind a code = doubtful, not counted, listed apart.
Every review counts as one, also a word-for-word double (only one pair exists: N204 and P739).
A code is given only when the writer says the thing himself as praise (l) or as a complaint (d); a neutral mention or a wish is no complaint, wishes have codes of their own (w).

## Complaints (same codes in negative and positive reviews)

| Code | Meaning | Point |
|---|---|---|
| d1 | the sushi small games: number cutting, rolling, keys that don't react, fixed cut | 09-1 |
| d1g | sushi hated or blamed without naming the small game | 09-1, apart |
| d1k | of these: the number keys are the trouble (French or other keyboards, number block, keys not free) | 09-1, 09-12 |
| d2 | slow or jerky picture, bad optimisation, heat, long loading | 09-2 |
| d3s | a fault that stops the game: quest or step blocked, thing stuck for good, lost save, restart needed | 09-3 |
| d3c | crash or freeze of the whole game | 09-3 |
| d3b | other faults, or "buggy" without saying more | 09-3, apart |
| d4r | repetitive, monotonous, boring after a while | 09-4 |
| d4c | too short, too little content, few dishes, nothing to do after the story | 09-4 |
| d5 | left alone by the studio, no more updates, studio busy with other games | 09-5 |
| d6 | driving: handling, slowness, too much of it, traffic, falling truck | 09-6 |
| d7 | cutting apart from sushi: result ignores the cut, imprecise, tedious | 09-7 |
| d8 | led by the hand too long, forced tutorial or story, nothing can be skipped | 09-8 |
| d9 | only one thing at a time in the hand, tray late or useless | 09-9 |
| d10 | storage, shopping, throwing away | 09-10 |
| d11 | rush, too little time, stress as a complaint | 09-11 |
| d12a | keys can't be changed or fail, keyboard layout, left hand, number block, gamepad support | 09-12 |
| d12b | controls or handling clumsy in general (picking up, putting down, aiming) | 09-12, apart |
| d13 | no saving when wanted | 09-13 |
| d14 | no time to prepare before the guests come | 09-14 |
| d15 | food spoils too fast, spoiling itself disliked | 09-15 |
| d16 | language missing, broken or badly translated | 09-16 |
| d17 | noise: volume, ringing, repeated lines, unpleasant sounds | 09-17 |
| d18 | achievements don't come | 09-18 |
| d19 | sushi or a Japanese style in the Chinese quarter, mixing of cultures | 09-19 |
| d20 | upgrades without effect, money without use, too easy to get rich | 09-20 |
| d21 | one wrong click costs the dish, nothing can be taken back | 09-21 |
| d22 | guests stand and don't order, or don't come | 09-22 |
| d23 | looks: dated, ugly, blurred, bad models | 09-24 |
| d24 | not worth the price (d24s = advises to wait for a sale) | part C, Price |
| d25 | voices, figures, story disliked | 09-25 |
| d26 | motion sickness, headache | part C |
| d28 | side jobs or other small games disliked (lock, password, washing) | part C |
| d27 | no consequences, too easy | part C |
| d30 | menu can't be chosen, orders can't be refused, guests order what is not wanted | 09-26, 08-13 |
| d31 | unfinished, early-access feeling, released too early, worse than promised or than the demo | 09-23 |
| d32 | cleaning, oil, gas as a chore | - |
| d33 | too many kinds of food at once | - |
| d36 | too little freedom: fixed places, can't leave the truck, kitchen can't be arranged | part C |
| d37 | day, opening hours or shift too short, driving and shopping eat the day | part C |
| d38 | Halloween decoration stays on | part C |
| d39 | too little explained | part C |
| d40 | laborious, too many small steps, like a second job | part C |
| d41 | competition or game too hard | - |

## Praise

| Code | Meaning | Point |
|---|---|---|
| l1 | the cooking or serving itself, the loop, several things at once | 08-1 |
| l1f | fun, good, addictive in general, cooking not named | 08-1, apart |
| l2 | relaxing, calm, cosy, chill by a direct word | 08-2 |
| l2n | less calm than hoped | 08-2 |
| l3 | story, figures, voices (l3v = voices) | 08-3 |
| l4 | challenge or pressure liked | 08-4 |
| l5 | the team or its updates praised (l5u = the updates made the game clearly better) | 08-5 |
| l6 | making the truck (or garage) one's own | 08-6 |
| l7 | side jobs, change of tasks | 08-7 |
| l7v | varied in general or many dishes, no side job named | 08-7, apart |
| l8 | open city, exploring, hidden things | 08-8 |
| l9 | running people over, wild driving, physics as fun | 08-9 |
| l9d | driving as such liked | 08-9 |
| l10 | music, radio | 08-10 |
| l11 | sister game named (l11r = as a reason to like this one; l11b = named as the better game) | 08-11 |
| l12 | real steps, realism, detail | 08-12 |
| l13 | own menu or free mode praised (l13w = wished) | 08-13 |
| l14 | the teaching liked | 08-14 |
| l15 | helps with ADHD, sickness, a hard time | 08-15 |
| l16 | looks, places, mood praised | 08-16 |
| l17 | worth its price | 08-19 |
| l18 | runs well, no faults met, or repaired | 08-17 |
| l19 | building up the business, upgrades, managing | 08-18 |
| l20 | humour | - |
| l21 | makes hungry | - |
| l22 | the sushi game liked | 09-1 |
| l23 | the cutting liked | - |
| cook | works or worked in a kitchen | 08-12 |
| pot | "has potential", hope for updates | - |

## Wishes and facts

w1 more dishes, w2 drinks, w3 two or more players, w4 route line, w5 staff or automation, w6 difficulty or time setting, w7 own recipes, w8 other trucks, w9 horn, w10 other. ref = says that the game was given back.

## Rules used while coding

- `-` = no code (a sign, a joke, a list of facts). A question mark = doubtful, listed apart, never in a figure. Reviews that only tick boxes give doubtful codes at most.
- Generic praise ("good game", "fun", "addictive") is l1f; l1 only when cooking, serving or the loop itself is praised.
- l2 only with a direct word (relaxing, chill, cosy, unwind, leisure game, clear the mind).
- d1 when the cutting or rolling of sushi is named, d1g when sushi is blamed without that. d1k is given beside d1 when keys, number block or keyboard layout are the trouble.
- d9 = one thing at a time in the hand; throwing away one by one is d10.
- l5u = the writer says that updates made the game clearly better.
- After the reading every code was tested with a word search in all languages: each hit without the code was read again.
