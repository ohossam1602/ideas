import io
p="images/index.md"
lines=io.open(p,encoding="utf-8").read().split("\n")
add={
"002":("is exactly what players complain about. |","is exactly what players complain about. Smoking is not for ours: give him a glass of tea. |"),
"007":("feel like a place with a person in it. |","feel like a place with a person in it. The cigarette packet on the desk is not for ours: put a tin of sweets there. |"),
"024":("the arrow only exists in training. |","the arrow only exists in training. Drugs are not for ours: forged medicine does the same job. |"),
"028":("that is always recognised. |","that is always recognised. Drugs are not for ours: pack forged medicine or stolen museum pieces. |"),
"030":("For ours use another animal, for example a sheep. |","Pigs are not for ours: use a sheep. |"),
"033":("the inside is modelled too. |","the inside is modelled too. Cigarettes are not for ours: hide fireworks or forged stamps. |"),
"045":("so that the find feels big. |","so that the find feels big. Drugs are not for ours: fill the crate with stolen museum pieces. |"),
"073":("for ours leave out alcohol and tobacco as goods. |","alcohol and tobacco as goods are not for ours: trade honey, spare parts or books. |"),
"093":("the shelves and striped panels of the inn. |","the shelves and striped panels of the inn. The bottles of drink on the shelves are not for ours: show jars of preserves. |"),
}
done=set()
for i,l in enumerate(lines):
    if l.startswith("| ") and l[2:5] in add:
        a,b=add[l[2:5]]
        assert l.count(a)==1,(l[2:5],a)
        lines[i]=l.replace(a,b); done.add(l[2:5])
assert done==set(add),set(add)-done
io.open(p,"w",encoding="utf-8",newline="\n").write("\n".join(lines))
def edit(p,pairs):
    s=io.open(p,encoding="utf-8").read()
    for a,b in pairs:
        assert s.count(a)==1,(p,a[:70],s.count(a))
        s=s.replace(a,b)
    io.open(p,"w",encoding="utf-8",newline="\n").write(s)
edit("00-overview.md",[("drinking vodka and trading alcohol and cigarettes (`02`, `03`), drugs as the usual find (`02`), a drawing and a poster with a scantily dressed woman (`04`), pigs as cargo (`02`), a state lottery in the newspaper (`05`).",
 "drinking vodka and trading alcohol and cigarettes (`02`, `03`), drugs as the usual find (`02`), a drawing of a woman in underwear on the cell wall (`04`), pigs as cargo (`02`), a state lottery in the newspaper (`05`), beating a prisoner (`11`).")])
edit("11-how-ours-could-be-better.md",[("| Drawing of an undressed woman, pin-up posters, lottery in the newspaper, beating a prisoner |","| Drawing of a woman in underwear on the cell wall, lottery in the newspaper, beating a prisoner |")])
print("ok")
