import io
p="06-sound-and-music.md"
s=io.open(p,encoding="utf-8").read()
a="| Dull sound under the bonnet | the world becomes quieter when your head is inside the engine | Steam news, 2024-11-25 (listed as repaired) |\n"
assert s.count(a)==1
s=s.replace(a,"")
b="| No sound at all on some computers | N561 |"
assert s.count(b)==1
s=s.replace(b,b+"\n| Sound muffled while you looked under the bonnet | repaired on 25 November 2024 (Steam news) |")
io.open(p,"w",encoding="utf-8",newline="\n").write(s)
print("ok")
