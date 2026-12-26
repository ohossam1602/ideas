# moves "performance" to third place in file 09 and remaps the references
import re
base='D:/Omar Games/games/025-espresso-tycoon/'
def rd(p): return open(base+p,encoding='utf-8',newline='').read()
def wr(p,s): open(base+p,'w',encoding='utf-8',newline='').write(s)
M={'3':'4','4':'5','5':'3'}
s=rd('09-what-players-disliked.md')
a=s.index('### 3. No way to grow'); c=s.index('### 5. Poor performance'); d=s.index('### 6. Price too high')
grow_wants=s[a:c]; perf=s[c:d]
perf=perf.replace('### 5. Poor performance','### 3. Poor performance')
grow_wants=grow_wants.replace('### 3. No way to grow','### 4. No way to grow').replace('### 4. Guests want absurd things','### 5. Guests want absurd things')
s=s[:a]+perf+grow_wants+s[d:]
for x,y in [
 ('- **Why:** no warning, little counter-play, guards do not stop every thief (N14, N24).','- **Why:** no warning and little counter-play; thieves get in although guards are on round the clock (N24), or as soon as a shift ends (N14).'),
 ('clean, repair, and early on pay each electric bill by hand.','clean, repair, and at launch pay each bill by hand (the handyman took this over in June 2023).'),
]:
    assert s.count(x)==1,x; s=s.replace(x,y)
wr('09-what-players-disliked.md',s)
n=0
def f(m):
    global n
    if m.group(2) in M: n+=1; return m.group(1)+M[m.group(2)]
    return m.group(0)
for p in ['08-what-players-liked.md','10-similar-games.md','11-how-ours-could-be-better.md']:
    t=rd(p)
    if p.startswith('08'):
        x='not the number of objects (09 point 6)'
        assert t.count(x)==1; t=t.replace(x,'not the number of objects (09 point 7)')
    t=re.sub(r'(09 point |09 points |09-(?!what))([0-9]+)\b',f,t)
    wr(p,t)
print('remapped',n)
