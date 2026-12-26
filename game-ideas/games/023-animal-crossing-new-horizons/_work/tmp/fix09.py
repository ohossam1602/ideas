p=r'D:\Omar Games\games\023-animal-crossing-new-horizons\09-what-players-disliked.md'
t=open(p,encoding='utf-8').read()
reps=[
("Vice argued the game is not meant to be ground at all; the pressure comes from players who treat it so.",
 "Vice argued that \"Animal Crossing isn't a game you grind.\" but that New Horizons sometimes invites the grind mentality, above all where it borrows from the mobile game Pocket Camp."),
("Slant found villagers have little to say after the first exchange of a day.",
 "Slant noted that villagers give just one unusually short snippet the first time they are spoken to each day."),
("- **Press:** Polygon's late-2021 \"final review\" said the need to rush was gone once the updates were over, which it saw partly as a relief.\n",
 "- **Press:** Polygon (October 2021) described islands abandoned within the first year and players restarting from zero for the 2.0 update.\n"),
("- **What:** seasonal events repeat every year, hand out themed items and have little play; the first egg hunt (Bunny Day 2020) flooded the island with eggs.",
 "- **What:** seasonal events repeat every year, hand out themed items and have little play; the first egg event (Bunny Day 2020) was the most criticised."),
("- **Reason:** events arrive by patch and then rerun; fishing and bug contests lost rivals.",
 "- **Reason:** events arrive by patch and then rerun; the fishing and bug contests are no longer a competition against villagers (P109)."),
("- **Change:** version 1.1.4 (6 April 2020) \"Adjusted the appearance rate of some Bunny Day eggs\" after the complaints (the patch note gives no reason; the link to complaints is a guess).",
 "- **Change:** version 1.1.4 (6 April 2020) \"Adjusted the appearance rate of some Bunny Day eggs\" (the patch note gives no reason; that complaints caused it is a guess)."),
]
for a,b in reps:
    assert a in t, a[:60]
    t=t.replace(a,b)
open(p,'w',encoding='utf-8',newline='\n').write(t)
