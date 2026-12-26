# -*- coding: utf-8 -*-
import io

def edit(p, a, b):
    s = io.open(p, encoding='utf-8').read()
    assert s.count(a) == 1, (p, repr(a[:60]))
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s.replace(a, b))

edit('00-overview.md',
     u"| All jobs and most houses of the main game | 14 to 17 hours | players N2, N201, N242, P777, P870 |",
     u"| All jobs and most houses of the main game | 14 to 17 hours | players N14, N201, N242, P777, P870 |")
edit('09-what-players-disliked.md',
     u"- **What.** After about 14 to 16 hours the jobs are done and no new letters come (N2, N14, N201); sold houses are gone for ever and cannot be visited.",
     u"- **What.** The jobs alone are finished in 2 to 8 hours (N469, N686); after about 14 to 17 hours the houses are done too and no new letters come (N14, N201, N242). Sold houses are gone for ever and cannot be visited.")
print('ok')
