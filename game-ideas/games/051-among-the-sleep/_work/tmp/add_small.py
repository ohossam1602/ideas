p='D:/Omar Games/checks/051-1.md'
t=open(p,encoding='utf-8').read()
line="- 02 \"Museum\": \"two players, 2020\" for the chest object being of use only in another run: only P442 says so; P485 says just that a present waits in the chest.\n"
old="- 05 \"Teddy\", Voice:"
assert old in t
open(p,'w',encoding='utf-8').write(t.replace(old,line+old,1))
