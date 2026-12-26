import io
p="00-overview.md"
s=io.open(p,encoding="utf-8").read()
a="| Steam, all languages | 95 % of 26,304 reviews positive (24,999 to 1,305); never under 91 % in any month | 2026-12-25 |"
assert s.count(a)==1
s=s.replace(a,"| Steam, all languages | 95 % of 26,304 reviews positive (24,999 to 1,305, from Steam's review interface); never under 91 % in any month (review history on the store page) | 2026-12-25 |")
io.open(p,"w",encoding="utf-8",newline="\n").write(s)
print("ok")
