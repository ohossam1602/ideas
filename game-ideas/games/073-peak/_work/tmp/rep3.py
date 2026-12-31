import glob
B='/home/claude/gmwork/games/073-peak/'
def f(n,pairs):
    p=glob.glob(B+n)[0]; s=open(p).read()
    for a,b in pairs:
        c=s.count(a)
        if c!=1: print('!!',n,c,a[:90]); continue
        s=s.replace(a,b)
    open(p,'w').write(s)
f('09-*.md',[('a shelter must really shelter, and must be seen to: a sign on the screen says "covered".','a shelter must really shelter, and the player must see it: a sign on the screen says "covered".')])
f('01-*.md',[('it burns until one scout leaves (news 2026-03-30).','it burns until one scout leaves (news 2026-03-30). At the last fire the lava of the Kiln waits, too (news 2026-04-02).')])
f('12-*.md',[('Twelve searches on 30 December 2026.','Twelve searches on 30 December 2026 and three on 31 December 2026 (the four amulets, Ascent 1, the keys; no title held the missing facts, only the addresses in the last four rows were added).'),
('| https://landfall.se/press-kits | A press kit exists |','''| https://landfall.se/press-kits | A press kit exists |
| https://allthings.how/peak-scout-amulets-all-four-gems-and-their-effects/ | All four gems and their effects (not named in the title) |
| https://www.dexerto.com/gaming/all-scout-amulets-peak-how-to-get-them-3397456/ | How to get all amulets |
| https://www.destructoid.com/all-peak-game-difficulties-explained/ | All difficulty steps explained |
| https://www.destructoid.com/all-peak-key-bindings-how-to-change-controls/ and https://peak.wiki.gg/wiki/How_to_play | All keys |'''),
])
f('_work/notes.md',[('### Second hand count','''- Three web searches (31 December 2026, only titles seen, no page opened): (1) "PEAK game four Scout amulets names Scout's Honour Scout's Generosity Scout's Ambition effects": allthings.how/peak-scout-amulets-all-four-gems-and-their-effects, dexerto all-scout-amulets, keengamer secret ending, gameshorizon free the scoutmasters soul; no names. (2) "PEAK game Ascent 1 effect difficulty list Ascent 1 2 3 what changes": destructoid all-peak-game-difficulties-explained, peak.wiki.gg/wiki/Ascents, deltiasgaming ?p=270831; no effects. (3) "PEAK climbing game keyboard controls crouch ping emote wheel key": destructoid all-peak-key-bindings, peak.wiki.gg/wiki/How_to_play, fdaytalk ping and emote; no keys.

### Second hand count''')])
p='/home/claude/gmwork/checks/073-1.md'; s=open(p).read().rstrip()+'''

## Repaired

31 December 2026, first repair. Every gap was looked up in the reviews, the news or the pictures first. All 26 exact corrections were right and are in.

1. New point 09-14 "Storm after storm in the Alpine" (own count: about 22 of 53 hits, N779 added), improvement 21 in 11. The old points 14 to 21 are now 15 to 22, also in 11. Condors, the limit of four and the Scoutmaster stand among the smaller points of 09; 11 answers them in 14, "On PC" and 22.
2. Gloom counted again with a wider list: 16 fitting, 12 on frogs or the ghost. Overview, point 17 and the hand-count table mended.
3. 26 + 18 names, 20 missing, six conditions without a name: in 02, 12 and the notes. Canyon, N920 and the five bells told the same way in both tables.
4. Ancient Luggage, Cursed Skull only from it, not in solo play, weaker endless stamina: in 01, 02 (things, food, conditions, table of changes).
5. Fog from the Caldera on, slower fog in the Tropics, Morale boost: in 01 and the table of changes in 02; pictures 011 and 012 marked as development build in 07 and the index.
6. 300 metres, easiest step, "bing bong ending", souls, badge by P1026: in 01, 02 and 05.
7. Catching a frog, mud, frog legs: row in 01.
8. Esc, space bar, stick for sprint, page with all keys: in 07; N588 in 01 and 09. Crouch, point, emote and talk stay "not found" (all reviews searched for key names, one web search).
9. The makers' words on similar Shores (18 December 2026): in 02, 03 and 09-12.
10. The shares are read rightly in 02.
11. Bandages, "by wish", 9 good reviews on sickness, picture 037 (enlarged: lantern, first-aid kit, "Thick Mints", "Neuling"): mended, also in keep.txt; picture 012 has a light green bar.
12. Saves of players who were not the host, no move of progress, mods with consoles: in 00, 01, 03 and 11.

Beyond the gaps: all hand counts of 09 made again with wider lists, every hit read (hunger 44, watching 22, climbing 57, alone 38, unexplained 29, fog 18, size 13; choice of map 18 and "hurt and useless" 24 for the first time) and 08-17; lists in 12 and `_work/word-lists-repair.tsv`, review numbers in the notes. Small things all mended. New "not for ours" marks: revival, offering of the idol, yes-or-no toy, bacon in picture 012. "Three rounds of weaker frogs" in 02 were two.
Not to be found in the saved material: Ascent 1, fourth amulet, effect of Ambition, keys for crouch, point, emotes and talk, how the hidden climb opens.
'''
open(p,'w').write(s)
