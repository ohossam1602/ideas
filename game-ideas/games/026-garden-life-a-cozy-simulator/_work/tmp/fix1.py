import os, io, sys

base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
edits = []


def rep(f, old, new):
    edits.append((f, old, new))


# 00 overview
f = '00-overview.md'
rep(f, '| Steam; Wikipedia list of Nacon games; nintendoeverything |',
    '| Steam; Wikipedia list of Nacon games; nintendoeverything; perfectly-nintendo (Japan) |')
rep(f, 'About 20 to 25 hours for the story, 25 to 37 hours for everything (details below)',
    'About 20 to 25 hours for the story; for everything 28 hours (HowLongToBeat), single players 18 to 82 hours (details below)')
rep(f, ', 37.6 h (P891)', '')
rep(f, '25 to 78 later', 'about 20 to 78 later')
rep(f, 'One figure loves magic, there are frogs with wizard hats, and one portrait has a card in the breast pocket: **not for ours**.',
    'One figure loves magic, there are frogs with wizard hats, one portrait has a card in the breast pocket, and the paid Eco-friendly Decoration Set holds two fairy objects (a tea kettle fairy house and "Eco Fairy Lights", which the store calls a hideout for "magical garden buddies"): **not for ours**.')
rep(f, 'funny gardener hats instead of wizard hats, a pressed flower instead of the card)',
    'funny gardener hats instead of wizard hats, a pressed flower instead of the card, a bird or hedgehog house from an old kettle and small solar lamps in cut bottles instead of the fairy objects)')

# 01 gameplay
rep('01-gameplay.md', 'Some flowers bring more outside their season (FAQ; P918).',
    'The price of some bouquets changes with the season; which way is not stated (official FAQ; P918 writes of more or less money).')

# 02 content
rep('02-content.md', 'tea kettle fairy house, fairy lights made of plastic bottles (Steam page).',
    'tea kettle fairy house (**not for ours**: a fairy object; a bird house or hedgehog house made from an old kettle does the same) and Eco Fairy Lights, which the store calls "A charming hideout for your magical garden buddies crafted from upcycled plastic bottles." (**not for ours** either; small solar lamps in cut bottles instead) (Steam page).')

# 03 progression and economy
f = '03-progression-and-economy.md'
rep(f, '| 78 | Still no pink tulip although more than 30 tulips stand in the garden | Steam discussion on pink tulips |',
    '| 75 | Still no pink tulip although more than 30 tulips stand in the garden | Steam discussion on pink tulips |\n'
    '| about 78 | The first pink tulip at last (same player) | the same post |\n'
    '| 80 | Greenhouse opened (same player) | the same post |')
rep(f, '2. Waiting for the colours of Frank\'s order: "more than 40 days" (P891, translated), 35 days for one pink tulip (P1166), almost a full year (N361).\n'
       '3. About 70 days "of doing the exact same thing" for the colours of the statues (P477).\n'
       '4. After the end',
    '2. Waiting for colours that an order needs: "more than 40 days" for Frank\'s greenhouse order (P891, translated), 35 days for one pink tulip (P1166), almost a full year (N361), and about 70 days "of doing the exact same thing" for three colours of an important quest (quest not named; the review speaks of rose, tulip and hydrangea colours, P477).\n'
    '3. After the end')
rep(f, 'A slot with 4 pink hellebore bouquets shows "Price 360", which is 4 times the 90 of one hellebore bouquet in the price list below (`049-selling-stall-window.jpg`)',
    'A slot with 4 pink hellebore bouquets shows "Price 360" (`049-selling-stall-window.jpg`). The screen does not say whether that is for one bouquet or for all four. **Guess:** all four at 90 each; the price list below gives 90 for a dark purple hellebore bouquet and has no pink one')
rep(f, '| Season effect | Some flowers bring more when they are out of season | Official FAQ; P918. No list found |',
    '| Season effect | The price of certain bouquets changes with the season; which way, and by how much, is not stated (one player writes of more or less money) | Official FAQ; P918. No list found |')
rep(f, 'Everything a story player must pay is hose, bridge and rubble: 13,500 florins (own sum). With 2,500 florins a day this is earned in five to six days.',
    'What a story player must pay, as far as prices are known: hose (1,500), the seeds of all 20 kinds (610 together, N121; the plant book is on Robin\'s list), bridge (5,000) and rubble (7,000), in all 14,110 florins (own sum). On top come the materials for the large garlands and flower ladders of Frank\'s order, which the shop sells (P1020; price not found). With 2,500 florins a day the known sum is earned in five to six days.')

# 05 story and characters
f = '05-story-and-characters.md'
rep(f, 'I didn\'t bring it up because I didn\'t want you to feel pressured into it, but thanks. It\'ll mean a lot to Laurie." (`057-jasmine-speaks-in-a-bubble.jpg`)',
    'I didn\'t bring it up because I didn\'t want you to feel pressured into it, but thanks." She adds that it will mean a lot to Laurie (`057-jasmine-speaks-in-a-bubble.jpg`).')
rep(f, 'frogs with straw and rain hats |\n',
    'frogs with straw and rain hats |\n'
    '| Two fairy objects in the paid Eco-friendly Decoration Set: a tea kettle fairy house, and Eco Fairy Lights, a hideout for "magical garden buddies" (Steam page) | **not for ours** | A bird house or hedgehog house made from an old kettle; small solar lamps in cut bottles |\n')

# 07 controls
rep('07-controls-and-interface.md', 'Touch control: does not exist.',
    'Touch control: not found (the Nintendo store page, the Switch patch notes and the reviews we read name none). One early player reports that on Steam Deck only the touch screen or an added controller worked, not the built-in controls (P51).')

# 08 liked
f = '08-what-players-liked.md'
rep(f, '| 15 | A garden for people without one | about 17 |\n',
    '| 15 | A garden for people without one | about 17 |\n'
    '| 16 | A whole game for one price | about 13 |\n')
rep(f, '- **How often:** about 33, nearly all in 2024; several people changed a bad review into a good one.\n',
    '- **How often:** about 33, nearly all in 2024; several people changed a bad review into a good one.\n'
    '- **Why it works:** players saw their own complaint answered and acted on: the makers wrote back within a day, in one case came back two months later to say the plant limit would change (P235), and fixed a reported fault within hours (P311).\n')
rep(f, '- **How often:** about 20.\n- **Quotes:** "it does encourage you',
    '- **How often:** about 20.\n'
    '- **Why it works:** the knowledge is of use outside the game: it helps with the player\'s own garden (P5; P28, translated) and puts names to flowers seen many times before (P453).\n'
    '- **Quotes:** "it does encourage you')
rep(f, '- **How often:** about 17.\n',
    '- **How often:** about 17.\n'
    '- **Why it works:** the game stands in for what life does not give them: room (P223, P909), time (P1054), the right season (P1176) or a hand for plants (P453; P191, translated).\n')
rep(f, '- **How often:** seldom said, but clear: people came from phone games.',
    '- **How often:** about 13 positive reviews call the game worth its price or are glad that nothing more is asked (word search in several languages, rough). The point about extra payments is seldom made, but clear: people came from phone games.')
rep(f, '"It\'s what I always want out of mobile games but then they ask for money and 18 rounds of solitaire. This is just the game." (P414).\n',
    '"It\'s what I always want out of mobile games but then they ask for money and 18 rounds of solitaire. This is just the game." (P414).\n'
    '- **Why it works:** for players who know free phone games, the asking for money had spoiled the fun; one payment up front leaves only the game (P922, P414).\n')

# 09 disliked
f = '09-what-players-disliked.md'
rep(f, '- **Reason:** walking people are expensive.',
    '- **Reason (guess):** walking people are expensive to make.')
rep(f, '- **How often:** about 20 reviews; about as many like it that plants never die in winter.\n',
    '- **How often:** about 20 reviews; about as many like it that plants never die in winter.\n'
    '- **Reason:** players know that a real garden changes with the year and expected new flowers or new care; here the season changes shop goods, looks and some prices, not the growing (N188, N313, N332).\n')
rep(f, '- **How often:** about 18 reviews.\n',
    '- **How often:** about 18 reviews.\n'
    '- **Reason:** its door needs Frank\'s order with rare colours, so when it opens the land is full and the colours are found, and nothing is left to use it for (N241, P77, P398).\n')
rep(f, 'so many players dig them up again.\n- **How often:** about 20 reviews.\n',
    'so many players dig them up again.\n- **How often:** about 20 reviews.\n'
    '- **Reason:** the order counts flowers standing in your own soil, all at the same time, and the one plant limit is already used up, so the only way is to tear out your own design (N356; N387, translated).\n')
rep(f, '- **How often:** about 50 reviews.\n- **Quotes:** "turned my fairly powerful PC',
    '- **How often:** about 50 reviews.\n'
    '- **Reason:** one player names it: the game builds every single branch, which allows the fine cutting but is hard on the computer (P861); the fuller the garden grows, the more it stutters (N263).\n'
    '- **Quotes:** "turned my fairly powerful PC')
rep(f, '- **How often:** about 36 reviews.\n- **Quotes:** "1st person',
    '- **How often:** about 36 reviews.\n'
    '- **Reason:** players blame a view that is only first person (N383, P522), a narrow field of view with uneven pictures (N261) and a very quick camera (N272; P1157, translated); switching the blur off did not help everyone (N248).\n'
    '- **Quotes:** "1st person')
rep(f, '- **How often:** about 57 reviews.\n',
    '- **How often:** about 57 reviews.\n'
    '- **Reason:** set against the price, players find too little in it: few kinds of flowers that mostly differ in colour (N7, translated), a simple game (N33) and faults on top (N263).\n')
rep(f, '- **How often:** about 15 reviews.\n- **Quotes:** "The game is completely abandoned',
    '- **How often:** about 15 reviews.\n'
    '- **Reason:** players who meet a fault that stops them find no patch coming: quests of the wrong season that cannot be cleared (N268), a lost save (N396, translated).\n'
    '- **Quotes:** "The game is completely abandoned')
rep(f, '- **How often:** about 15 reviews; others love the speed.\n',
    '- **How often:** about 15 reviews; others love the speed.\n'
    '- **Reason:** speed takes away the waiting and upsets the rest: money and tools arrive within days, so nothing is left to work for (P533, N173), and the stores overflow (N131, translated).\n')
rep(f, '- **How often:** about 10 reviews.\n- **Quotes:** "the npcs that talk',
    '- **How often:** about 10 reviews.\n'
    '- **Reason:** the talk takes over the screen in the middle of the work, although the words are already read out loud (N56, P205), and the long ways are walked with no faster step (N377, P1168).\n'
    '- **Quotes:** "the npcs that talk')

# 11 ours
f = '11-how-ours-could-be-better.md'
rep(f, 'unmarried partners, a playing card in a pocket. Our own choice:',
    'unmarried partners, a playing card in a pocket, the two fairy objects of the paid Eco-friendly set. Our own choice:')
rep(f, 'a married couple; a pressed flower in the pocket |',
    'a married couple; a pressed flower in the pocket; a kettle bird or hedgehog house and solar lamps in cut bottles |')

# images index
rep('images/index.md', 'a stack of 4 pink hellebore bouquets for 360 florins',
    'a stack of 4 pink hellebore bouquets with "Price 360" (for one or for all four: not shown)')

# apply: every old text must occur exactly once
texts = {}
bad = []
for f, old, new in edits:
    if f not in texts:
        with open(os.path.join(base, f), encoding='utf-8', newline='') as h:
            texts[f] = h.read()
    n = texts[f].count(old)
    if n != 1:
        bad.append((f, n, old[:90]))
        continue
    texts[f] = texts[f].replace(old, new)
if bad:
    for b in bad:
        print('NOT APPLIED', b)
    print('nothing written')
    sys.exit(1)
for f, t in texts.items():
    with open(os.path.join(base, f), 'w', encoding='utf-8', newline='') as h:
        h.write(t)
print('applied', len(edits), 'edits in', len(texts), 'files')
