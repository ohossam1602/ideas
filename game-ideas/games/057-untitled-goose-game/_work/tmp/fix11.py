p='07-controls-and-interface.md'
s=open(p,encoding='utf-8').read()
a='- After that only short texts such as "double click to run" at the top of the picture (part of it is visible in `077-wings-hidden-inside-the-body.jpg`); they fade after seconds whether you obeyed or not.'
b='- After that only short texts at the top of the picture, such as "double click to run" for the mouse (the lower halves of the letters show in `077-wings-hidden-inside-the-body.jpg`; player P571 names the same control); they fade after seconds whether you obeyed or not.'
assert s.count(a)==1
open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
print('ok')
