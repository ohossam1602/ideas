import io
def edit(p,pairs):
    s=io.open(p,encoding="utf-8").read()
    for a,b in pairs:
        assert s.count(a)==1,(p,a[:70],s.count(a))
        s=s.replace(a,b)
    io.open(p,"w",encoding="utf-8",newline="\n").write(s)
edit("07-controls-and-interface.md",[("| Result of the check | F1 | Accept a mission | F2 |",
 "| Main Notifications (opens the result of the check; SteamAH) | F1 | Mission Notifications (accept or decline a mission; SteamAH) | F2 |")])
print("ok")
