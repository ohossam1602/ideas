"""Apply the picture swaps of the third teammate to keep.txt."""
p = r'D:/Omar Games/games/045-bendy-and-the-ink-machine/_work/keep.txt'
lines = [l for l in open(p, encoding='utf-8').read().split('\n') if l.strip()]
open(p + '.bak3', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')

def cid(l):
    return l.split('|')[0].strip()

# drop weak ones
lines = [l for l in lines if cid(l) not in ('c064', 'c223', 'c192')]
# swap the dim Seeing Tool shot for the brighter one (same view)
lines = [l.replace('c053 |', 'c237 |', 1) if cid(l) == 'c053' else l for l in lines]
# wall text as it really stands on the wall
lines = [l.replace('No angels! He will save us', 'No angels! He will set us free') for l in lines]

add = {
 'c102': ['c253 | character | ink-demon-face-close-up | The Ink Demon close up from below: a wide grin of square teeth under dripping glossy ink, behind him a projector throws the flat cartoon Bendy on a wall (player screenshot) | Monster and mascot in one frame: the same grin, once flat and drawn, once wet and round'],
 'c221': ['c249 | play | projectionist-seen-from-hiding-box | View through the slot of a hiding box: the Projectionist, the lamp of his projector head lit, reaches toward the player (player screenshot) | Even hiding is not safe to watch: the enemy brings his own light into the narrow slot'],
 'c020': ['c248 | place | haunted-house-ride | Chapter 4, inside the haunted house of Bendy Land: brick tunnel with a cardboard ghost behind a gravestone marked RIP, pumpkin, paper bats, two eyes in the dark (player screenshot) | Fairground scares made of flat cut-outs look clearly fake, a playful break between the real ink monsters'],
 'c030x': [],
 'c161': ['c233 | late | black-and-white-mode-corridor | The entrance corridor of chapter 1 in the black-and-white look that the hidden no-death challenge unlocks (player screenshot) | The rooms stay readable without the sepia colour: the look rests on lines and light values, not on hue'],
}
before = {
 'c025': ['c243 | late | allison-serves-soup-through-slot | Chapter 5, from inside a cell: Allison passes a bowl of soup through the hatch; Russian subtitle, translated: Here, take it. You must be hungry. (player screenshot) | A first meeting through a hatch: the player is still a prisoner, and one warm bowl says friend',
          'c241 | character | allison-and-tom | Allison (horns, dark dress with belt, blade in hand) and Tom, a wolf like Boris with a mechanical arm, the two friends at the end of the story (player screenshot); the short dress is not for ours | The old cartoon shapes rebuilt with straps, belts and tools: the same silhouette tells of a hard life'],
}

out = []
for l in lines:
    i = cid(l)
    if i in before:
        out.extend(before[i])
    out.append(l)
    out.extend(add.get(i, []))

ids = [cid(l) for l in out]
assert len(ids) == len(set(ids)), 'double id'
names = [l.split('|')[2].strip() for l in out]
assert len(names) == len(set(names)), 'double name'
assert all(len(l.split('|')) == 5 for l in out), 'bad field count'
open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out), 'lines written')
