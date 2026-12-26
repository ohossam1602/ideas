# -*- coding: utf-8 -*-
p='D:/Omar Games/games/002-schedule-i/09-what-players-disliked.md'
s=open(p,encoding='utf-8',newline='').read()
nl='\r\n' if '\r\n' in s else '\n'
why={
'11':'players with basic English lose the dialogue at words they do not know; one tried a translation mod and it did not work (N423).',
'12':'each buyer has a budget of money, not of pieces, and a dearer mix needs more ingredients and paid helpers for the same income, so players make only the cheapest plant and the dearest powder (N61).',
'13':'the skateboard is faster than any car and there is little left to buy, so the purchase brings nothing new (N105, N667).',
'14':'helpers must be supplied by hand, container by container, and dealers topped up, so small stacks make every round long and dull (N785).',
'15':'writers find characters built on stereotypes (N402) and humour that they call lazy and cruder as time goes on (N530).',
'16':'writers tie it to slow updates: they say so in public and are shut out, as they tell it (N850).',
'19':'every piece is its own hand motion, one slip can restart the whole step, and helpers are too unreliable to take it over (N7, N722).',
}
lines=s.split(nl)
cur=None; out=[]; done=set()
for L in lines:
    if L.startswith('### '):
        cur=L[4:].split('.')[0]
    out.append(L)
    if cur in why and cur not in done and L.startswith('- **How often:**'):
        out.append('- **Why:** '+why[cur]); done.add(cur)
assert done==set(why), set(why)-done
open(p,'w',encoding='utf-8',newline='').write(nl.join(out))
print('added',len(done))
