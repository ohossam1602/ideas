import io
def edit(p,pairs):
    s=io.open(p,encoding="utf-8").read()
    for a,b in pairs:
        assert s.count(a)==1,(p,a[:70],s.count(a))
        s=s.replace(a,b)
    io.open(p,"w",encoding="utf-8",newline="\n").write(s)
edit("05-story-and-characters.md",[
("the gold kingdom Erkei with a queen nobody chose.","the gold kingdom Erkei, ruled by Queen Keilana II."),
("You have no name in the campaign and speak little; the head of the slides wears dark hair and a blue shirt (`025`).",
 "You have no name in the campaign and speak little; the story slides show you with dark hair, a blue shirt and, after the first lost fight, a bandaged head (`025`)."),
("| **Nikola Roznikov** | light blue shirt, cap (`090`) | former commander; you play him in Inspector Mode | see below |",
 "| **Nikola Roznikov** | no picture that can be tied to him | former commander; in Inspector Mode the 2023 announcement gives you his role | see below |"),
("**A dark joke in the order of the modes:** in Inspector Mode you build up the ruined post as Nikola Roznikov (Steam news, 2023-10-05).",
 "**A dark joke in the order of the modes:** in Inspector Mode you build up the ruined post as Nikola Roznikov, according to the announcement of the mode (Steam news, 2023-10-05); the mode screen of the PS5 version speaks instead of a young police academy student (`090`), so the makers may have changed it."),
])
edit("01-gameplay.md",[
("**Inspector Mode** (free update, 5 October 2023). You are Nikola Roznikov, the former commander, and rebuild a ruined post.",
 "**Inspector Mode** (free update, 5 October 2023). You rebuild a ruined post, as Nikola Roznikov, the former commander (launch news), or as a young police academy student (mode screen of the PS5 version, `090`)."),
])
print("ok")
