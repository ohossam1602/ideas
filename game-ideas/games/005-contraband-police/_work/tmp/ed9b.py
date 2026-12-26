import io
def edit(p,pairs):
    s=io.open(p,encoding="utf-8").read()
    for a,b in pairs:
        assert s.count(a)==1,(p,a[:70],s.count(a))
        s=s.replace(a,b)
    io.open(p,"w",encoding="utf-8",newline="\n").write(s)
edit("02-content.md",[("| Azar-V | bread-shaped van, 2,890 kg highest weight on its vehicle card |",
 "| Azar-V | bread-shaped van, 2,890 kg highest weight on its vehicle card (`065`) |")])
edit("01-gameplay.md",[("(for example Azar-V 2,890 kg, Grazduk 4,190 kg)",
 "(for example Azar-V 2,890 kg in `065`, Grazduk 4,190 kg in `061`)")])
print("ok")
