import io
p="11-how-ours-could-be-better.md"
s=io.open(p,encoding="utf-8").read()
for a,b in [
("adding it later took this game more than three years.","this game was still working on it more than three years after release."),
("fixed standing places as a choice (counter, left side, back, below)","fixed standing places as a choice (counter, left side, right side, back, below)"),
("(P900: 96 % load on the largest card)","(P900: 96 % load on a very strong card)"),
]:
    assert s.count(a)==1,(a,s.count(a))
    s=s.replace(a,b)
io.open(p,"w",encoding="utf-8",newline="\n").write(s)
print("ok")
