"""Rewrite single sentences in images/index.md after checking the pictures."""
p = r'D:/Omar Games/games/045-bendy-and-the-ink-machine/images/index.md'
text = open(p, encoding='utf-8').read()
shows = {
 '009-main-power-room.jpg': 'Chapter 1, power room: lever under the banner Ink Machine Main Power, pipes and gauges round it, a lamp sign reading Running, a pedestal at each side (two of the item pedestals)',
 '042-alice-cutout-and-poster.jpg': 'Chapter 3, cardboard Alice Angel beside her poster Sent from above; the innocent cartoon version (her short tight dress is not for ours)',
 '052-twisted-alice-at-control-desk.jpg': 'Chapter 3, twisted Alice Angel stands behind her control desk in smoke, sparks fall at the right, a Gent pipe machine in front (her low-cut dress is not for ours)',
 '068-allison-and-tom.jpg': 'Allison (horns, dark dress with belt, sword in hand) and Tom, a wolf like Boris with a mechanical arm, in a hall with tiled floor and a swing door painted with a skull (player screenshot); bare shoulders and short dress are not for ours',
 '070-administration-corridor-desks.jpg': 'Long office corridor with a lit desk and broken tables (old store picture; probably the Administration of chapter 5, guess)',
 '074-framed-drawing-apartment.jpg': 'Chapter 5, last picture: framed drawing of the three cartoon friends, signed by Henry Stein, in grey-green realistic light (the strapless dress of Alice is not for ours)',
 '083-credits-art-boris-copies.jpg': 'End credits, scratchboard drawing: two wolves like Boris in overalls, one cradling a pipe tool, one holding a soup can; behind them, barely lit, a Boris with crosses for eyes held by straps',
 '091-concept-twisted-alice-and-allison.jpg': 'Concept art: twisted Alice (broken halo, half of the face melted, stained apron) beside Allison (tool belt across the chest); the bare shoulders are not for ours',
 '099-early-room-without-light.jpg': 'Safehouse table seen without lighting, from the wiki page on cut content: flat yellow surfaces with painted dark lines; the grey block on the table is the untextured checkerboard of a cut checkers game; playing cards and a score sheet for Boris and Henry (not for ours); 879 wide',
}
learn = {
 '099-early-room-without-light.jpg': 'Shows how the look is made: the lines sit in the textures, the light only darkens and tints them',
}
lines = text.split('\n')
done = set()
for i, l in enumerate(lines):
    if not l.startswith('| '):
        continue
    parts = l.split(' | ')
    name = parts[0].lstrip('| ').strip()
    if name in shows:
        parts[2] = shows[name]
        if name in learn:
            parts[3] = learn[name]
        lines[i] = ' | '.join(parts)
        done.add(name)
assert done == set(shows), set(shows) - done
text = '\n'.join(lines).rstrip('\n') + '\n\n' + ('No usable picture was found of: Beast Bendy in play, the barge and the giant hand, the Film Vault, the pause menu, '
 'the Archives museum, the Brute Boris fight, the last fight with Sammy and the harbour battle. Concept art stands in for Beast Bendy, the giant hand and Brute Boris. '
 'Floor plans were found only for chapters 1 and 2 (007, 020).\n')
open(p, 'w', encoding='utf-8', newline='\n').write(text)
print('changed', len(done))
