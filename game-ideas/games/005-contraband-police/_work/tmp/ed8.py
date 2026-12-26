import io
def edit(p,pairs):
    s=io.open(p,encoding="utf-8").read()
    for a,b in pairs:
        assert s.count(a)==1,(p,a[:70],s.count(a))
        s=s.replace(a,b)
    io.open(p,"w",encoding="utf-8",newline="\n").write(s)
edit("03-progression-and-economy.md",[("1,600 for the second shoot-out | mission cards, one of them in the vgtimes walkthrough |",
 "1,600 for the second shoot-out | mission cards; the 1,600 card is a screenshot in the vgtimes walkthrough that we did not keep |")])
print("ok")
