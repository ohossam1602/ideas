import io
p="12-sources.md"
s=io.open(p,encoding="utf-8").read()
a="| https://www.yekbot.com/game/contraband-police/ | not found (404 or gone) | one database page |\n"
assert s.count(a)==1
s=s.replace(a,a+"| https://naguide.com/?p=60758 | not found (404 or gone) | one guide page that a search had listed |\n")
io.open(p,"w",encoding="utf-8",newline="\n").write(s)
print("ok")
