import sys
def fix(p, a, b, n=1):
    s = open(p, encoding="utf-8").read()
    assert s.count(a) == n, (p, a[:60], s.count(a))
    s = s.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
L = "08-what-players-liked.md"
D = "09-what-players-disliked.md"
G = "01-gameplay.md"
fix(L, "read in full (25 December 2026).", "read, long ones shortened (25 December 2026).")
fix(L, "- **Press:** mostly critical of it: Prima Games finds two hours too little for the play to develop; Hey Poor Player sees a reason to come back only in the hidden achievements (see 09, point 6).",
       "- **Press:** mixed: Prima Games finds two hours too little for the play to develop; Hey Poor Player counts under 3 hours and sees reasons to come back, the hidden achievements and the look (see 09, point 6).")
fix(L, "- **Press:** Todas Gamers describes feeling pity for the pigs.",
       "- **Press:** Todas Gamers writes of pity for the pigs, and of feelings for the chicks and pigs that the writer's small daughter shared.")
s = open(L, encoding="utf-8").read()
i = s.index("### 14. The moment of flight")
s = s[:i] + """### 14. The moment of flight
- **What:** in the last chapter wings open the whole picture; the city can be crossed freely.
- **How often:** not often: 26 positive texts mention the flying (word search without the music titles) and only a handful praise it (P200, P1162, P1355, P1415); more find it slow, loose or odd (P861, P1288, P1366, P1425, P1437).
- **Why:** after hours in which any high fall killed, the air belongs to her (own judgement).
- **Players:** "The part of the game where you fly feels eerily similar to how it feels in my dreams when I am trying to fly away from danger." (P200) · "finally feeling freedom (as a bird should)" (P1355)
- **Press:** Prima Games calls it "a very nice movement upgrade".
- **For a new game:** give a long-wanted ability at the end, and make it quick and exact to steer.
"""
open(L, "w", encoding="utf-8", newline="\n").write(s)
fix(D, "- **Press:** Finger Guns and Multiplayer.it note there are no secrets.",
       "- **Press:** Finger Guns and Multiplayer.it note there are no secrets; Hey Poor Player disagrees and sees reasons to return (hidden achievements, the look).")
fix(D, "- **How often:** N376 and patch list.", "- **How often:** 2 reviews (N376, N77) and the patch list.")
fix(D, "one French player asks whether the studio still exists, as nothing has come from it in five years (N376).",
       "one French player asks whether the studio still exists, as nothing has come from it in five years (N376); a Chinese player wrote in November 2023 that the telephone bug is old and the author does not fix it (N77).")
fix(D, "long stretches of walking or holding one direction while the scenery plays; at least 40 reviews, 24 of them negative, call it a walking simulator, an animated film or an interactive movie (word search).",
       "long stretches of walking or holding one direction while the scenery plays. The words walking simulator, short film or interactive movie appear in 40 reviews, 24 of them negative, nearly always about this game (two reject the label: P847, P878).")
fix(D, "ledges and ladders that do not always catch, heavy turning.", "ledges and ladders that do not always catch, heavy turning; the flight at the end is slow or loose too (P1288, P1366, P1425, P1437).")
fix(G, "No danger, slow (P818, P1437); not explained (P808, N97)", "No danger, slow (P1425, P1437); not explained (P808, N97)")
fix(G, "some did not know that the button has to be held (P8, P750, N318), others report a bug where the call cannot be taken at all (N77, N104, P883).",
       "some did not know that the button has to be held (P8, P750, N318, P883), others report a bug where the call cannot be taken at all (N77, N104).")
fix(G, "It plays as a reward (own judgement); a few players say they felt free at last (P1355, P1131).",
       "It plays as a reward (own judgement); one player writes of finally feeling free (P1355), another finds it slow (P1437).")
fix(G, "but the hatch, the long press and the flying cost many players time, and some gave up (09, point 10).",
       "but the hatch, the long press and the flying cost some players time, and some gave up (09, point 10).")
fix("05-story-and-characters.md", "- **Fails for many:** the play explains", "- **Fails for part of the players (09, point 3):** the play explains")
fix("05-story-and-characters.md", "| Upsets many players without giving them any say |", "| Upsets some players strongly (09, point 16) and gives them no say |")
fix("06-sound-and-music.md", "the bird children hum it in their trials (N373) | many | high |",
    "the bird children hum it in their trials (N373) | PlayStation Universe, Capsule Computers, P135, N373 | high |")
fix("06-sound-and-music.md", "| Piano quartet in C minor | Brahms | end credits | P883 | one source |",
    "| Piano quartet in C minor | Brahms | at the ending | P883 | one source |")
fix("00-overview.md", "half of the Steam players had 3.3 h or less in total", "half of the Steam reviewers had 3.3 h or less in total")
fix("02-content.md", "| \"you can do it\" under giant lips | Light shower station (`022-youglow-station-with-subtitle.jpg`) |",
    "| \"you can d...\" under giant lips (the rest is cut off) | Youglow station (`022-youglow-station-with-subtitle.jpg`) |")
fix("images/index.md", "the lips sign \"you can do it\"", "a lips sign that reads \"you can d...\" (cut off)")
fix("05-story-and-characters.md", "| Showing children or animals killed by the player with no choice |",
    "| A prophecy of a chosen bird, and a box from which she comes out with wings | Can be read as fortune-telling or magic; the game does not explain the box | A plan found in old files, and wings built in a workshop from scrap |\n| Showing children or animals killed by the player with no choice |")
print("done")
