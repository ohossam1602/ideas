import re, sys
BASE = 'D:/Omar Games/games/007-fast-food-simulator/'
W = {
 '08-what-players-liked.md': {
  11: r'''early access players expect faults, so a launch with few of them stands out; one small, tidy room also reads well at a glance (guess).''',
  12: r'''all the time goes into cooking and serving; a chore that adds nothing to the food would take seconds from the rush (guess from these texts).''',
  14: r'''the changes answered what players had complained about, and after a year without news any update came as a relief.''',
 },
 '09-what-players-disliked.md': {
  8: r'''staff were not planned at first; the developer wrote that some were put in at the last minute for launch because players demanded them (own post, 2025-01-28). Each still does one narrow job.''',
  9: r'''the game saves only when a day ends (`07-controls-and-interface.md`), so a crash or a leaver costs the whole day; some faults arrived with updates.''',
  10: r'''the level, not the player, decides what guests ask for: a new item is on the menu the next day, stocked or not, and no single dish can be taken off.''',
  11: r'''things are loose objects that must be aimed at, taken and put down, mostly one at a time, and no upgrade makes these chores faster.''',
  13: r'''in the rush the wrap key is pressed too early and nothing undoes it: "I accidently wrap the burger before i'm finished with it" (review, December 2026).''',
  15: r'''with no music the few loud sounds fill the room, so a screech or a shrill voice stands out (guess).''',
  16: r'''the monitors are the only list of open orders in the kitchen, and they show few cards at once.''',
  17: r'''players had asked for more in the kitchen, and the months of work went into a new area outside it: "This is not only none of what the community wanted" (review, September 2026).''',
  18: r'''the tutorial covers only the start; machines that come with later levels get no lesson in play.''',
  19: r'''players say that rooms and models are bought assets, and guests have no types, lines or moods of their own.''',
  20: r'''in the long silence players kept asking; those who were banned say that criticism was removed instead of answered (their view, not proven).''',
 },
}
out = {}
for f, pts in W.items():
    raw = open(BASE + f, 'rb').read()
    bom = raw.startswith(b'\xef\xbb\xbf')
    lines = raw.decode('utf-8-sig').replace('\r\n', '\n').split('\n')
    for n, text in pts.items():
        heads = [i for i, l in enumerate(lines) if re.match(r'### %d\. ' % n, l)]
        assert len(heads) == 1, (f, n, heads)
        i = heads[0] + 1
        end = next((j for j in range(i, len(lines)) if lines[j].startswith('## ') or lines[j].startswith('### ')), len(lines))
        body = lines[i:end]
        assert not any(l.startswith('- **Reason') for l in body), (f, n, 'already has one')
        how = [j for j in range(i, end) if lines[j].startswith('- **How often:**')]
        assert len(how) == 1, (f, n, how)
        lines.insert(how[0] + 1, '- **Reason:** ' + text)
    out[f] = (lines, bom)
for f, (lines, bom) in out.items():
    open(BASE + f, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + '\r\n'.join(lines).encode('utf-8'))
print('ok')
