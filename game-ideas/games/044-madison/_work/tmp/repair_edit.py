# Repair edits for check 044-1. Every replacement must hit exactly once, else nothing is written.
import sys

BASE = 'D:/Omar Games/games/044-madison/'
cache = {}
errors = []


def load(f):
    if f not in cache:
        with open(BASE + f, encoding='utf-8', newline='') as h:
            cache[f] = h.read()
    return cache[f]


def rep(f, old, new):
    t = load(f)
    n = t.count(old)
    if n != 1:
        errors.append('%s: %d hits for %r' % (f, n, old[:100]))
        return
    cache[f] = t.replace(old, new)


def _find(f, prefix):
    lines = load(f).split('\n')
    idx = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    if len(idx) != 1:
        errors.append('%s: %d lines start with %r' % (f, len(idx), prefix[:100]))
        return lines, None
    return lines, idx[0]


def line(f, prefix, new):
    lines, i = _find(f, prefix)
    if i is None:
        return
    lines[i] = new
    cache[f] = '\n'.join(lines)


def after(f, prefix, new):
    lines, i = _find(f, prefix)
    if i is None:
        return
    lines[i + 1:i + 1] = [new]
    cache[f] = '\n'.join(lines)


def delete(f, prefix):
    lines, i = _find(f, prefix)
    if i is None:
        return
    del lines[i]
    cache[f] = '\n'.join(lines)


# ---------------- 00
F = '00-overview.md'
line(F, '| Possessed Camera (add-on, 0.99 USD)',
     '| Possessed Camera (add-on, 1.99 USD; 1.29 in the winter sale) | Seven looks for the camera, no effect on play | Steam 1949860, US page |')
rep(F, 'about 150 of the 1,433 player reviews read for this manual compare it with P.T. or Visage.',
    'about 170 of the 1,433 player reviews read for this manual name P.T. or Visage (125 positive, 45 negative).')

# ---------------- 01
F = '01-gameplay.md'
line(F, '| Father | First room', '| Father | First room, behind the door | Bangs and shouts; a voice only | Leaving through the boarded opening | No |')
rep(F, 'This is the only list of tasks (`065-notebook-tik-tok-and-safe.jpg`).',
    'This is the only list of tasks (`065-notebook-tik-tok-and-safe.jpg`). The drawings show a thing or a place, not how a puzzle works; one buyer complains that "the notes you take have NOTHING to do with puzzles in the game" (N76).')
line(F, '- **Papers:**', '- **Papers:** three clippings, a diary, ritual pages, a poem for the weights.')

physics = """## Physics and loose things

- **Doors and drawers are where the player moves things by hand:** they are grabbed and pulled with a wide movement of mouse or stick, not clicked open. In VR the hand grabs the latch or knob and pulls or pushes, and a slight nudge with either hand shuts it again (UploadVR).
- **Things in the hand** are picked up, held large, turned, zoomed and kept in the pockets. Nothing can be dropped or thrown away (GamesRadar). In VR they are put away by flinging them over the shoulder (UploadVR).
- **Set pieces answer only where the game wants them to:** the television turns on its post, the blanket comes off, the hammer takes the boards down, a shovel breaks on the well, and crowbar, bolt cutters and saw open their own locks (GamesRadar; Knoef). The hammer pulls nails but will not pry up a loose floorboard (Inverse).
- **Pushing, throwing or knocking things over** as the player likes: not found in the walkthroughs, press reviews and player reviews we read. What falls or crashes does so by itself, as a fright: a tin bucket falls over (NME, quoted in Wikipedia), things drop to the floor (XboxEra).
- **No crouching on a flat screen:** "there's no way to bend over or crouch to pick stuff up" (N139).
- Dread Central (2021) writes that "A whole new collision system" made the game far more interactive than the demo of 2017.
"""
rep(F, '## What is drawn anew for each run', physics + '\n## What is drawn anew for each run')

rep(F, '| Places of keys, tapes, documents (one player reports items in new places, N155) |',
    '| Places of keys, tapes, documents (both full walkthroughs name the same ones; a note in Knoef claims that these change too: 02, section 12) |')

line(F, '| 6 | At the end stands', '| 6 | At the end stands something under a checked blanket that was not there before. The player has to pull it off himself (`005-hallway-covered-shape.jpg`). This first pull unlocks the door left of the crawlspace, the gift room (GamesRadar; Knoef) | You start the fright yourself, and it opens the way |')
line(F, '| 7 | Next door', '| 7 | In the gift room: a present on a chair, candles, an oval portrait on the wall, a gramophone, a small locked hatch (`006-gift-box-on-chair.jpg`). In the box: the camera. The player also takes the portrait off the wall | The last lock of the game is seen in the first minutes |')
line(F, '| 8 | The door locks', '| 8 | The door locks. First photo: flash, black picture, shake; the light bulb above the gift has become a noose (GamesRadar; Knoef has the chair photographed) and the door opens | A photo changes the world |')
after(F, '| 8 | The door locks', '| 9 | In the hallway the blanket shape is back, and the player pulls it off a second time. Then he clicks the empty place on the wall above a small table, where a picture should hang: the portrait needs a nail (GamesRadar; Knoef) | An empty place names the missing thing |')
line(F, '| 10 | The shape is back', '| 10 | The shape is back a third time. Under the blanket now stands a stopped grandfather clock; a nail in its face holds the hand. The player pulls it out (GamesRadar; Knoef) | Repetition with a difference |')
line(F, '| 11 | Nail and portrait', '| 11 | Nail and portrait on the wall, photo of the hung portrait: the missing door stands behind him | First complete puzzle: item, place, photo |')
line(F, '| 12 | The gramophone', '| 12 | Back in the gift room, a drawer under the gramophone holds the Study Key, which unlocks the new door (GamesRadar) | Search again after a change |')

# ---------------- 02
F = '02-content.md'
rep(F, 'Most hated single puzzle (09-13)', 'Much disliked, like the mazes (09-13)')
rep(F, '"after one walk" says a Chinese player (P40)', '"after one walk" says a Chinese player (P40, our translation)')
after(F, '| Gramophones | Six (Knoef)',
      "| Places of items between runs | The same in both full walkthroughs, for example the heart key in the attic and the first triangular key by the stove (GamesRadar; Knoef's own steps) | \"location of items, and where items are found\" change every playthrough (Knoef, note at the start) |")

# ---------------- 03
F = '03-progression-and-economy.md'
line(F, '| Front door |', "| Front door of the grandparents' house, behind the piano | Yes, blocked by the piano (Knoef); by our sketch in 02 from chapter 5 (guess) | Generator off, doorbell | Morgue, Clock Key, digit 2 |")
rep(F, 'Blue Knees is praised in about 83 positive reviews', 'about 74 positive reviews name Blue Knees, most of them warmly')
line(F, '| MADiSON VR |', '| MADiSON VR | 34.99 USD, separate game | 22.74 USD on Steam (US page), 17.49 USD on PlayStation (2026-12-25); bundle of both on Steam |')
line(F, '| Possessed Camera, seven looks |', '| Possessed Camera, seven looks | 1.99 USD | -50 % October 2026; 1.29 USD on 2026-12-25 (Steam, US page) |')
rep(F, 'looks cost under a dollar', 'looks cost two dollars')
rep(F, 'the player cannot tell "not yet" from "I have missed something" (09-1).',
    'the player cannot tell whether a lock is simply not due yet or he has missed something (09-1).')
rep(F, 'mark them in the player\'s own notes as "seen, not yet possible".',
    "mark them in the player's own notes as seen but not yet possible.")

# ---------------- 04
F = '04-art-and-look.md'
line(F, '| PC | 150 to 400', "| PC | Before release, on review builds: 150 to 400 pictures a second, 100 to 300 after a patch, and the last patch before release broke the reviewer's copy (XboxEra). For the released game the sources disagree: capped at 60 until October 2023 (the maker, Steam news); a lock at about 50 (N157), which for movement and physics stays whatever the counter shows (N150), both in October 2022; almost 200 on Ultra in an undated later edit of a review of July 2022 (P30). A GTX 1650 is enough (P315) | XboxEra; Steam news; N150; N157; P30; P315 |")
for phrase in ('I should not be here', 'Something was changed', 'It is far, but it looks at me', 'Where is the wall?', 'I am losing my mind', 'I am losing my sight'):
    rep(F, '| "%s" |' % phrase, '| %s |' % phrase)

# ---------------- 05
F = '05-story-and-characters.md'
rep(F, 'About 83 of 992 positive reviews name him.', 'About 74 of 992 positive reviews name him.')

# ---------------- 06
F = '06-sound-and-music.md'
rep(F, 'Praised where named: "sparsely used, just as captivating" (Game Rant)',
    'Praised: "The other voice actors, though sparsely used, are just as captivating in their delivery." (Game Rant)')
rep(F, '"Superb sound design!", "Sometimes silence is just as terrifying!!!" (P18)', '"Superb sound design!" (P18)')
rep(F, "| Repeated noises in about 22, Luca's voice or breath in about 19 of 441 negative reviews |",
    "| Repeated noises in about 22, Luca's voice or breath in about 19 of 441 negative reviews; a friendly buyer too: \"These sounds lost their effect as they played so much!\" (P18) |")
rep(F, 'The same comes from TechRadar, Rely on Horror, COGconnected, NextGen, NME and XboxEra ("after the 400th time").',
    'TechRadar, NextGen, NME and XboxEra ("after the 400th time") report the same repeats; for Rely on Horror the noises soon turn into mere background, and COGconnected finds many tied to nothing.')

# ---------------- 07
F = '07-controls-and-interface.md'
rep(F, 'Whether keys can be changed freely was not found.',
    'On PC neither keys nor controller buttons can be remapped; mouse sensitivity and up-and-down look can be set (PCGamingWiki).')
line(F, '| Volume |', '| Volume | Master volume only. In 2023 one player says the single bar has "zero effect"; separate ones were still missed in July 2025, and PCGamingWiki says "Master only" (entry without a date, so it may be older than the update of October 2026) | PCGamingWiki; N202; N350 |')
after(F, '- Only automatic, at fixed points', r'- **Where the save lies on PC:** `%USERPROFILE%\AppData\LocalLow\BLOODIOUS GAMES LLC\MADiSON\Data\`; the settings lie in the same folder as `.dat` files. Steam Cloud and GOG Galaxy copy the saves (PCGamingWiki).')
rep(F, '| Hearing | Subtitles for speech; no sign for sounds found, though statues, tunnels and Blue Knees are solved by ear |',
    '| Hearing | Subtitles for speech, no closed captions for sounds (PCGamingWiki), though statues, tunnels and Blue Knees are solved by ear |')
rep(F, 'depend on telling colours apart; no aid found.', 'depend on telling colours apart; there is no colour-blind setting (PCGamingWiki).')

# ---------------- 08
F = '08-what-players-liked.md'
rep(F, '**Basis.** 992 positive Steam reviews with text, all read (',
    '**Basis.** 992 positive Steam reviews with text, a sample of the 3,118 positive ones (the most helpful from ten periods), all read (')
rep(F, '| Like P.T. or Visage, as praise | about 135 | 14 % |', '| Like P.T. or Visage, as praise | about 90 | 9 % |')
rep(F, '| Blue Knees by name | about 83 | 8 % |', '| Blue Knees by name | about 74 | 7 % |')
rep(F, '"Sometimes silence is just as terrifying!!!" (P18). "This game makes me regret having ears and eyes." (P724).',
    '"Superb sound design!" (P18). "This game makes me regret having ears and eyes." (P724).')
rep(F, '- **How often:** about 83 name him.', '- **How often:** about 74 name him (word search in all languages, every hit read).')
rep(F, '- **How often:** about 135. In the negative reviews about 29 find Visage better (09-14).',
    '- **How often:** about 90 use one of the two to praise it; 125 of the 992 name one of them at all, the rest neutrally or to say that Madison does not reach them. In the negative reviews about 29 find Visage better (09-14).')

# ---------------- 09
F = '09-what-players-disliked.md'
rep(F, '| few, but one with 725 "helpful" votes (P13) |', '| few; one line in the much upvoted friendly review P13 |')
rep(F, '- **How often:** 3 percent, but P13 with this point was found helpful 725 times.',
    '- **How often:** 3 percent. The friendly review P13, found helpful by 725, has it too, but in one line; the votes are for the whole review.')
rep(F, 'Sounds "like doors closing where there are no doors nearby" (N151).',
    'Sounds "like doors closing where there are no doors nearby" (N151). A friendly buyer on loops of steps, doors and thunder: "These sounds lost their effect as they played so much! Sometimes silence is just as terrifying!!!" (P18).')
rep(F, 'three rolling saves, "jump back to the start of the chapter", and a check',
    'three rolling saves, a jump back to the start of the chapter, and a check')
rep(F, 'an add-on was announced early (N246, in October 2023, says two years before), then again on 26 October 2023 as "arriving very soon", and is now planned for 2027 (Steam news).',
    "the story add-on The Maxwells' Curse was announced on 26 October 2023 as \"arriving very soon\" and is now planned for 2027 (Steam news; the news list shows no earlier announcement, and N427 also says 2023).")
rep(F, '(N246, 20 hours played)', "(N246, 20 hours played; its \"two years ago\" is a later change of a review first posted in October 2023)")

# ---------------- 10
F = '10-similar-games.md'
rep(F, ' Prices are what the Steam shop showed on our computer; they differ from country to country.', '')
rep(F, 'Players often name it as the more frightening one (N315).',
    'Only four of our 1,433 review texts speak of it: three negative ones call it scarier or better (N275, N315, N321), one counts it with Madison and Visage among the three best (P602).')
line(F, '- **Worth learning:** Madison has a generator', "- **Worth learning:** Madison's generator is only a switch in the chain of puzzles (on after the power cut, off to open the way to the morgue, on again for the clock room); here it is a clock. One resource that runs out gives every walk a reason.")
rep(F, '(The Madison team points out that its camera was in the demo of 2017, before Infliction.)',
    '(In its answer under review N27 the Madison team points out that its camera was in the demo of 2017, before Infliction.)')

# ---------------- 11
F = '11-how-ours-could-be-better.md'
line(F, '- **Nearest relative:** Outer Wilds', "- **Nearest relative:** Outer Wilds, where a moon wanders as soon as nobody observes it (Wikipedia) and a photo of it, kept on the screen while landing, counts as looking (Game Rant's landing guide), and Viewfinder (10). So holding by photo is not new. New is that several pictures go on holding their things while nobody looks at them, and that taking one more sets something free.")
rep(F, '("Who locked this from inside?")', '(*Who locked this from inside?*)')
rep(F, '"Somebody in this family was cut out of every picture. You are the one who held the scissors."',
    '*Somebody in this family was cut out of every picture. You are the one who held the scissors.*')
rep(F, '"saved" is seen on the lamp itself. "Back to the start of this chapter" stands in the menu.',
    '*saved* is seen on the lamp itself. *Back to the start of this chapter* stands in the menu.')
rep(F, 'and answers "no reason to return".', 'and answers the complaint that there is little reason to return.')

# ---------------- 12
F = '12-sources.md'
line(F, '| Steam 1949860 |', '| Steam 1949860 | https://store.steampowered.com/app/1949860/ ; US price from https://store.steampowered.com/app/1949860/?cc=us | Camera looks, price, one picture. Without ?cc=us the shop shows the prices of the reading computer\'s region |')
line(F, '| Steam 2414550 |', '| Steam 2414550 | https://store.steampowered.com/app/2414550/MADiSON_VR/ ; US price from https://store.steampowered.com/app/2414550/?cc=us | VR version: share of good reviews, price, system needs, glasses, picture |')
rep(F, '1,466 fetched, the 1,433 with text read (441 negative, 992 positive)',
    "1,466 fetched, the 1,433 with text read (441 negative, 992 positive); the maker's answers under five of them (the one under N27 is used in 10)")
after(F, '| ESRB |', '| PCGamingWiki | https://www.pcgamingwiki.com/wiki/Madison | Places of saves and settings, no remapping of keys or buttons, master volume only, no captions or colour-blind setting, Steam and GOG cloud saves |')
delete(F, '| https://www.pcgamingwiki.com/wiki/MADiSON |')
after(F, '| Outer Wilds | https://en.wikipedia.org/wiki/Outer_Wilds |', '| Outer Wilds, landing on the moon (Game Rant) | https://gamerant.com/outer-wilds-find-land-quantum-moon/ |')
rep(F, 'whether the update of October 2026 brought a brightness setting or separate volumes (both were still missed by players in 2025).',
    'whether the update of October 2026 brought a brightness setting or separate volumes (both were still missed by players in 2025; PCGamingWiki names a master volume only, without a date).')
after(F, '| Film in Possession Mode |', "| Places of items between runs | Change every run (Knoef's note) | The same in GamesRadar and in Knoef's own steps | Same (guess) |")

if errors:
    print('NOTHING WRITTEN')
    for e in errors:
        print(e)
    sys.exit(1)

for f, t in cache.items():
    with open(BASE + f, 'w', encoding='utf-8', newline='') as h:
        h.write(t)
    print('written', f)
