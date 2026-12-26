p='12-sources.md'
s=open(p,encoding='utf-8').read()
a='- Official shares for the 15 hidden achievements.\n'
assert s.count(a)==1
s=s.replace(a, a+'- The PlayStation 4 button layout, and the Switch buttons beyond the four actions named in `07-controls-and-interface.md`.\n')
open(p,'w',encoding='utf-8',newline='\n').write(s)
print('ok')
