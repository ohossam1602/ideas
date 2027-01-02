def ed(f,pairs):
    t=open(f,encoding='utf-8').read()
    for a,b in pairs:
        c=t.count(a)
        if c!=1: print('!!',f,c,a[:80]); continue
        t=t.replace(a,b)
    open(f,'w',encoding='utf-8').write(t); print(f,'ok')
ed('08-what-players-liked.md',[
("- **Quote:** \"You really have to screw up in order to earn a game over\" (Limited Run Games,",
 "- **Reason:** the body slips all the time, so the game stays pleasant only if a slip costs little. That is what players themselves praise (numbers are single positive reviews): \"its like a rage game but its pretty forgiving and casual so its fun\" (P953); \"frequent and fast loading checkpoints\" for the times one gets stuck (P522); \"a reasonable amount of lock on when picking up objects\" (P180); a German player finds every task demanding but the game \"always fair\" (translated, P6, 88).\n- **Quote:** \"You really have to screw up in order to earn a game over\" (Limited Run Games,"),
])
ed('00-overview.md',[
("Free on Steam since 25 Apr 2023 as \"Octodad (Student Edition)\" |",
 "One of the eight winners of the student showcase at the Independent Games Festival 2011 (press kit). Free on Steam since 25 Apr 2023 as \"Octodad (Student Edition)\" |"),
("| Languages | English voices;",
 "| Difficulty | at least three steps: Easy, Medium (also called normal), Hard; see `01-gameplay.md`, section 4 |\n| Languages | English voices;"),
])
ed('04-art-and-look.md',[
("big eyes and smooth skin at the end.",
 "big eyes and smooth skin at the end (that the stages run from left to right is our guess from the title of the picture, \"character progression\")."),
("(plan with coloured zones, `091-church-level-plan-march-2012.jpg`).",
 "(plan with coloured zones, `091-church-level-plan-march-2012.jpg`; that the red and blue boxes are zones for camera and events is our guess)."),
("| not explained in our sources; guess: hint or cold shine (`025-inside-the-frozen-food-row.jpg`) |",
 "| not explained by the makers. In the frozen food row one stands near the pizza that is being looked for (`025-inside-the-frozen-food-row.jpg`), and a Steam guide says that the cereal to fetch has \"a glowing effect on it\"; so probably a hint at the thing wanted (guess) |"),
])
ed('05-story-and-characters.md',[
("The moment the whole game waits for lasts seconds.",
 "The moment the whole game waits for lasts seconds. Players feel it too: \"a hasty conclusion\" (Steam review P180); two French reviews call the end disappointing (translated, N110, P292). Others love it (see `08`, point 3)."),
("The last one is the best idea and the most weakly used (one button).",
 "The last one is the best idea and the most weakly used (one button; our judgement). The makers say so themselves: it \"was not the big impactful moment we hoped it would be\" (post-mortem, part 3)."),
])
ed('07-controls-and-interface.md',[
("| Grab and let go | one button (R1 on PS4) | click once, not hold |",
 "| Grab and let go | one button: R1 on PS4 (Stevivor, trophy guide), A on the Xbox 360 pad (Digital Trends) | click once, not hold |\n| Glance with the camera | D-pad, in the direction pressed | one player, who finds it \"not helpful\" (P180); another says that one can only look a little to the left and right (translated, P238) |\n| Lie down flat | B on the pad of a Steam guide's author | he used it under the X-ray machine in Medical Mess; no other source names it |"),
("| Windows 8 touch screens | supported (Steam) | not found |",
 "| Windows 8 touch screens | supported (Steam) | one player: great for the first hours, then \"an exercise in tedium\"; on Windows 10 crashes and a pause button that did not work (N280, Oct 2016) |"),
("| PS Vita | pad, or two players on one device, one on each side | not found |",
 "| PS Vita | its own sticks and buttons, or two players on one device, one on each side | one player who began on the Vita remembers it fondly (P949); nothing about comfort was found |\n| Apple TV | the App Store page lists PlayStation, Xbox and MFi pads for the app; whether the remote of the Apple TV works was not found | not found |"),
("which of these the picture shows was not found |",
 "which of these the picture shows was not found. Guess: orange is the whole game and blue this level, since the makers speak of \"level and game timers\" (post-mortem, part 2) |"),
("Free Play is added after the story.",
 "Free Play is not in this picture; for when it opens see `03`, section 2."),
("- **Settings known from patch notes and press kit:** difficulty;",
 "- **Settings known from patch notes, press kit and reviews:** difficulty (at least Easy, Medium or normal, Hard; see `01`, section 4); \"Auto Mode Switch\", the automatic change between arm and legs (patch note of 25 Apr 2014, which names it for the Mac trackpad);"),
("- Explanations pop up when the pointer rests on a setting (patch note).",
 "- Explanations pop up when the pointer rests on a setting (patch note). A model of Octodad bounces about in the options menu, so that one can compare how he looks and moves with other video settings (P337)."),
("Where the limbs are shared out was not found (guess: in the CO-OP line of the main menu);",
 "Who works which limb can be chosen (Kotaku; P66, P622, P698: \"Co-op lets you pick which players control which limbs\"); where in the menus was not found (guess: in the CO-OP line of the main menu);"),
("- With two players one has the legs and the other only one arm: a player finds this unfair and asks for more ways to split.",
 "- In the usual split for two, one has the legs and the other only one arm: a player finds this unfair and asks for both arms against both legs (P674). Others play left side against right side (P471, P514), so the setting allows more than that player found (our reading)."),
("| two triggers held for hours: pain in hand or wrist named in at least 6 reviews (own reading) |",
 "| every step is steered by hand: pain in hand, wrist or fingers named in 7 reviews (own reading; three of them name the mouse, none a pad; see `09`, point 15) |"),
("| Easy mode in which watchers hardly see you |",
 "| Easy, on which the suspicion bar does not fill except in the cases that end the try at once (TV Tropes) |"),
("4. No way to untangle legs except wriggling; the first game had a hidden \"go limp\" key (Q); for this one none was found.",
 "4. No sure way to untangle legs except wriggling. The first game had a hidden \"go limp\" key (Q). Here one Steam guide names B on the pad for lying down flat; whether it frees a caught leg is not said."),
])
ed('11-how-ours-could-be-better.md',[
("**Answers 09-10.** Hold one second:",
 "**Answers 09-10.** (Octodad has at most a button for lying down, which one guide names and the game hardly seems to teach; see `07`, section 2.) Hold one second:"),
("**Answers 09-3.** The hands stay the same, the feeling changes. A list to start from:",
 "**Answers 09-3, 09-13.** The hands stay the same, the feeling changes. No state takes the limbs away without giving something in return, as the one-button swim does. A list to start from:"),
("**Answers 09-13.** The last order needs each body state once,",
 "**Answers 09-4 (the finale is a chase with loss) and `05`, section 8, point 1 (the reveal is over in seconds).** The last order needs each body state once,"),
("warm and funny at once (08-3, 09-13);",
 "warm and funny at once (08-3; `05`, section 8, point 1);"),
])
