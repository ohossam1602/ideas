import io
p="02-content.md"
s=io.open(p,encoding="utf-8",newline="").read()
a="| Domino Dynamo | \"They were just lined up so perfectly\u2026\" knock down a whole row of pillars from its start with a pillar that is already down; reload the checkpoint if it fails (Steam guide) | 1 |"
b="| Domino Dynamo | knock down a whole row of pillars from its start with a pillar that is already down; reload the checkpoint if it fails (Steam guide). The game's line: \"They were just lined up so perfectly\u2026\" | 1 |"
print(s.count(a))
if s.count(a)==1:
    s=s.replace(a,b); io.open(p,"w",encoding="utf-8",newline="").write(s)
