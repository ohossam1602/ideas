f='/home/user/gmwork/checks/046-2.md'
t=open(f,encoding='utf8').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
r('09, "Bugs named", has only the row "Progress jumps back to Nearby Forest / N10 / patch of 10 May 2023", and 03,','09, "Bugs named", has the row "Progress jumps back to Nearby Forest / N10 / patch of 10 May 2023" and one single case of a spoiled save (P460, "not known"), and 03,')
r("Right: an own row in 09 (crash or broken script destroys the one save; N230, N247, N328, P460; no patch after June 2023)","Right: the row of P460 in 09 becomes \"a crash or a broken script destroys the one save\" (N230, N247, N328, P460; not repaired, no patch after June 2023)")
open(f,'w',encoding='utf8').write(t)
