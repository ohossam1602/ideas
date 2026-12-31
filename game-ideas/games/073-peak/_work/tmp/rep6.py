f="02-content.md"; t=open(f,encoding="utf-8").read()
for x,y in [
("A wig after the singer Ironmouse at the concert of December 2025; meant for her alone, players found it, nobody could keep it","A wig made for Ironmouse, a guest of the concert in December 2025; meant for her alone, but players found it. Nobody could keep it"),
("| Backflip | Killed a friend at the top, just before the helicopter | N564 |","| Backflip (counted here as an emote, a guess) | Killed a friend at the top about when the helicopter came (N564); P313 fell through a hole after showing one | N564, P313 |"),
("| Compass | Shows the way; without it P22 could not find the way up. How it works was not found |","| Compass | P22 lost it and could not find the way up any more; what it points at was not found |")]:
    assert t.count(x)==1,x
    t=t.replace(x,y)
open(f,"w",encoding="utf-8",newline="\n").write(t)
