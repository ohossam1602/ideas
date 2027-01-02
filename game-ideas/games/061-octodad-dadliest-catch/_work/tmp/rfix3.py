def ed(f,pairs):
    t=open(f,encoding='utf-8').read()
    for a,b in pairs:
        c=t.count(a)
        if c!=1: print('!!',f,c,a[:80]); continue
        t=t.replace(a,b)
    open(f,'w',encoding='utf-8').write(t); print(f,'ok')
ed('09-what-players-disliked.md',[
("Positive reviews say it as well: \"LAST LEVEL IS INSANLY HARD\" (P57), and P694 names the last boss.",
 "Positive reviews say it as well: \"LAST LEVEL IS INSANLY HARD\" (P57, July 2014), and P694 names the last boss. P57 shows that the rebuild brought a new annoyance: whoever falls off the beams must \"watch the same animation of Octodad climbing back up\" each time."),
])
