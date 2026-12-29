import re
def ed(f,pairs):
    t=open(f,encoding='utf-8').read()
    for a,b in pairs:
        assert t.count(a)==1,(f,t.count(a),a[:80]); t=t.replace(a,b)
    open(f,'w',encoding='utf-8').write(t)
ed('05-story-and-characters.md',[
('In Spirits he is lighter, polite, helpful.','In Spirits he is, by his deeds, the helper of three villages.'),
('tells of a photographer who took the girl Sat\'noh as his wife and left her;','tells of a stranger "with a flaming head" and "a bolt of lightning" in his hand (a red-haired man with a flash lamp, our reading) who took the girl Sat\'noh as his wife and left her;'),
('**Alvarez.** Scout. Short, tired reports; the last one','**Alvarez.** Scout of the expedition (guess); reports with numbers, and the last one'),
('**Doctor Smith.** Head of the medical camp, heard','**Doctor Smith.** Leads the medical camp (guess), heard'),
('Lively, teasing, brave: she goes to the tribe alone.','Brave: she goes to the tribe alone. In the visions one sees her at home, in the window, under the shower, in hospital (`028-mia-on-the-sofa-from-above.jpg`, `068-mia-in-the-window.jpg`, `040-mia-in-the-shower.jpg`).'),
('They joke by radio for days;','They chat by radio for days;'),
('Lightness comes from the couple\'s teasing in the first scenes,','Lightness comes from the couple\'s small talk in the first scenes (P31),'),
('P434 and others remember only tasks','N434 and others remember only tasks'),
('papers in the wind |','papers in the wind (`072-flying-sheets-at-the-window.jpg`, `071-desk-in-the-dark.jpg`) |'),
('| Four forces meet:','| Four forces meet:') if False else ('Four forces meet:','Four forces meet (what is left of their victims: `025-bones-and-suitcase-in-the-mud.jpg`):'),
])
ed('04-art-and-look.md',[
('| Vision | the same wood in pink, magenta, cyan or turquoise, with colours split at the edges |','| Vision | the same wood in pink, magenta, violet, cyan or turquoise, with colours split at the edges; now and then giant glowing plants |'),
('`031-vision-turquoise-swamp.jpg`, `052-vision-pink-valley-with-macaws.jpg`, `070-vision-butterflies.jpg`, `078','`013-violet-vision-with-glowing-funnels.jpg`, `031-vision-turquoise-swamp.jpg`, `052-vision-pink-valley-with-macaws.jpg`, `070-vision-butterflies.jpg`, `078'),
('Mia:** dark hair in a tail, green sleeveless top and shorts in the forest (`024','Mia:** dark hair in a tail, green sleeveless top and shorts in the forest (`024'),
])
t=open('_work/notes.md',encoding='utf-8').read()
i=t.index('## Open points and blockers')
t=t[:i]+'''## E. From the second writer (29 December 2026)

- Pages w2-*.txt (49 files): 13 reviews, OpenCritic, Metacritic, two talks with the makers (GamingBolt, Edge), TV Tropes, two guides to the cure, soundtrack, all 68 achievements, rivals, StarRupture, kambo, skeleton paint. 24 searches.
- The firm is called **Omolu** (TV Tropes, Nerdschalk); P333's 欧莫鲁 is the same name.
- The torn word on the poster (038) is read as MILHOES DE PESSOAS: with "de" only "millions" is good Portuguese.
- Order of time in 05: book, illness, Spirits, miracle, plague, second journey. That Spirits lies after the book is our conclusion (he comes for the mushrooms).
- Achievements: complete now, from Exophase and Vandal, which agree in every name.

## Open points and blockers

- `pindrop.gg` was asked a second time: its calculator covers 80 recipes and 118 of 129 constructions, but only one building comes back as text; for footbridge and floating frame it has no cost itself. So the costs of buildings added since 2022 are still missing (names in 02). The studio's own post on sledge and lift names no costs and no load.
- Still not found: about 240 food values, about 20 recipes, eight of the 15 plants that grow, time limits of the challenges, warriors in each wave of the Ritual of Flame, which fixed level uses which speed of the needs, saves on the hardest level, option ranges, pad buttons, sanity lost by a leech, gain of each skill level, size of the land in metres, coordinates of the villages in Spirits, whether food rots while nobody plays, budget of the game.
- Not found for 04 to 06: how the jungle and the sounds were made; full wording of visions, talks and recordings (only first lines); the exact assignment of our vision pictures to the four visions; the scenes of the 39 pieces of music. No film could be watched and no sound heard.
- Length of a day: sources differ (01, "Time"). Whether the real Mia lives: open on purpose, players argue (05).
- Failed at their site: magicgameworld.com/?p=38551, wemod.com, last.fm. The Fandom wiki, which would hold most of the missing lists, refuses programs and was not opened. No page of PCGamingWiki came up.
- What a player alone in survival mode loses on death stands in no source clearly (01, section 19).
'''
open('_work/notes.md','w',encoding='utf-8').write(t)
h='''# Handover, Green Hell (089): all steps done

## Done
- All 13 files, 81 pictures with `images/index.md`, the press sections in 08 and 09. `tools/gm check 089`: form complete. `tools/gm quotes 089`: what it still shows are titles of our own sections and invented lines in 11, and one line read from picture 008. `_work/tmp/r2/cmp.py`: 0 bad.
- B1 wrote 00, 01, 02, 03, 07; A wrote 08 and 09 from 1,988 reviews; B2 wrote 04, 05, 06, 10, 11, 12, the press and the pictures.

## What B2 changed in the files of B1 and A
- 00: team (Edge), voices, OpenCritic. 01, 02, 07: candidate names of pictures replaced by the names in `images/`, more pointers. 02: all 68 achievements with two shares, seven of the plants that grow, contents of baskets, bricks and moulds. 03: number 2564710 is the soundtrack, length by the maker, shares of the endings. 07: armour sign, sleep sign, white rings on tables, line "new dialogue unlocked".

## Where things are
- `_work/notes.md`: facts by file, news, section E (second writer), `## Open points and blockers`.
- `_work/pages/`: w1 (first half) and w2 (second half), facts written down from what WebFetch gave back. Quote only what stands there in quotation marks.
- `_work/keep.txt`: the list of kept pictures; left out on purpose: c021, c023, c047, c064 (doubles or too dark), c068, c085 (edited, upright), c070 (black).
- `_work/tmp/w2/src.py` writes 12-sources.md anew from the pages. Never run `build.py` in `_work/tmp/r2`.

## Where players contradict each other
Hard or easy (09, points 4 and 19). Raids or no natives at all (09, point 18). Leeches and sanity as best idea (08, points 7 and 16) or worst (09, point 6). Co-op smooth or broken (09, point 2). Voices praised or laughed at (06). Spirits better than the story or plain grind (08, point 22; 09, smaller complaints).
'''
open('_work/handover.md','w',encoding='utf-8').write(h)
