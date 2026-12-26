p='../07-controls-and-interface.md'
s=open(p,encoding='utf-8').read()
a='Only the incident boxes and causes of death are checked for truth; the other boxes merely want a tick.'
assert s.count(a)==1
s=s.replace(a,'The counts are checked against the level; of the tick boxes only the incident particulars and the causes of death are checked for truth, the other boxes merely want a tick.')
open(p,'w',encoding='utf-8',newline='\n').write(s)
