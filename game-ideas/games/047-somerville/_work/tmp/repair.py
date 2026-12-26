import sys
sys.stdout.reconfigure(encoding="utf-8")
BASE = "../"
E = []  # (file, old, new)
def rep(f, old, new): E.append((f, old, new))

# ---------- 06 sound ----------
F="06-sound-and-music.md"
rep(F,"| Composers | Dominique Charpentier (piano) and Matteo Cerquone, who was also head of sound | Wikipedia, press kit, Steam news |",
"| Composers | Dominique Charpentier and Matteo Cerquone, the audio director, who was here credited as a composer for the first time | Wikipedia, press kit, Steam news; Cerquone |")
rep(F,"| Sound programming | Jay Steen | press kit |",
"| Sound team | Cerquone and Jay Steen (audio code) for most of the time; later Adi Keltsh and Arron Amo-Travers, near the end Barney Oram and Lewis James | press kit; Cerquone |")
rep(F,"| Podcast with the sound director | 39 minutes, September 2023; only its page could be read, not the talk itself | Cane and Rinse |",
"""| Podcast with the sound director | 39 minutes, September 2023; only its page could be read, not the talk itself | Cane and Rinse |
| Conference talk | "I Know What You Did Last 'Somerville'" by Cerquone and Steen; only its page was read, not the talk | GDC Vault |

Where "Cerquone" is named as the source, it means the audio director's interview on A Sound Effect, 29 September 2023.""")
rep(F,"**Style:** slow, bare piano with electronic pads. The piano stands for the family and for rest; low electronic pulses and noise stand for the aliens and for flight. Press Start hears \"an unsettling thrum\" under \"hopeful piano melodies\".",
"""**Aim:** very little music, on purpose: nothing tells you in advance what is about to happen. "There is no music to anticipate what is about to happen and when the game throws music at you, it's usually more of a reminder to slow down, sit back, and digest what you've just experienced." (Cerquone) In three words he calls the sound cinematic, foreboding and atmospheric.

**Style:** slow, bare piano with electronic pads (Finger Guns: "a fusion of piano and synths"). Our reading (guess): the piano stands for the family and for rest, low electronic pulses and noise for the aliens and for flight. Press Start hears "an unsettling thrum" under "hopeful piano melodies".""")
rep(F,"**Dosage:** very sparing. Long stretches have only surroundings and footsteps. Music marks a few moments: drive home, first look outside, reunion, last scene. One reviewer put the pad down twice just to listen (Finger Guns).",
"**Dosage:** very sparing. Long stretches have only surroundings and footsteps. The one moment where the sources name music is the drive home at the start (TheGamer, Finger Guns). Where the other pieces play: not found in the saved pages or the reviews, and the track titles alone do not show it. One reviewer wrote: \"I put my controller down a couple of times to just breathe it in.\" (Finger Guns)")
rep(F,"| Walkers | no separate description found; the same machine groans are meant | Where the threat stands |",
"| Walkers (the makers call them stalkers) | guttural, almost voice-like noises, made from processed recordings of cabbage, chard, fennel, flour, oranges, peppers, rice crackers, rotten wood, rubber and cellophane. They run as silent loops that the speed and turning of the walker's bones make audible; the throat voice is heard only while the head turns; footsteps and mood are re-mixed with its speed (Cerquone) | Where it is and what it is doing: hurried when it runs, relaxed and less \"talkative\" when it idles or scans |")
rep(F,"| Melting | starts as a trickle, grows to a gooey ooze with the amount, comes from the exact direction | You hit the right spot, and how much is left |",
"| Melting | starts as a trickle, grows to a gooey ooze with the amount, comes from the exact direction; made from the same recordings as the walkers' voice (Cerquone) | You hit the right spot, and how much is left |")
rep(F,"| Hardening | no description of the sound found; one burst with sparks in the picture | Now you may step |",
"""| Hardening | made, like the melting, from recordings of materials that stand for liquid turning hard (Cerquone); no description of how the result sounds was found. In the picture it is one burst with sparks | Now you may step |
| Lamp you can use | sounds and flickers more as you come near; changes and grows again when you touch it, until the power breaks out (Cerquone, with matching picture cues) | This is your tool, and you are at it |
| Resistance weapons and gear | built from the same sediment recordings (Cerquone) | Humans use the alien matter too |
| Among the abducted children | the audio director's own breathing, heartbeat and blood flow, recorded with a stethoscope and mixed with sediment sounds; the hero's breath and steps turn muffled; the pods and the children in them are silent (Cerquone) | A womb: a sacred, protected place |""")
rep(F,"| Drones | warbles and chatter with their own melody and rhythm; a Turkish player greets \"beatboxing\" aliens | One is near; mood; the three-part rhythm of their words |",
"| Drones | warbles and chatter with their own melody and rhythm; a Turkish player greets \"beatboxing\" aliens. Made from the sediment recordings; rolling loops whose loudness follows their speed, and small extra sounds only when a drone turns its head (Cerquone) | One is near; mood and character (fear, curiosity); the three-part rhythm of their words |")
rep(F,"5. **Pad and sound work together.** A PC player says \"The haptic feedback is brilliantly timed with the audio effects.\"; PSU praises the same on PlayStation 5.",
"""5. **Pad and sound work together.** A PC player says "The haptic feedback is brilliantly timed with the audio effects." On PlayStation 5, PSU praises the haptics, adaptive triggers and lightbar as a support of the storytelling; it says nothing about their timing with the sound.
6. **Lamps call you.** The nearer you are to a lamp you can use, the more it sounds and flickers; at your touch it changes again (Cerquone).
7. **The world warns before the beam arrives.** In the forest, trees and leaves shake louder as a purple beam nears; at the festival, tents, flags and shutters do the same, which shows the places in danger and hurries you into shelter. In shelter the mix changes a little (Cerquone).
8. **The answer gets loud.** When the beam pulls a parasol open and so gives you shade, all other sound drops by a few decibels and the opening becomes the sound that counts (Cerquone).
9. **Mixed like a film.** Many places were first mixed on a video of a playthrough, as for a film, then rebuilt as rules in the game. The game runs two "listeners", one on the hero and one on the camera, and can read how large the hero is on screen, so that a tiny figure far off does not breathe loudly into your ear (Cerquone).""")
rep(F,"- Use silence before a threat, but give the flight a pulse.",
"""- Use silence before a threat, but give the flight a pulse.
- Let sound point to the way: the usable thing sounds louder as you near it, and the rest ducks when the way out appears.""")

# ---------- 07 controls ----------
F="07-controls-and-interface.md"
rep(F,"| Turning wheels | You draw circles with the stick and feel the weight |",
"| Turning wheels | You draw circles with the stick and feel the weight (guess: no source found that describes the movement; the guides only say to use or turn the wheel) |")
rep(F,"At launch one player needed 20 tries at the well |",
"At launch one player gave up on the well after about 20 tries (N10) |")
rep(F,"14 wide strips, one picture each,","14 narrow upright strips side by side, one picture each,")
rep(F,"separate loudness for sounds and music (PlayStation shop)","individual audio volumes (PlayStation shop)")

# ---------- 09 dislikes ----------
F="09-what-players-disliked.md"
rep(F,"Translations are marked.\n",
"Translations are marked. The order is by weight for a new game, not strictly by count: point 10 (about 18 plain complaints) stands before points 12 and 13 because it also lies behind much of the anger about the end (point 2).\n")
rep(F,"nearly always as the weakest part; some feel that it is half of the game.",
"nearly always as the weakest part. Three reviews give the mine and caves a share of the game: a third (P187), 40 % (P365), at least 50 % (N166).")
rep(F,"- **How often:** 17 negative reviews mention chases, most of them annoyed; sudden death is a common side remark.\n",
"""- **How often:** 17 negative reviews mention chases, most of them annoyed; sudden death is a common side remark.
- **The reason:** the way and the timing are learnt only by dying, and a failed run gives little sign of what to do better (N522, N204). The weak points of the controls cost lives here: diagonals on the pad (N146), keys that stick (N486), bad camera angles (N213).
""")
rep(F,"- **How often:** 19 (4 %), much more in the first week.\n",
"""- **How often:** 19 (4 %), much more in the first week.
- **The reason:** the PC version leans on the pad and went out with few options. At release the keyboard hardly worked: a hotfix of 17 November 2022 mended most keyboard faults, full screen came only with Patch 1, and support for all foreign keyboards only with Patch 4 (Steam news). The menu still offers few choices (07, section 4).
""")
rep(F,"- **How often:** about 5 for the bars, about 3 for darkness in the negative group; a few more in the positive one.\n",
"""- **How often:** about 5 for the bars, about 3 for darkness in the negative group; a few more in the positive one.
- **The reason:** every shot is framed as a wide cinema picture (letterboxed even on 16:9, PCGamingWiki) and much of the game is lit very darkly (04, section 5). There is no switch for the bars and no brightness setting, so a player can undo neither.
""")
rep(F,"- Patches 1 to 4 (December 2022 to August 2023) were welcomed; praise rose after each.",
"- Patches 1 to 4 (December 2022 to August 2023) brought repairs (Steam news). Kind reviews did not become more after Patch 1 of 1 December: Steam's months show 59 % in November and 59 % in December 2022; of the collected reviews of 1 to 15 December, 55 % are kind (only 38 reviews). The rise came after Patch 2 of 16 December: 79 % in January 2023, from only 39 reviews. The other months of 2023 move between 61 % and 93 % on small numbers (Steam review history).")

# ---------- 02 content ----------
F="02-content.md"
rep(F,"| Places come back changed, cars turned to stone, purple power |",
"| No powers at first: blue and then red are given back; places come back changed, cars turned to stone, then the purple power |")
rep(F,"Reviewers place the best parts in chapters 2, 5, 11 and 13 and the weakest in 6 and 7. Several players felt that the mine takes 40 to 50 % of the time; one said",
"Our own mapping of the praised and blamed scenes to chapters (no review ranks chapters by number; guess): the best parts fall in chapters 2, 5, 11 and 13, the weakest in 6 and 7. Three reviews give the mine and caves a share of the game: at least 50 % (N166), 40 % (P365) and a third (P187, in Portuguese). One player said")
rep(F,"| 12 | Cannon | Blue, red, both, twelve times, faster and faster |",
"| 12 | Cannon | Hold blue until the drones' mass moves on, red to turn it to stone, then both until it is gone; twelve times, faster and faster. He has no purple power yet, and no source says what both triggers do here (Gamer Journalist) |")
rep(F,"| 13 | Cars on the motorway |",
"""| 13 | The house again | He has no powers. Follow the dog, fetch its food, go back to the cellar and take the first soldier's hand: blue is back. Move a beam and melt a way out with the lamp (Gamer Journalist) |
| 13 | The mine again | A purple light drops him into the flooded mine. Swim to the trapped man, take the beam off him and take his hand: red is back. Take a flare, melt the room, harden the ground and climb (Gamer Journalist) |
| 13 | Cars on the motorway |""")

# ---------- 01 gameplay ----------
F="01-gameplay.md"
rep(F,"5. **Freeze a danger:** a walker under a lamp, or a car that races towards you, turns to stone (`051-walker-turned-to-stone.jpg`).\n",
"""5. **Freeze a danger:** a walker under a lamp, or a car that races towards you, turns to stone (`051-walker-turned-to-stone.jpg`).

**The powers are taken away once and given back.** The dream of chapter 13 begins at home on the sofa, and the hero brings neither blue nor red into it. He gets blue again in the replayed cellar, where the first soldier holds out a hand as before; later red again from the trapped man in the replayed mine; and only then purple on the air strip (Gamer Journalist, guide to chapters 11 to 13, whose "Chapter 12" is our 13; a player, P260, in Chinese, also says that he gets red and blue back).
""")
rep(F,"| Cannon in 12 | 12 rounds of blue, red, both; the last two rounds are short taps |",
"| Cannon in 12 | 12 rounds of blue, red, both (both held until the drones' mass is gone; this is before the purple power, and no source says what the two do together); the last two rounds are short taps |")

# ---------- 03 progression ----------
F="03-progression-and-economy.md"
rep(F,"| 13 | **Purple:** pull and break | The dream itself can be melted | hour 3.5 |",
"| 13 | Blue and red are gone at first and given back (replayed cellar, replayed mine); then **Purple:** pull and break | The dream itself can be melted | hour 3.5 |")
rep(F,"3. **A loss is used once, and well.** After the river the hero is hurt and his power fails. It comes back through his wife's hand. That is the only moment when the story changes the controls.",
"3. **A loss is used twice.** After the river the hero is hurt and his power fails; it comes back through his wife's hand (chapters 9 to 11). In the dream of chapter 13 he starts with neither power and gets them back one by one: blue from the first soldier in the replayed cellar, red from the trapped man in the replayed mine (Gamer Journalist; a player, P260). Both times the story changes what the buttons can do.")

# ---------- 04 look ----------
F="04-art-and-look.md"
rep(F,"All pictures are in `images/`, with source and note in `images/index.md`.",
"All pictures are in `images/`, with source and note in `images/index.md`. The art director was Georgi Simeonov, credited as artist (Wikipedia; Develop Conference speaker page); paintings of his from 2019 and a final overpaint of 2022 are in the art article of 24 February 2023.")
rep(F,"(players feel that they fill 40 to 50 % of the game)",
"(three reviews put the mine and caves at a third, 40 % and at least half of the game: P187, P365, N166)")

# ---------- 05 story ----------
F="05-story-and-characters.md"
rep(F,"| 13 | He wakes on the sofa at home. Fireworks instead of falling slabs. The dream has holes; he melts it. He meets copies of places and people from his way.",
"| 13 | He wakes on the sofa at home, without his powers. Fireworks instead of falling slabs. In the replayed cellar the first soldier reaches out again and gives him blue; the dream has holes, and he melts it. In a replayed mine the trapped man gives him red again. He meets copies of places and people from his way.")

# ---------- images index ----------
F="images/index.md"
rep(F,"family by the gate |","family by the gate. He has no powers here: blue and red are gone at the start of the dream |")
rep(F,"a round hole with white-blue edges opens to red ground behind |",
"a round hole with white-blue edges opens to red ground behind (blue has just been given back in this replayed cellar) |")
rep(F,"the red burst shows as a bent glowing line, a purple ring of light behind |",
"the red burst shows as a bent glowing line, a purple ring of light behind (red works again only after the replayed mine) |")
rep(F,"three soldiers who stand as dark shapes in front of a giant sun |",
"three soldiers who stand as dark shapes in front of a giant sun; here the purple one gives the third power, after blue and red were given back earlier in the chapter |")

# ---------- 00 overview ----------
F="00-overview.md"
rep(F,"| Team size |",
"| Art director | Georgi Simeonov, credited as artist; his concept paintings stand in the makers' art article | Wikipedia; Develop Conference speaker page; Steam news 24 February 2023 |\n| Team size |")

# ---------- 12 sources ----------
F="12-sources.md"
rep(F,"| https://steamspy.com/app/1671410 | 2026-12-25 | Rough estimate of owners, marked \"out of date\" by the site itself |",
"""| https://steamspy.com/app/1671410 | 2026-12-25 | Rough estimate of owners, marked "out of date" by the site itself |
| https://gdcvault.com/play/1034329/ | 2026-12-25 | Page of a conference talk by the audio director and the audio programmer on the game's sound (talk not seen) |
| https://www.developconference.com/speakers/georgi-a-simeonov and https://www.developconference.com/speakers/matteo-cerquone | 2026-12-25 | Short lives of the art director and the audio director (00, 04, 06) |""")
rep(F,"| Achievement guide of a player with step numbers; list of guides |",
"""| Achievement guide of a player with step numbers; list of guides |
| https://steamcommunity.com/sharedfiles/filedetails/?id=2915876858 | 2026-12-25 | A player's guide "How to understand the alien language?": words in colours (01, section 3), child drawings and the Family First scene (02), a reading of the plot |""")
rep(F,"| Page of the talk with the head of sound (talk not heard) |",
"""| Page of the talk with the head of sound (talk not heard) |
| https://www.asoundeffect.com/somerville-game-audio/ | 2026-12-25 | Interview with audio director Matteo Cerquone, 29 September 2023: music, sounds, clues, mix (06; also 00, 01, 02, 04, 05) |
| https://gamedeveloper.com/business/jumpship-co-founder-dino-patti-reacquires-studio-from-thunderful | 2026-12-25 | Patti buys the studio back, February 2025 (00, timeline) |
| https://www.yardbarker.com/video_games/articles/thunderful_layoffs_affect_jumpship_the_somerville_team_thunderful_bought_to_make_a_sequel_to_somerville/s1_17144_41257017 | 2026-12-25 | Layoffs of November 2024 and the sequel that was being made (00, 02) |
| https://80.lv/articles/limbo-producer-reaquired-his-own-indie-studio-after-selling-it-in-2022 | 2026-12-25 | A second report of the buy-back |
| https://www.magzter.com/stories/Puzzle-Gaming/Edge/DARK-SECRETS | 2026-12-25 | Beginning of the Edge article about the game |
| https://www.videogamer.com/?p=96547 | 2026-12-25 | Early report of June 2017 on the announcement of the game |""")
rep(F,"| cryptopolitan.com, gematsu.com | refused | Second source for sale and closing of the studio |",
"| cryptopolitan.com, gematsu.com | refused | Their reports on the sale and closing of the studio; GamesBeat, Game Developer and Yardbarker (section 5) carry these facts |")
rep(F,"| pcinvasion.com | leads to Prima Games | Its review |",
"""| pcinvasion.com | leads to Prima Games | Its review |
| exophase.com, psnprofiles.com | refused | Shares of the achievements on PlayStation |
| familygamingdatabase.com | refused | A second list of accessibility options |
| mobygames.com | refused | A full list of credits |
| interfaceingame.com, unity.com/case-study/jumpship | address dead | Pictures of menus; a study of the engine work |
| steamcommunity.com guide ?id=3390284508 (in French, on the end dialogues) and the announcements page | paused by the shared tool, not read | A second reading of the end dialogues |""")
rep(F,"- Steam shows 14 November 2022, all others 15 November (time zones).",
"""- Steam shows 14 November 2022, all others 15 November (time zones).
- Gamer Journalist's page on the meaning of the endings says that the woman who gives the third power is the pilot who crashes into the house (the first soldier); Wikipedia and a player (P260) name the purple soldier, and the manual follows them.""")

# ---------- apply ----------
texts = {}
problems = []
for f, old, new in E:
    if f not in texts:
        texts[f] = open(BASE+f, encoding="utf-8", newline="").read()
    c = texts[f].count(old)
    if c != 1:
        problems.append((f, c, old[:110]))
    else:
        texts[f] = texts[f].replace(old, new)
if problems:
    print("NOTHING SAVED")
    for p in problems: print(p)
    sys.exit(1)
for f, t in texts.items():
    open(BASE+f, "w", encoding="utf-8", newline="").write(t)
print("saved", len(E), "edits in", len(texts), "files")
