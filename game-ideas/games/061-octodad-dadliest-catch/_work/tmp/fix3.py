import io
p="images/index.md"
s=io.open(p,encoding="utf-8",newline="").read()
pairs=[
("View from above on the air hockey table; Octodad's body is glass-clear, only the hand on the puck pusher and a thin yellow outline can be seen.",
 "View from above on the air hockey table; Octodad's body is glass-clear: the hand on the puck pusher and one foot show in colour, the rest is a thin outline."),
("The arcade's glass tank leaks; Octodad presses toy fish and other prizes against the holes while the water rises.",
 "The arcade's tank has sprung a leak (\"Plug the leaking tank!\"): a white jet sprays in on the right, toy fish and other prizes lie on the sandy floor, Octodad does a split in the middle."),
("The prizes won before are suddenly tools. The level ends with a rush made of things the player already knows.",
 "The prizes won before are suddenly tools (a walkthrough says the holes are plugged with the toys). The level ends with a rush made of things the player already knows."),
("while two sailors talk of mutiny", "while the sailors talk of mutiny"),
]
for a,b in pairs:
    n=s.count(a)
    print(n, a[:50])
    if n==1: s=s.replace(a,b)
io.open(p,"w",encoding="utf-8",newline="").write(s)
