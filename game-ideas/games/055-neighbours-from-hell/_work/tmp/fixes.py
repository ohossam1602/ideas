import sys, io
sys.stdout.reconfigure(encoding="utf-8")
B = r"D:/Omar Games/games/055-neighbours-from-hell/"
F = {}
def fix(name, old, new):
    F.setdefault(name, []).append((old, new))

fix("00-overview.md", "`images/` 96 pictures with notes. Codes such as P500, N12, R63 or RH32 are the numbers of single Steam reviews in our collection: P and N = originals, R = remaster.",
    "`images/` 100 pictures with notes. Codes such as P500, N12, R63 or RH32 are the numbers of single Steam reviews in our collection: P and N = originals; R, RB, RC, RP and RH = remaster.")

fix("01-gameplay.md", 'The round is the same after every restart: "learn his route once" and all is easy (P53, RB20).',
    'The round is the same after every restart: once you have learned his route, everything falls into place (P53, translated; RB20).')
fix("01-gameplay.md", '"a casino in the medicine cabinet?!" (RC63).', '"what the hell is some casino doing in the medicine cabinet?!" (RC63, translated).')
fix("01-gameplay.md", "Waiting for him to come round again is the most named reason for boredom in long tries (see 09-5).",
    "Waiting for him to come round again is a common complaint in long tries (see 09-4).")
fix("01-gameplay.md", '**Training 3, "Something for the expert".** The camera shows', '**Training 3, "Something for the expert"** (translated from the Polish guide). The camera shows')
fix("01-gameplay.md", '("Blowing the dog whistle will make the dog bark") and a line of text', '("Blowing the dog whistle will make the dog bark", `007-pause-menu-as-tv-magazine.jpg`) and a line of text')
fix("01-gameplay.md", '"When the whole chain works", one player writes, it is an "unbelievable high" (RP66).',
    'When the whole chain goes off perfectly, one player writes, the thrill is incredible (RP66, translated).')

fix("02-content.md", '| Training 3, "Something for the expert" | tiptoe, wake the dog, hide in the wardrobe |',
    '| Training 3, "Something for the expert" (translated) | tiptoe, wake the dog, hide in the wardrobe |')

fix("03-progression-and-economy.md", 'and "breakdown count not stored anywhere" is a real complaint (RC11).',
    'and one player complains that the number of breakdowns is recorded nowhere outside the level (RC11, translated).')
fix("03-progression-and-economy.md", "| a new gag every 40 seconds, but the same bathroom gags four times |", "| the same bathroom gags come up to four times |")
fix("03-progression-and-economy.md", "| best mix of new and known, say many |", "| best mix of new and known (guess) |")

fix("04-art-and-look.md", "**Not for ours:** naked figures on pictures, the dancing statue with holy meaning, real state signs.",
    "**Not for ours:** naked figures on pictures, holy figures used as decoration jokes, real state signs.")
fix("04-art-and-look.md", "Funny the first ten times. It is the most hated repetition of the game (09-4):",
    "Funny the first ten times. Its repetition is a common complaint (09-3):")
fix("04-art-and-look.md", 'Many fans found the result too smooth and "sped up", as if made by a program:',
    'Some players (about 7 of the newest 100 negative reviews) found the result too smooth and lost the clay charm:')

fix("05-story-and-characters.md", 'A critic of the remaster called all figures mean-spirited; a player called him',
    'A reader review on VGChartz finds the whole cast mean-spirited and unlikeable; a player called him')
fix("05-story-and-characters.md", "Many swear they heard real words in their own language (P627).",
    "One Chinese player says he heard real words of his own language in it (P627).")

fix("06-sound-and-music.md", "We could not listen to the game (the brief allows no video or program), so this file rests on what guides, critics and players describe.",
    "We did not listen to the game (no video or program was used), so this file rests on what guides, critics and players describe.")
fix("06-sound-and-music.md", '- **Chaos:** it "speeds up when things get crazy" (WorthPlaying, 28 August 2003, in our words).',
    '- **Chaos:** "when things get crazy, the tempo really picks up" (WorthPlaying, 28 August 2003).')
fix("06-sound-and-music.md", "TheXboxHub finds that the bouncy music grates after a while; Jeuxvideo in 2003: too repetitive.",
    "TheXboxHub finds that the bouncy music grates after a while; IGN's Tal Blevins criticised the small number of pieces that repeat (Russian Wikipedia).")
fix("06-sound-and-music.md", "All figures use **invented speech**, like the Sims (GameSpy in 2003 made this comparison).",
    "All figures use **invented speech**, in the spirit of The Sims (a comparison reported by the Russian Wikipedia).")
fix("06-sound-and-music.md", '"write to me if someone has translated them" (P273).', '"write to me if someone has translated them" (P273, translated).')
fix("06-sound-and-music.md", "| the most quoted sound of the game (P192, TV Tropes) |", "| a much quoted sound (P192, TV Tropes) |")
fix("06-sound-and-music.md", '| Lock of the front door disappears | "you may leave now" (R94) |', '| Lock of the front door disappears | tells you that you may leave (R94) |')
fix("06-sound-and-music.md", 'The half second between "he touches the thing" and the hit is without music accent.',
    'The half second between his touching the thing and the hit is without music accent.')

fix("07-controls-and-interface.md", "This is the main technical complaint about the remaster (about 32 of 100 negative reviews in one sample).",
    "Lost clicks are one of the two biggest technical complaints about the remaster (about 32 of 100 negative reviews in one sample).")
fix("07-controls-and-interface.md", '- Praise: works "very well by touch" (P152, P176 about tablets); criticism:',
    '- Praise: touch control works splendidly on a Windows tablet (P152, translated); criticism:')
fix("07-controls-and-interface.md", '| "the level page looks worse than the old one" (R1), "like a web game" (RB83) |',
    '| "the menu and level page are not as good as the old one" (R1, translated), "like a browser mini-game" (RB83, translated) |')
fix("07-controls-and-interface.md", '7. **Restart in one touch**, and "again from the start of this round".',
    "7. **Restart in one touch**, and a way to go back to the start of the current round.")
fix("07-controls-and-interface.md", "Hey Poor Player asked for it, waiting is the top reason for boredom.",
    "Hey Poor Player asked for it, and waiting is a common complaint.")
fix("04-art-and-look.md", '| Interface | takes a quarter of the screen, but has character | cleaner, "like a web game" (RB83, translated), covers objects |',
    '| Interface | takes a quarter of the screen, but has character | cleaner, "like a browser mini-game" (RB83, translated), covers objects |')
fix("images/index.md", "The first PC game had no such film, and players asked what the neighbour had done to deserve it.",
    "According to a VGChartz reader review the PC games had no such film; players asked what the neighbour had done to deserve it.")

total = 0
for name, pairs in F.items():
    path = B + name
    with open(path, encoding="utf-8", newline="") as fh:
        t = fh.read()
    for old, new in pairs:
        c = t.count(old)
        if c != 1:
            print("NOT APPLIED", name, c, old[:80])
            continue
        t = t.replace(old, new)
        total += 1
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(t)
print("applied", total)
