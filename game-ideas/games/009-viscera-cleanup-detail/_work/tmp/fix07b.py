p='../07-controls-and-interface.md'
s=open(p,encoding='utf-8').read()
def r(a,b,c=1):
    global s
    n=s.count(a); assert n==c,(a,n); s=s.replace(a,b)
r('a thin aiming circle can be switched on. That gives','a thin aiming circle can be switched on, and the speed mode adds a clock. That gives')
r('| N and P reviews differ on the numbers |','| reviews do not agree on every number |')
open(p,'w',encoding='utf-8',newline='\n').write(s)
