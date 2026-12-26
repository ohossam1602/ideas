# -*- coding: utf-8 -*-
import io

def edit(p, a, b):
    s = io.open(p, encoding='utf-8').read()
    assert s.count(a) == 1, (p, repr(a[:60]))
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s.replace(a, b))

p = '07-controls-and-interface.md'
edit(p, u"2. The object under the dot is outlined in green and a short label offers what can be done:",
        u"2. The object under the dot gets a coloured outline (blue in PC and Xbox pictures indoors, green in Switch pictures and in the garden) and a short label offers what can be done:")
edit(p, u"plus and minus for zoom, and the game clock | `019-sweeping-kitchen-with-broom.jpg` |",
        u"plus and minus for zoom, and a running time. It counts up, not down: pictures show 00:05, 46:28 and 06:09:11, so it is not the time of day (guess: time spent in this job or house) | `019-sweeping-kitchen-with-broom.jpg`, `023`, `064`, `057` |")
edit(p, u"| Middle | A white dot; the aimed object gets a green outline | `040` |",
        u"| Middle | A white dot; the aimed object gets a coloured outline, blue or green as above | `037`, `040`, `067` |")
edit(p, u"There is no health bar, no timer and no score.",
        u"There is no health bar, no countdown and no score.")
edit(p, u"- Take: one dot, one button, a green outline and a label that names the next possible action.",
        u"- Take: one dot, one button, a clear outline and a label that names the next possible action.")

edit('04-art-and-look.md',
     u"- **Glow as language:** what can be used now has a glowing edge: blue on a valve and on the garden gate (`031-valves-with-blue-glow.jpg`, `033-radiator-valve-assembly.jpg`, `037-front-gate-as-exit.jpg`), green on the last piece under a sink (`032-sink-siphon-green-glow.jpg`), white on a fuse (`035-fuse-box-close-up.jpg`). Why the colour differs I did not find.",
     u"- **Glow as language:** what can be used now has a glowing edge. Indoors on PC and Xbox it is blue (a valve, the garden gate: `031-valves-with-blue-glow.jpg`, `033-radiator-valve-assembly.jpg`, `037-front-gate-as-exit.jpg`); Switch pictures show green (`030-pipe-says-buy-toilet-here.jpg`, `032-sink-siphon-green-glow.jpg`, `040-buyers-comment-while-working.jpg`) or white on a fuse (`035-fuse-box-close-up.jpg`); in the garden the whole screen frame, outline included, turns green (`067-lawnmower-in-tall-grass.jpg`). Why Switch differs I did not find.")

edit('01-gameplay.md',
     u"There is **no way to fail**. No timer, no health, no stars, no debt.",
     u"There is **no way to fail**. No countdown, no health, no stars, no debt.")
edit('08-what-players-liked.md',
     u"- **What.** Cleaning and painting as rest: no timer, no enemy, no way to lose.",
     u"- **What.** Cleaning and painting as rest: no time limit, no enemy, no way to lose.")
edit('08-what-players-liked.md',
     u"- **For a new game.** Keep failure and clocks out of the core.",
     u"- **For a new game.** Keep failure and countdowns out of the core.")
edit('11-how-ours-could-be-better.md',
     u"- Calm: no timer, no enemy, no way to lose (08-1).",
     u"- Calm: no time limit, no enemy, no way to lose (08-1).")
print('ok')
