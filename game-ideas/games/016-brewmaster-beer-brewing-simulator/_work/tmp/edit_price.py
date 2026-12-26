import io
p="10-similar-games.md"
t=io.open(p,encoding="utf-8").read()
rows=[("| 1. Potion Craft |","10.49","19.99"),("| 2. PC Building Simulator |","10.49","19.99"),("| 3. House Flipper |","14.99","24.99"),
("| 4. Cooking Simulator |","10.49","19.99"),("| 5. Hundred Days |","12.49","24.99"),("| 6. Chocolate Factory Simulator |","10.49","19.99"),
("| 7. Drink Factory Simulator |","4.99","9.99"),("| 8. Beer Manufacture Simulator |","4.99","9.99"),("| 10. Travellers Rest |","9.29","17.99"),
("| 11. Kombucha Craft |","0.89","0.99"),("| 12. VR Brewing Simulator |","1.99","2.99")]
lines=t.split("\n")
for start,old,new in rows:
    hit=[i for i,l in enumerate(lines) if l.startswith(start)]
    assert len(hit)==1,(start,len(hit))
    i=hit[0]
    assert lines[i].count("| "+old+" |")==1,(start,lines[i])
    lines[i]=lines[i].replace("| "+old+" |","| "+new+" |")
t="\n".join(lines)
old="orders and selling, sold for 4.99."
assert t.count(old)==1
t=t.replace(old,"orders and selling, sold for 9.99.")
old="Prices are full prices in US dollars."
assert t.count(old)==1
t=t.replace(old,"Prices are full prices in US dollars, read on the US store pages (address ending cc=us).")
io.open(p,"w",encoding="utf-8",newline="\n").write(t)
print("ok")
