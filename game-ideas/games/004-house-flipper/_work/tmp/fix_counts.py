# -*- coding: utf-8 -*-
import io

def edit(p, a, b):
    s = io.open(p, encoding='utf-8').read()
    assert s.count(a) == 1, (p, repr(a[:60]))
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s.replace(a, b))

edit('06-sound-and-music.md',
     u"| Own music, podcast, radio or series beside the game | about 45 |",
     u"| Own music, podcast, radio or series beside the game | about 40 (keyword search in all 1,990, matches read: about 27 positive, 11 negative) |")
edit('06-sound-and-music.md',
     u"The last dirt cannot be heard, although about 30 of our 1,990 reviews complain about hunting for the last few percent (own count, see `09-what-players-disliked.md`).",
     u"The last dirt cannot be heard, although about 20 of our 1,990 reviews speak of hunting for it (own count: about 10 thumbs-down and 10 thumbs-up, see `09-what-players-disliked.md`, point 13).")
edit('08-what-players-liked.md',
     u"### 12. A second screen for podcasts and music\n\n- **How often.** About 15 of 991.",
     u"### 12. A second screen for podcasts and music\n\n- **How often.** About 15 of 991 praise it as a reason to like the game; about 27 mention their own music or a podcast at all (keyword search).")
print('ok')
