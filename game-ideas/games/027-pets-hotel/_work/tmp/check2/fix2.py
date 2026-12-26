p = r'D:\Omar Games\checks\027-2.md'
s = open(p, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
rep('Two "how often" figures by my own count: "more animals or breeds, about 27": about 23, near enough; "12 of 38 negative Prologue reviews" about jerks and crashes: 12, right. "20 mention children": 13 (gap 4).',
    'Three "how often" figures by my own count: "about 27 reviews ask for more animals or breeds": about 23, near enough; jerks and crashes, "12 of the 38 negative ones" among the Prologue reviews: 12, right; "20 mention children": 13 (gap 4).')
rep('- `07`, "Controls": the row "Mouse ... it moves the hand" cites `044`, which shows no key hint.',
    '- `07`, "Controls", row Mouse ("in stroking it moves the hand"): the cited `044` shows no key hint.')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
