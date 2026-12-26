# -*- coding: utf-8 -*-
import io

def edit(p, a, b):
    s = io.open(p, encoding='utf-8').read()
    assert s.count(a) == 1, (p, repr(a[:60]))
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s.replace(a, b))

edit('01-gameplay.md',
     u"windows can be put in and taken out; indoor pools; things with remote control |",
     u"indoor pools; things with remote control. The window tool that came out with it (putting windows in and taking them out, October 2021) is in the base game for everybody |")
edit('02-content.md',
     u"| \"hundreds\" | windows, indoor pools, old furniture, remote control |",
     u"| \"hundreds\" | indoor pools, old furniture, remote control (the window tool released with it is free for all) |")
p = '09-what-players-disliked.md'
edit(p, u"- **What.** Outer walls, windows, roof, stairs, ceilings (paintable only since May 2022) and the place of the bathroom are fixed.",
        u"- **What.** Outer walls, roof and the place of the bathroom are fixed; windows (until October 2021), ceiling paint and stairs (until 2022) were too.")
edit(p, u"- **Later.** Windows and doors can be placed since 2022 (P513); extensions came with the paid Farm add-on; House Flipper 2 builds whole houses.",
        u"- **Later.** Since October 2021 windows can be taken out and put in, in the base game too (announced for everyone in August 2021 and released with the Luxury add-on); P513 (2022) praises placing windows and doors; extensions came with the paid Farm add-on; House Flipper 2 builds whole houses.")
edit('07-controls-and-interface.md',
     u"| Mouse wheel | Size of the area that is treated (shown for ceilings) | PN 2022-04-20 |",
     u"| Mouse wheel | Size of the area that is treated (shown for ceilings in a preview before the May 2022 update) | PN 2022-04-20 |")
print('ok')
