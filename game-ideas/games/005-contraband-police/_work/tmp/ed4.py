import io
def edit(p,pairs):
    s=io.open(p,encoding="utf-8").read()
    for a,b in pairs:
        assert s.count(a)==1,(p,a[:70],s.count(a))
        s=s.replace(a,b)
    io.open(p,"w",encoding="utf-8",newline="\n").write(s)
edit("02-content.md",[
("| Azar-V | bread-shaped van, handbook limit 2,890 kg |","| Azar-V | bread-shaped van, 2,890 kg highest weight on its vehicle card |"),
("| Grazduk | flat-nosed lorry, limit 4,190 kg |","| Grazduk | flat-nosed lorry, 4,190 kg highest weight on its vehicle card (`061`) |"),
])
edit("03-progression-and-economy.md",[
("| Interventions | 400, 800, 1,600 | mission cards `080`, `081` |","| Interventions | 400, 800 (cards `080`, `081`), 1,600 for the second shoot-out | mission cards, one of them in the vgtimes walkthrough |"),
])
edit("05-story-and-characters.md",[
("the gold kingdom Erkei, ruled by Queen Keilana II.","the gold kingdom Erkei, where Queen Keilana II took the crown from her brother in a coup of 1980."),
])
print("ok")
