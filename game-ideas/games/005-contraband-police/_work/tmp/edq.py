import io
def edit(p,pairs):
    s=io.open(p,encoding="utf-8").read()
    for item in pairs:
        a,b=item[0],item[1]; n=item[2] if len(item)>2 else 1
        assert s.count(a)==n,(p,a[:70],s.count(a))
        s=s.replace(a,b)
    io.open(p,"w",encoding="utf-8",newline="\n").write(s)
edit("01-gameplay.md",[
('The board carries cards such as "Smuggler #2: driver age 37", car colour,','The board carries cards headed "Smuggler #2" and so on with one fact each, such as driver age 37 (`068-clue-card-and-age-tool.jpg`), car colour,'),
(' They shout when you cut their seats: "Hey! What do you think you\'re doing!?"',''),
('"Wake up, comrade. We will be there soon."','"Wake up, comrade. We will be there soon." (translated from the Russian subtitle, `021`)'),
('| "What did I miss?" |','| Players could not see what they had missed |'),
])
edit("02-content.md",[
('Newspaper "The Voice of Acaristan" (three pages read:','Newspaper "The Voice of Acaristan" (masthead in `085` to `087`; three pages read:'),
])
edit("05-story-and-characters.md",[
('"one of the most corrupt agencies in the country" as a loading screen says (`091`).','"one of the most corrupt agencies in the country" (translated from the Russian text of a loading screen, `091`).'),
('"List of unneeded professions": artists,','"List of unneeded professions" (translated): artists,'),
('Cars with more than three faults are banned "before the Olympic Games" (`070`)','Cars with more than three faults are banned in a notice headed "Preparation for the Olympics" (translated; `070`)'),
('"My people will come for me"','"My people will come for me" (translated subtitle, `008`)'),
("| **Officer Borkov** | black beard, bullet-proof vest (`008`) |","| **Officer Borkov** | dark reddish-brown beard, bullet-proof vest (`008`) |"),
('"Careful, where are you going?"','"Careful, where are you going?" (translated)'),
('- "Yesterday I was performing in the theater and as of today I\'m supposed to be a janitor" (PS5 picture of chapter 3).','- "Yesterday I was performing in the theater and as of today I\'m supposed to be a janitor" (the driver Akim Savchuk, an actor, PS5 picture `062`, chapter 3).'),
])
edit("06-sound-and-music.md",[
('"In the Field a Birch Tree Stood" and "Oh, It Is Not Evening"','"In the Field a Birch Tree Stood" (translated) and "Oh, It Is Not Evening" (translated)'),
('"Careful, where are you going?" when you nearly hit Novik | P595 |','"Careful, where are you going?" (translated) when you nearly hit Novik | P595 |'),
])
edit("07-controls-and-interface.md",[
('message card with picture: "Correct inspection, perfect, 100" | `006`','message card with picture: the title for a right check, the pay and the line "Perfect inspection!" (translated from the Russian screen) | `006`'),
('6. Offer the calm options in the first five minutes: "Do you want raids? Yes, few, none."','6. Offer the calm options in the first five minutes: *do you want raids? yes, few, none.*'),
])
edit("09-what-players-disliked.md",[
('| 6 | "I must do everything myself": errands and idle colleagues','| 6 | I must do everything myself: errands and idle colleagues'),
('### 6. "I must do everything myself": errands and idle colleagues','### 6. I must do everything myself: errands and idle colleagues'),
('Rules like "more than three defects" are unclear (is a missing roof one? P992).','Rules like "more than three technical defects" (translated, `070`) are unclear (is a missing roof one? P992, translated).'),
('each special mission needs a "do it another way" and a "skip" after two failures.','each special mission needs a second way through and a skip after two failures.'),
])
edit("10-similar-games.md",[
('; "Contraband Patrol Simulator" (Switch, 22 January 2026); "Border Police: Contraband Simulator 2026" (PC and Xbox, 31 December 2025).','.'),
('a model for our "picture of the missed thing".','a model for our picture of the missed thing.'),
])
edit("11-how-ours-could-be-better.md",[
('"I come from the north harbour"','*I come from the north harbour*'),
('"The left tail light was broken."','*The left tail light was broken.*'),
('and "start this day again".','and *start this day again*.'),
('("only blue lorries need form B")','(*only blue lorries need form B*)'),
('"Read me the number!"','*Read me the number!*'),
('one key for "what did I miss".','one key for *what did I miss*.'),
('"hidden fish of the day"','*hidden fish of the day*'),
])
print("ok")
