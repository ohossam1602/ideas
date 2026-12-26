import os, io, sys

base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
texts = {}
bad = []


def rep(f, old, new):
    if f not in texts:
        with open(os.path.join(base, f), encoding='utf-8', newline='') as h:
            texts[f] = h.read()
    n = texts[f].count(old)
    if n != 1:
        bad.append((f, n, old[:80]))
    else:
        texts[f] = texts[f].replace(old, new)


# 08: reasons from the players; the writers' reading stays, marked as a guess
f = '08-what-players-liked.md'
why = {
    'the player decides when a day ends, so stopping never feels like losing.':
        'nothing punishes you: requests have no time limit, so days spent on other things cost nothing (P58), and lost progress hardly hurts (P280).',
    'each small job (one plant watered) makes the picture prettier at once.':
        'the look is a pleasure in itself: one player likens it to walking through a Studio Ghibli film and never tires of it (P122); the painterly style makes every flower look unique (P1041).',
    'weeding becomes a kindness for somebody. The sad theme gives weight without danger.':
        'the story and its requests give the yard work a purpose (P75).',
    'trying costs nothing, so people who think they are not good at gardens dare to design.':
        'a wrong spot costs nothing: dig the plant up, get its seed back and plant it again (P333).',
    'short, medium and long goals overlap; the end of one is the middle of another.':
        'there is always one more task, purchase or discovery waiting (P901, P696).',
    'a surprise that you can see from across the garden, with a place in a book waiting for it.':
        'a new colour shows itself among the plants with sparks of light (P217), so every new day can bring a surprise (P1199, translated).',
    'people leave the game running while they do other things.':
        'true sounds pull the player in (P918, translated); rain heard from the hut, with insects chirping, feels far from the city and its worries (P913, translated).',
    'the reward is an event, not a changed picture next morning.':
        'growth is much quicker than in life, so the result of work and planning shows at once (P678).',
    'a smile between two jobs, and the best material for sharing.':
        'small extras such as a cat to pet tell players that the game was made with love (P114), and a purring cat is company while they sort (P441).',
    'slow hands, soft sounds, clear small results, no bad ending.':
        'it asks for little thought after a tiring working day (P891, translated) and helps people feel grounded (P1176).',
    'in a world without walking people the voice is the only human presence.':
        'voices for most main characters give them personality and are felt to be rare (P114); the London English is warm and easy on the ear (P1100, translated).',
    'you do the job by hand first, get tired of it, and then buy the end of it. That feels like a promotion.':
        'each new tool helps and keeps players motivated (P453).',
}
for old, new in why.items():
    rep(f, '- **Why (guess):** ' + old, '- **Why:** ' + new + ' **Guess:** ' + old)
rep(f, '| 16 | A whole game for one price | about 13 |',
    '| 16 | A whole game for one price | 2 say it outright; about 10 more call it worth its price |')
rep(f, 'about 13 positive reviews call the game worth its price or are glad that nothing more is asked (word search in several languages, the hits read; rough). The point about extra payments is seldom made, but clear: people came from phone games.',
    'seldom said outright. 2 reviews are glad that nothing more is asked (P414, P922); about 10 more call the game worth its price or good value, some of them at a sale price (word search in several languages, the hits read; rough). The two came from phone games:')

# 09
f = '09-what-players-disliked.md'
rep(f, '- **Why (guess):** luck is lovely when it is a bonus and hateful when it is a gate.',
    '- **Why:** luck may be welcome as a bonus, but as a lock on progress it turns a calm game into a frustrating one (N122, N363).')
rep(f, '- **Why:** never fully explained by the makers. They added cloud saves in March and safety copies in June 2024.',
    '- **Why:** one player retells a developer\'s forum answer of April 2024: a save gets damaged between saving and the upload to Steam Cloud and cannot be restored (N396). Cloud saves came in March and safety copies in June 2024, yet losses are still reported.')
rep(f, '- **Reason:** the order counts flowers standing in your own soil, all at the same time, and the one plant limit is already used up, so the only way is to tear out your own design (N356; N387, translated).',
    '') if False else None
rep(f, '- **Why:** the order counts flowers standing in your own soil, all at the same time, and the one plant limit is already used up, so the only way is to tear out your own design (N356; N387, translated).',
    '- **Why:** the order counts plants in your own soil and the one plant limit is already used up, so you must refuse it or tear out part of your design (N356; N387, translated).')
rep(f, 'quests of the wrong season that cannot be cleared (N268), a lost save (N396).',
    'quests of the wrong season that cannot be cleared (N268), a lost save (N396). One player passes on another\'s claim that the company lost the licence and can no longer change the game (P925; unconfirmed, no official word found).')

# 03: each pace claim with its own source
rep('03-progression-and-economy.md', '1. A gap of about a week or more between the hose and the board: you own everything and nothing happens (N406, N366, N37).',
    '1. Stretches with nothing new: about a week with nothing to do before the man appears who opens the way to the bridge (N406); ten days without a new story task by day 20 (N366); days with no story at all, only the same requests from neighbours (N37).')

# translated screen text of picture 084: at most two sentences
long_q = '(Chinese text: "Hi, how are you? ... you can hear me! ... Don\'t worry, I\'m friendly.")'
short_q = '(Chinese text, translated: Robin greets you, is surprised that you can hear, and says "Don\'t worry, I\'m friendly.")'
rep('images/index.md', long_q, short_q)
rep('_work/keep.txt', long_q, short_q)

if bad:
    for b in bad:
        print('NOT APPLIED', b)
    print('nothing written')
    sys.exit(1)
for f, t in texts.items():
    with open(os.path.join(base, f), 'w', encoding='utf-8', newline='') as h:
        h.write(t)
print('written', len(texts), 'files')
