import glob, sys
sys.stdout.reconfigure(encoding='utf-8')
B = 'D:/Omar Games/games/048-pools/'
E = [
# 00
('00', 'Joni Londén (lead artist and programmer), Sami Lahtinen, Antti Järvinen (head of the studio), Joni Halttunen, plus six composers or sound makers.',
       'Joni Londén (programmer and artist), Sami Lahtinen, Antti Järvinen (programmer and head of the studio) and Joni Halttunen, plus six composers or sound makers.'),
# 01
('01', 'A trail of breadcrumbs: "I was here before"', 'A trail of breadcrumbs that tells you that you were here before'),
('01', 'a fallen chair: "at the chair I went left".', 'a fallen chair: a player can tell himself that he turned left at the chair.'),
('01', '| "I am going to watch a tape" |', '| This is a tape to be watched |'),
('01', '| "I am not alone"; fright, then laughter |', '| Somebody else is here; fright, then laughter |'),
('01', 'The mood changes from "bath" to "what is this place?"', 'The bath turns into a place that nobody can explain'),
('01', 'Jumping into every hole "to see what happens"', 'Jumping into every hole just to see what happens'),
('01', '(UploadVR; guide) | Partly chance |', '(UploadVR; guide). One player writes that the duck behind a corner watches whenever you look away (pictures 008, 044) | Partly chance |'),
('01', 'Later some have moved when you look again, or block the way back (P53, P348) |', 'Later some have moved when you look again, or block the way back (P53, P348; pictures 093, 095) |'),
('01', 'Lies on a sofa in a side room of chapter 6 and stares. Harmless, a joke (guide)', 'Lies on a sofa in a side room of chapter 6 and stares (picture 094). Harmless, a joke (guide)'),
# 02
('02', 'a figure on a toilet, watched by another from a balcony (P366;', 'a figure on a toilet, watched by another from a balcony (093; P366;'),
('02', "corridors whose \"down\" changes at every doorway, after a well-known drawing by M. C. Escher (tropes); a leaning \"gravity hill\" hut (P822); drowned wooden houses (060) |",
       "corridors whose \"down\" changes at every doorway, after M. C. Escher's drawing \"Relativity\" (tropes; the stair room of picture 059 is our match); a leaning \"gravity hill\" hut (P822) |"),
('02', 'light lift music plays from a loudspeaker in every garden; then the tunnel shakes and falls in (tropes) |', 'light lift music plays from a loudspeaker in every garden; then the tunnel shakes and falls in (tropes; picture 062, and 073 may show the same sky, guess) |'),
('02', 'chess board on which hundreds of dummies are the pieces and big ugly figures the players (P270);', 'chess board on which hundreds of dummies are the pieces and big ugly figures the players (095; P270);'),
('02', 'another place with houses |', 'another place with houses and loudspeakers (tropes; picture 060 probably shows it, guess) |'),
('02', 'glass panels that look into rooms of earlier chapters; sheep on a sofa;', 'glass panels that look into rooms of earlier chapters; sheep on a sofa (094);'),
('02', "Children's rooms with tiny chairs, balloons, ball pit, clown.", "Children's rooms with tiny chairs, balloons, ball pit, clown (a playroom with a cushion pit: 099)."),
('02', 'giant face (086, 087), red pools, flooded hotel (089). Calm white square in the sun with floating pools.', 'giant face (086, 087), red pools (097), flooded hotel (089). Calm white square in the sun with floating pools (098).'),
('02', 'giant face (0); watcher at the screen (6 and 0).', 'giant face (0); watcher at the screen (6 and 0); a metal spider as high as its hall (096, chapter not named, in no guide or review read).'),
('02', 'window canal (061), giant heads (064), chequered pool (068), black channel (069), phone boxes (070), curved glass (075), hall of slides (076), ring canal (078), octopus (080).',
       'scratched wall drawing (019), twisted corridor (029), duck in a niche (044), window canal (061), giant heads (064), chequered pool (068), black channel (069), phone boxes (070), painted sky (073), curved glass (075), hall of slides (076), flamingo rings (077), ring canal (078), octopus (080), metal spider (096), pool under a sloping roof (100).'),
# 04
('04', '`076-hall-of-slides-from-above.jpg`', '`076-hall-of-slides-from-the-water.jpg`'),
('04', '`062-window-canal-with-wet-lens.jpg`', '`069-black-tile-channel.jpg`'),
('04', '- **Symmetry means "important".**', '- **Now and then the whole room is the trick:** a corridor twisted round its long axis like a wrung towel (`029-twisted-corridor.jpg`), a stair room where walls are floors and a railed pool hangs from the ceiling (`059-room-where-walls-are-floors.jpg`).\n- **Symmetry means "important".**'),
('04', 'No dirt heaps, no posters, no text. Tiles are clean;', 'No dirt heaps and almost no text, so the few marks left by somebody stand out: a scraped drawing on a wall (`019-scratched-wall-drawing.jpg`) and the note about a lost sheep in Chapter 0 (`090-lost-sheep-notice.jpg`). Tiles are clean;'),
('04', 'Halls of slides break the rule on purpose as a reward (`076-hall-of-slides-from-the-water.jpg`).', 'Halls of slides break the rule on purpose as a reward (`076-hall-of-slides-from-the-water.jpg`). The playroom of Chapter 0 breaks it too, with red and green rays over every surface, and feels wrong for that reason (`099-playroom-with-cushion-pit.jpg`).'),
('04', '"Outside" is always built indoors: houses in a hall (`060-drowned-houses-at-night.jpg`), a painted sky over a suburb, a city in lamp fog under a flat dark sky (081).',
       '"Outside" is always built indoors: houses in a hall (`060-drowned-houses-at-night.jpg`), a painted sky over a suburb (`062-suburb-under-a-painted-sky.jpg`), the same trick seen straight up with a round lamp for the sun (`073-painted-sky-with-lamp-sun.jpg`), a white square in warm light in Chapter 0 (`098-solace-white-arcades.jpg`), a city in lamp fog under a flat dark sky (081).'),
('04', '| Cream slide | children', '| Sheep | a calm, lifelike woolly sheep on an old sofa in a flooded room; soft furniture and window light make the nonsense believable (`094-sheep-on-the-sofa.jpg`) |\n| Metal spider | as high as the hall, legs like thin rods, a body of round plates about a shining ball, one lamp above (`096-giant-metal-spider.jpg`); no source read says what it does |\n| Chess pieces | bare pale figures on a floor of black and white squares, one lifted by a giant arm (`095-giant-chess-board.jpg`). **Not for ours** as bare bodies; carved pieces instead |\n| Cream slide | children'),
# 05
('05', 'from curiosity to "I only want out";', 'from curiosity to "I want to get out of this place" (translated);'),
('05', 'comes an empty street of equal houses under a painted sky,', 'comes an empty street of equal houses under a painted sky (picture 062),'),
('05', 'Figures fill the rooms: as chess pieces, as goods on a conveyor,', 'Figures fill the rooms: as chess pieces (picture 095), as goods on a conveyor (067),'),
('05', '| The sheep | lies on a sofa and stares; in Chapter 0 a "lost sheep" note with a sad face hangs on a board (picture 090) |', '| The sheep | lies on a sofa and stares; in Chapter 0 a "lost sheep" note with a sad face hangs on a board (pictures 090, 094) |'),
('05', '| The watcher | from behind, before a screen |', '| The metal spider | as high as its hall, in one dark room (picture 096); no source read says where it stands or what it does | unknown | a fright by size alone (our reading) |\n| The watcher | from behind, before a screen |'),
('05', 'No cruelty, no blood, no bad language.', 'No cruelty and no bad language. The red water of Chapter 0 comes nearest to blood, and its achievement asks whether somebody mixed paint with the water (picture 097).'),
# 06
('06', '| "something large lives here" |', '| something large seems to live here |'),
# 08
('08', 'because no rule says "now you are safe". The shop text promises no monsters, so the player argues with himself: "I know nothing comes, why do I not dare to go in there?"',
       'because no rule ever tells you that you are safe. The shop text promises no monsters, so the player argues with himself: he knows that nothing comes and still does not dare to go in.'),
# 09
('09', 'also in about 40 positive reviews ("wait for a sale").', 'also in about 40 positive reviews, some of which advise buying it on sale (P235, P674).'),
('09', 'ask at the first start: "Do games make you dizzy?" and set all six switches at once.', 'ask at the first start: *Do games make you dizzy?* and set all six switches at once.'),
('09', 'everywhere else the rule is "if it looks like a wall, it is one". Here', 'everywhere else, what looks like a wall is a wall. Here'),
('09', 'the rule "nothing on the screen" was carried over', 'the rule of an empty screen was carried over'),
('09', '1. After 20 minutes: "I see what this is, and nothing more will come."', '1. After 20 minutes: they have seen what the game is and expect nothing new.'),
# 10
('10', '"light changes the room" is a great rule.', 'letting light change the room is a great rule.'),
# 11
('11', 'it gives an answer to "what do I do here?" without', 'it answers the question of what to do here without'),
('11', '("a room that is only a ceiling", "rain indoors", "a stair for giants beside a stair for mice")', '(a room that is only a ceiling; rain indoors; a stair for giants beside a stair for mice)'),
('11', '**Why:** the most common sentence of tired players is "I have seen this already".', '**Why:** the second most common complaint is that the same things come again and again (09-2, about 50 of 301 negative reviews).'),
('11', 'shop text says "about three hours, five with everything".', 'shop text says: *about three hours, five with everything*.'),
('11', '**What:** "Do moving pictures make you dizzy?", "Is your room bright?", "Do you wear headphones?"', '**What:** *Do moving pictures make you dizzy? Is your room bright? Do you wear headphones?*'),
('11', 'honest text ("no enemies, no fights, about three hours")', 'honest text (*no enemies, no fights, about three hours*)'),
('11', 'it gives friends something to talk about: "have you seen it at low water?"', 'it gives friends something to talk about: whether the other has already seen it at low water.'),
]
texts = {}
def load(k):
    if k not in texts:
        p = glob.glob(B + k + '-*.md')[0]
        texts[k] = [p, open(p, encoding='utf-8', newline='').read()]
    return texts[k]
bad = []
for k, old, new in E:
    t = load(k)
    c = t[1].count(old)
    if c != 1:
        bad.append((k, c, old[:80])); continue
    t[1] = t[1].replace(old, new)
for k, (p, s) in texts.items():
    open(p, 'w', encoding='utf-8', newline='').write(s)
print('done', len(E) - len(bad), 'of', len(E))
for b in bad:
    print('NOT APPLIED', b)
