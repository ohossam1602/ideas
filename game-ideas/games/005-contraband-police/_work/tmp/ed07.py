import io
def edit(p,pairs):
    s=io.open(p,encoding="utf-8").read()
    for a,b in pairs:
        assert s.count(a)==1,(p,a[:70],s.count(a))
        s=s.replace(a,b)
    io.open(p,"w",encoding="utf-8",newline="\n").write(s)
edit("07-controls-and-interface.md",[
("All keys can be changed. Two complaints:","All keys can be changed; the keys that open the mission and inspection notices (F1, F2) only since 6 August 2025 (Steam news). Two complaints:"),
("\"Verified\" since 15 July 2025, with an extra magnifier for papers; docking station supported (Steam news) |",
 "\"Verified\" since 15 July 2025, with an extra magnifier for papers; a \"Performance Mode\" switch in the video settings since 24 July 2025; docking station supported (Steam news) |"),
("The whole display can be reduced (setting \"User interface\"), and outline, enemy marks, hints and plan can be switched off one by one.",
 "The whole display can be reduced (setting \"User interface\"; since June 2025 down to money only, Steam news), and outline, enemy marks, hints and plan can be switched off one by one."),
("After each car a short message, and with F1 a card \"Audit\"","After each car a short message, and with F1 a card \"Audit\" (since 14 May 2025 the report also opens by itself when the inspection is complete, Steam news)"),
])
print("ok")
