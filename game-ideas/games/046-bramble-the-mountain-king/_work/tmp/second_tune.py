p="/home/user/gmwork/games/046-bramble-the-mountain-king/_work/tmp/second_repair.py"
s=open(p,encoding="utf-8").read()
R=[
("(crashes that wipe the only save are still reported until December 2025, see 09)","(crashes that wipe the only save are reported until December 2025, see 09)"),
("Crashes and broken scripts that wipe the only save are reported","Crashes and broken scripts that wipe or ruin the only save are reported"),
("Later, never repaired: a crash or a broken script wipes the only save (N230","Later, never repaired: a crash or a broken script wipes or ruins the only save (N230"),
("**Lost saves, never repaired:** a crash or a broken script wipes the only save","**Lost saves, never repaired:** a crash or a broken script wipes or ruins the only save"),
("A crash or a broken script can wipe it (N230, 27 December 2024;","A crash or a broken script can wipe or ruin it (N230, 27 December 2024;"),
("| **A crash or a broken script wipes the only save** |","| **A crash or a broken script wipes or ruins the only save** |"),
("P635 calls the motion and depth blur better than in any other game.","P635 finds the motion and depth blur better than in any other game that the player remembers."),
("N300 (translated, Polish), N394, N425 (translated, Lithuanian), about 1% of the negative reviews.","N300 (translated, Polish, only as a warning to buyers), N394, N425 (translated, Lithuanian), about 1% of the negative reviews."),
("N204 finds satanic pictures worn out in horror and out of place.","N204 finds such pictures overdone in horror and says that they break the mood."),
("On PC all of this can be changed only by hand: blur and grain in the file Engine.ini (N38, P60), the bars with outside tools (PCGamingWiki; N206 finds that it looks odd). The steps stand in 07.","On PC the blurs and the grain can be taken out by hand in the file Engine.ini (N38, P60), the bars with outside tools (PCGamingWiki; N206 finds that it looks odd); see 07."),
("N1 (April 2023), P125 (November 2023, translated, Russian)","N1 (April 2023), N35 (May 2023, translated, Chinese: a ledge could be climbed only after loading), P125 (November 2023, translated, Russian)"),
("N305 (September 2025), P823","N305 (September 2025: \\\"more softlocks\\\" than hard parts), P823"),
("(GE-Proton helped P861, and P936 finished the game smoothly on Linux with it, June 2026, translated, Portuguese; several","(GE-Proton helped P861, and P936 finished the game on Linux with it and says that it runs smoothly, June 2026, translated, Portuguese; several"),
("Players of Bramble ask for the same: six negative reviews turn against the satanic and occult scenes (N169, N204, N250, N300, N394, N425; 09-15), and N204 stopped playing because of them. So the two rows on mixing and on the mother cost nothing and win players (my judgement).","Players of Bramble point the same way: six negative reviews name the satanic and occult scenes (N169, N204, N250, N300, N394, N425; 09-15), N300 only as a warning, and N204 stopped playing because of them. So the replacements for the mixing and for the mother take away a reason to turn away (my judgement)."),
]
for o,n in R:
    assert s.count(o)==1,(s.count(o),o)
    s=s.replace(o,n)
open(p,"w",encoding="utf-8").write(s)
