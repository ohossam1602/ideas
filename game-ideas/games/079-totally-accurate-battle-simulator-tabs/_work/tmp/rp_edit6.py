exec(open('_work/tmp/rp_edit1.py',encoding='utf-8').read().split('# ---- 00')[0])
f='02-content.md'
rep(f,"| Who | What he found |","| Review | What it says |")
rep(f,"which brought new campaigns with them; he counts three |","which brought three new campaigns with them |")
rep(f,"a hidden map that one opens; he forgot how |","a hidden map that one opens; how, the player had forgotten |")
rep(f,"The found units; without a star are those that a source calls secret:","In the table a star marks units that no source calls secret in so many words:")
rep(f,"N698 used what he calls the game's own cheats, probably these tools (guess), to get past a level.","N698 used \"cheats\" of the game itself (translated), probably these tools (guess), to get past a level.")
rep('07-controls-and-interface.md',"its player-against-player circle is the one part of the community he calls unfriendly (P968, August 2026, translated)","the player-against-player circle of the phone game is named as the one unfriendly part of the community (P968, August 2026, translated)")
f='/home/claude/gmwork/checks/079-1.md'
rep(f,"was put in and tested against its review or news post; all 26 were right.","was put in with fixes.py and then tested against its review or news post (the row on 04 against the picture list). 24 stand as given; two in 09 were raised further by the recount (search for secrets 6 instead of 4, insulted by the achievement 3 instead of 2).")
for k,v in F.items(): open(k,'w',encoding='utf-8').write(v)
