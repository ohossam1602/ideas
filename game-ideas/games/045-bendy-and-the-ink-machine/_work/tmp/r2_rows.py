rows=[
("02-content.md","Version 2.1.0 gave the fairground its own camera speed."),
("01-gameplay.md","One never got past it (P901), one could not have done it without a guide (P990)"),
("09-what-players-disliked.md","15 reviews tell of trouble with it, one of them never got past it (P901, translated), one turned the game off there (N506)"),
("01-gameplay.md","Today only chapter 2 draws by chance: the bin with the keys"),
("01-gameplay.md","Two later reviews still speak of random places in chapter 3 (N532 from 2022, N948 from December 2025, translated); the wiki says otherwise."),
("01-gameplay.md","The players who write about it are rather annoyed (N720; P237, translated, who had played the chapter three times for it)."),
("03-progression-and-economy.md","Hunters give up (N1074, N1085)"),
("09-what-players-disliked.md","said by somebody who saw the game for the first time that week"),
("09-what-players-disliked.md","| 2026 | New stutter on some PCs (P1050) |"),
("09-what-players-disliked.md","In the shooting booth the mouse turns far too fast (N650, translated), its setting resets itself (N586)"),
("02-content.md","Mouse too fast, impossible at low frame rate (N112, N315, N650)"),
]
for f,o in rows:
    t=open('../../'+f,encoding='utf8').read(); print(f,t.count(o),o[:60])
