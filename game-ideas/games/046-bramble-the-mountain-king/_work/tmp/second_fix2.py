D="/home/user/gmwork/games/046-bramble-the-mountain-king/"
R=[("03-progression-and-economy.md","(see \"What players find unfair\")","(see the table of unfair things below)"),
("09-what-players-disliked.md","N394 had a good time as long as it was \"really fun and fantasy\"; N204","One player had a good time as long as it was \"really fun and fantasy\" (N394); N204"),
("11-how-ours-could-be-better.md","If an event does not start, \"load the last checkpoint\" is offered by the game itself.","If an event does not start, the game itself offers to load the last checkpoint.")]
for f,o,n in R:
    s=open(D+f,encoding="utf-8",newline="").read(); assert s.count(o)==1,(f,o)
    open(D+f,"w",encoding="utf-8",newline="").write(s.replace(o,n))
