import io
def edit(p,pairs):
    s=io.open(p,encoding="utf-8").read()
    for a,b in pairs:
        assert s.count(a)==1,(p,a[:70],s.count(a))
        s=s.replace(a,b)
    io.open(p,"w",encoding="utf-8",newline="\n").write(s)
edit("02-content.md",[("the announcement calls it Air Smuggling)","the Air Smuggling of the announcement is probably the same, guess)")])
edit("00-overview.md",[
('- The endless Inspector Mode is "maxed out" after some dozens of hours, then little new happens (P389, P415).',
 '- In the endless Inspector Mode little new happens once everything is upgraded (P389, P415).'),
])
print("ok")
