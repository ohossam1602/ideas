import io
def edit(p,pairs):
    s=io.open(p,encoding="utf-8").read()
    for a,b in pairs:
        assert s.count(a)==1,(p,a[:70],s.count(a))
        s=s.replace(a,b)
    io.open(p,"w",encoding="utf-8",newline="\n").write(s)
edit("01-gameplay.md",[
('and the game shows a green "MATCH" or a red "no match". It also','and the game shows a green "MATCH" if they agree. It also'),
('(the Russian guide writes "Arkistantsy", probably Acaristan itself, guess)','(the Russian guide writes *Arkistantsy* (transliterated), probably Acaristan itself, guess)'),
])
edit("05-story-and-characters.md",[
('The nation of chapter 8 is called "Arkistantsy" in the Russian text, probably Acaristan itself, guess.','The nation of chapter 8 is called *Arkistantsy* (transliterated) in the Russian text, probably Acaristan itself, guess.'),
('on the other a "liberating" war against a neighbour (P289)','on the other a "liberating" war (translated) against a neighbour (P289)'),
])
edit("04-art-and-look.md",[
('green means "checked and right" (','green means checked and right ('),
('About 42 positive reviews name "always men" or "same faces".','About 42 positive reviews mention that only men appear or that faces repeat.'),
])
edit("07-controls-and-interface.md",[
('a line joins both and a label says "Match" or "No match".','a line joins both and a green label "MATCH" shows that they agree.'),
('| You cannot mark a line as "checked and fine", so you lose your place | P938 |','| You cannot mark a line as checked and fine, so you lose your place | P938 |'),
('an "all fine" tick would help |','a tick for everything fine would help |'),
])
edit("06-sound-and-music.md",[('| "deficit" of music (P92) |','| "deficit" (translated) of music (P92) |')])
edit("08-what-players-liked.md",[('"word search" is a second count','*word search* is a second count')])
edit("09-what-players-disliked.md",[
('a "repair this scene" button','a *repair this scene* button'),
('("gunplay" and "attacks too often")','(*gunplay* and *attacks too often*)'),
('the game says "partly correct" or takes money, but not which stamp, date or window.','the game reports only a partial success (N932) or takes money, but not which stamp, date or window.'),
('tiny difference between "too near" and "lost"','tiny difference between too near and lost'),
])
edit("11-how-ours-could-be-better.md",[('with "arrive at once" as a choice','with *arrive at once* as a choice')])
s=io.open("images/index.md",encoding="utf-8").read().split("\n")
for i,l in enumerate(s):
    if l.startswith("| 022-"):
        assert l.count("Unload [E]")==1; s[i]=l.replace('"Unload [E]"','"Unload [E]" (translated)') if '"Unload [E]"' in l else l.replace("Unload [E]","Unload [E] (translated)")
    if l.startswith("| 040-"):
        assert l.count('"Leave me alone!"')==1; s[i]=l.replace('"Leave me alone!"','"Leave me alone!" (translated)')
io.open("images/index.md","w",encoding="utf-8",newline="\n").write("\n".join(s))
print("ok")
