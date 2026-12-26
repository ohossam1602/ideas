p='../10-similar-games.md'
s=open(p,encoding='utf-8').read()
a='A free co-op add-on after release brought new life; better still is co-op from the first day.'
assert s.count(a)==1
s=s.replace(a,'Co-op came later as a free add-on; better still is co-op from the first day.')
open(p,'w',encoding='utf-8',newline='\n').write(s)
