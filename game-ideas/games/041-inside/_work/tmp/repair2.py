# -*- coding: utf-8 -*-
import io
def sub(f, old, new):
    t = io.open(f, encoding='utf-8', newline='').read()
    nl = '\r\n' if '\r\n' in t else '\n'
    old = old.replace('\n', nl); new = new.replace('\n', nl)
    assert t.count(old) == 1, (f, old[:60], t.count(old))
    io.open(f, 'w', encoding='utf-8', newline='').write(t.replace(old, new))
f = '09-what-players-disliked.md'
sub(f, "- **Quotes:** \"you'll never be told any controls",
    "- **The reason:** no text and no key picture appears, and keyboard players who try WASD find that the boy moves with the arrow keys (N824). Whoever was never shown what the boy can do fails without knowing why: \"had I properly been shown the capabilities of my character\" (N745).\n- **Quotes:** \"you'll never be told any controls")
sub(f, "- **Reviews:** N88, N474, N481, N530, N564, N624, N839.",
    "- **How often:** at least seven negative reviews (N88, N474, N481, N530, N564, N624, N839).\n- **The reason:** players cannot fit the game to their machine, screen or skill. On a weak laptop only the resolution can be lowered \"until everything becomes a blurry mess\" (N88); a dark monitor hides things (N481); a hard place cannot be skipped (N839, Turkish).")
sub('D:/Omar Games/checks/041-1.md', "00 PEGI 18 from Nintendo UK).",
    "00 PEGI 18 from Nintendo UK).\n- Also shown by a later `gm check 041` (not in the list above): 09 points 10 and 15 gave no reason; added from the reviews named there, with \"how often\" at point 15.")
print('ok')
