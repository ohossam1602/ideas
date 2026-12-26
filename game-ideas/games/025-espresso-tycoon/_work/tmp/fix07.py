p='07-controls-and-interface.md'
s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r('cups possible, speed of the bar.','cups possible, coffee-making speed.')
r('had to be paid one by one (fixed in update 2)','had to be paid one by one (a handyman pays since update 2)')
r('"recommended" button, 21:9 screens (news and P254, P461, P699)','"recommended" button, 120 frames option, 21:9 screens (patch note of 6 June 2023; P254, P290, P461, P699)')
r('| Place an object | Left click in the item bar, left click on the floor | |','| Place an object | Left click in the item bar, left click on the floor | decoration mode, `061` |')
open(p,'w',encoding='utf-8').write(s)
