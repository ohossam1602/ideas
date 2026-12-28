p='/home/user/gmwork/checks/095-1.md'
t=open(p,encoding='utf-8').read()
assert '## Repaired' not in t
t=t.rstrip('\n')+"""

## Repaired

First repair, 28 December 2026. Every cited review was read before a change; no website was opened, three web searches showed titles only.

1. Rule of the vanished: mended. New section "People who vanish" in 01 (page, when it opens, where the proof lies, lenient answers, N878, N513, P242, P694, N87, N386, P13, N112, P583, P723, P639), reason and row in 00 and 02, dislikes 4 and 13 in 09, a row in 07, improvement 17 in 11. N87 doesn't say "in one chapter"; the text follows N87 and N386 as they stand.
2. The Dane: mended in 02 and 05. Out of chapter IV; clubbed at a boat, chapter not said, probably VII (guess from N87 and P958).
3. Bun-Lan Lim: mended in 02 and 05. Killed by a mermaid in chapter IV; strangled (N345, N769) and clawed (P83, N769) both given, also in "Where sources disagree"; that it is she is marked as a conclusion.
4. John Davies: mended in 01 and 02. The three reviews are kept apart, the link between them is a guess.
5. The servant in the boat: mended in 02 and 05. "A Chinese man" beside him, who isn't said; the old man only as a guess; P375's two next lines stand as open under Chioh Tan.
6. More people: mended in 02 (helmsman, gunner, first mate's steward, Swede and captain's steward, ship's steward, two women, Brennan, Butement) and where they come up in 05. Also added: Martin Perrott's death as a guess from N672, Filip, the second mate's steward.
7. Names of the Formosans: mended in 00, 02 and 05 with P98's rule and "Beng" (N112). "It-Beng Sia" is taken out of the notes as unproven.
8. Word hits as opinions: mended in 03, 04, 06 and 08, and all other "how often" lines in 07, 08 and 09 too. Samples of the hits were read by hand, each line says how many mean it; price, sickness, sore eyes and "one maker" have stricter lists; detail, book, told backwards and tutorial were counted again because the old numbers couldn't be repeated. Table in 12, lists in the notes.
9. How the kraken leaves: mended in 02, 05 and 12 with both versions (N672, N983, P100 against P820, P88); P259 now stands only where it fits.
10. Second key scene: mended in 01 and 02 (chapter VII, part 2, P67), with the hammock "X" of number 52 as the exception (N130, P600).
11. Similar games: mended in 10. Golden Idol (N899, N871), Chants of Sennaar (P860, N769), Unheard (P615, N273, P849); answers were also found for Outer Wilds and Roottrees. Three "worse: not found" remain, no saved review says it.
- Exact corrections and small things: all put in, with two changes. Percussion and drums stay in 06, because P88 and P519 name them; the source for the guarded chest and shell is N658, N755 and P88 (P755 is a joke about amnesia). Found besides: N463 was cited for N464, P275 for "Fear" in 07, P962 for P963; all mended.
- Still unknown and said so in the manual: names of first and fourth mate, gunner, helmsman, cook, purser, carpenter and stewards, and who the vanished are; no saved review gives them and no page can be opened here.
"""
open(p,'w',encoding='utf-8').write(t)
