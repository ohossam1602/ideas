import re,os
def sub(f,prs):
    t=open(f,encoding="utf-8").read()
    for a,b in prs:
        if a not in t: print("MISSING",f,a[:70])
        t=t.replace(a,b)
    open(f,"w",encoding="utf-8").write(t)
sub("05-story-and-characters.md",[
("An envelope with 1,000 credits lies on the doorstep; burn it and 2,000 follow.","Somebody brings 1,000 credits; burn them and 2,000 follow."),
("comes with a plaque that says, politely, how little your work is worth (`003`, P76)","comes with a plaque and little praise: your work could be better (`003`, P76)"),
("a forger, a night train, Obristan.","a forger, a train, Obristan (P530, P550)."),
("Two tiny figures without faces; the embrace takes three seconds","Two tiny figures without faces, and yet the embrace is remembered (P364, P530, P793's mirror N793)"),
("## Themes","""## Smaller meetings

| Meeting | Source |
|---|---|
| A fan of the national team without an ID card offers his pennant for the way in; hung on the wall it brings a fine | P139, P205 |
| Two spies want the same file, each says the other is the bad one; you choose which copy to hand over | P107 |
| A forger's customer pushes over two passports, alike but for the name | P8 |
| Reporters try to enter with only a press card | P51, P633 |
| A woman refuses to leave the window | P8 |
| Somebody needs an operation that only Arstotzka offers | P117, P608 |
| A traveller is against vaccination | N935 |
| An athlete is accused of murder; a newspaper matters | N200 (told in half a sentence, course not found) |
| A guest praises the family picture to distract you | P117 |
| A person let in with a wrong weight blows himself up in the yard, and the next paper reports it | P51 |

## Themes""")])
sub("05-story-and-characters.md",[("(P364, P530, P793's mirror N793)","(P364, P530, N793)")])
sub("07-controls-and-interface.md",[("the rulebook must be leafed through while the clock runs (P783); the transcript is small.","the rulebook must be leafed through while the clock runs (P783)."),
("P784 thanks it for \"a bit of breathing room\"; P835 and N844 are left","\"a bit of breathing room\" (P784); others are left"),("with one-letter faults in a pixel font |","with one-letter faults in a pixel font (P835, N844) |")])
sub("08-what-players-liked.md",[("n","n")])
sub("12-sources.md",[("Play times are those at the moment of reading;","Play times are those when the review was written;")])
sub("00-overview.md",[("own count, play time at the moment of reading","own count, hours when the review was written"),
("Picture names are files in `images/`.","Pictures in `images/` are named by file; `007` is short for the file that begins with 007.")])
sub("09-what-players-disliked.md",[("had less than 2.2 hours when they were read, 268 less than one hour","had less than 2.2 hours when they wrote, 268 less than one hour")])
# full names in 04
names={n[:3]:n for n in os.listdir("images") if n[:3].isdigit()}
t=open("04-art-and-look.md",encoding="utf-8").read()
t=re.sub(r"`(\d{3})`",lambda m:"`"+names[m[1]]+"`",t)
open("04-art-and-look.md","w",encoding="utf-8").write(t)
