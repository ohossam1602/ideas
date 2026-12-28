# PowerWash Simulator: sound and music

I could not listen to the game (rule: no videos, no programs). Descriptions of how things sound come from the studio's posts, the press and the reviews; what I only conclude is marked "guess". Read 2026-12-25.

## 1. The most important facts

| Fact | Source |
|---|---|
| There is **no background music** during jobs, on purpose. Music was "something that we originally planned to leave to players to choose in the background": lo-fi, metal or a podcast | Dev Log 27, 2021-09 |
| Three sounds carry the game: the **water**, the **bell** ("ding") when a part is finished, and the quiet **surroundings** | dev logs, reviews |
| Sound studio: Lowrider Sound, for all sound work. Composer: Dan Bibby | Dev Log 11, 14, 42; Wikipedia |
| Sound tool: FMOD, engine Unity | PCGamingWiki |
| No spoken dialogue: nobody talks to you, so no subtitles are needed | PCGamingWiki: "No speech"; one player hears people talking out of sight (N765) |
| Exceptions with music: the Carousel (its own fairground tune), the song in the credits | Dev Log 27; Dev Log 63 |
| Credits song: "Make It All Shine" by Green Gills, sold alone on Steam since 2022-11-02 for 1.99 US dollars | Steam |

## 2. The bell

- It rings when a part is clean enough. In the same moment the part flashes white and its money is paid. Ear, eye and purse say the same thing together (`006-finished-part-flashes-white.jpg`).
- **It was an accident.** The bell was "originally intended as a placeholder". When the team noticed "the almost Pavlovian dopamine rush it provided, there was no turning back" (Kirsty Rigden, futurlab.co.uk, 2023-04-26).
- Since then the whole game is built around it. "The ultimately satisfying distribution of DINGs is something that is now foundational in the design of every new job" (same page).
- On PlayStation 4 and 5 the bell also comes out of the small loudspeaker in the controller, in your hands, together with the sounds of changing nozzles and placing ladders (update 1.4, 2023-08; God is a Geek).
- The studio counts **bells per square metre**. Dirt Bike: one every 8 seconds. Skatepark: about two a minute (Dev Log 70). About 15,000 bells in the whole game (Steam news, 2025-05-29).
- Levels were rebuilt for it: three playground towers had one bell each and now have about twenty each (Dev Log 51). In the cab of the steam engine many tiny parts ring one after the other, as a reward after long smooth surfaces (Dev Log 58).

**In the words of players**

| Quote | Review |
|---|---|
| "the white noise of the water + the little ding you get as you complete a section is an instant dose of dopamine" | P188, 50 found it helpful |
| "Every ding and noise after cleaning a part of the objective brought a rush of dopamine" | P715 |
| "What would gaming be without ding noises, you know?" | N560, and this is a negative review |

About 30 of 999 positive reviews name the bell of their own accord (own count). TechRaptor, which gave only 5 of 10, still says the bell shoots "a small dose of serotonin straight into your brain".

**Where the bell goes wrong**

1. It comes too early: a part rings while you are still in the middle of it, and the rest of the dirt simply vanishes (09-9).
2. It does not come: 99 percent, and no sound tells you where the last speck is (09-1). Here a sound could have helped, and there is none.
3. It is always the same. A tiny screw and a whole roof sound alike (guess from all sources; nobody mentions a difference).

## 3. The water

- One steady rush as long as you hold the button; white noise, close to the sounds that people use to fall asleep.
- The sound changes with the angle of the jet and with the material it hits. A Japanese player praises this: even the sound of the hit changes with nozzle and material (P788, translated).
- In the options you can change not only its loudness but also its **tone** and its **echo**. "I also really love how you can change the sound tone of the water" (P404). Rare and clever: the sound you hear for 40 hours can be made darker or lighter.
- Praise: "O barulhinho do jato d'água ... é tão satisfatório" = the little noise of the jet is so satisfying (P93). An Italian player gives the sound 10 of 10 and says the water puts you in a trance (P96, translated).
- Against: "The powerwashing noise gets kinda obnoxious after you have been playing for a while" (N64). For one player it causes headaches, so they play without sound (P464).

**Meaning:** any sound that runs for hours must change a little all the time and must be adjustable. A continuous spray setting makes this even more important, because then the water never stops.

## 4. The surroundings

- Each place has its own quiet carpet of sound: cars, dogs and birds in the suburb (P174), approaching trains in the subway (Dev Log 42), a distant booming in the Tree House wood, which the story uses as a riddle (TV Tropes).
- Steps have their own sound and their own slider.
- The carpet is so thin that some do not hear it: "There is no music, no ambience, just the sound of the pressure washer" (N258, stopped after 0.6 hours).
- In the VR version, where you wear the world on your head, the same silence felt "eerie"; the tester put on albums and podcasts "just to make things feel a little more normal" (UploadVR, 2023-11-06).

## 5. The silence: good or bad?

**Good for many.** About 122 of 999 positive reviews say they play beside a podcast, audiobook, music or series (own count). "This is what I call a podcast game" (P718, 112 found it helpful). "I finished a whole audio book while playing through the campaign" (P677, 105). The game leaves the ears free, and this makes it part of the daily life of its players. No other choice in the sound brings so much love.

**Bad for some.** About 20 reviews of the 1,986 miss music, 9 negative and 11 positive ones (N156, N258, N312, N365, N450, N597, N698, N772, N831; P48, P125, P223, P239, P393, P470, P506, P557, P626, P711, P914; own count by word search, hits read). The press sees it more sharply: for GameSpew the lack of music is "the only thing that detracts a little"; COGconnected calls the game "hurt" by it.

**Why both are right:** people with their own sound do not need any. People who sit down without headphones and without a podcast get a very empty room. The game never tells them that it was made to be played with their own music.

## 6. The options menu (`021-audio-options.jpg`)

| Group | Sliders |
|---|---|
| All | Master Volume, button "Reset audio defaults" |
| Water | Water Volume, Water Tone, Water Reverb Mix |
| Menus and signals | UI Volume, Non-Diegetic Volume, Ambience Tone |
| Surroundings | Ambience Volume, Ambience Reverb Mix, Footsteps Volume, Music |

Eleven settings: far more than usual, and made for people who love quiet sounds. The studio wanted "to make even ASMR streams a possibility" (Dev Log 11; ASMR = videos of soft sounds that calm people). But the names are made for technicians: hardly any player knows what "Non-Diegetic" means (it is sound that only the player hears, not the figure).

## 7. Faults in the sound over the years

- March 2022: the sound could not be turned off (patch notes 0.8).
- June 2023: after each start the settings fell back to the defaults although the menu showed something else (known issues of the SpongeBob update; mended later).
- 2024 and 2025: a guest in co-op heard all sounds of the job one after the other when joining (Shrek pack; mended).
- TechRaptor (Xbox One, 2022): "Sound design tends to be buggy".
- There is no word of a sound that helps blind or weak-sighted players, and none that leads to the last dirt.

## 8. How sound helps the play

| Moment | Job of the sound |
|---|---|
| While washing | white noise: empties the head |
| Part finished | bell: reward, and a sign to move on without looking at the bar |
| Hidden part washed blind | the bell is the only proof that you hit it (TechRaptor describes this behind vents and benches) |
| New message | small signal; you decide when to read |
| Rides, lamps, trains | machines get their voice back when they are clean |
| Credits | the only full song in the game, after 40 hours of quiet. This contrast is a large part of the tears at the end (guess) |

## 9. What a new game should take from it

1. Find the one short sound for "done" on the first day and build the levels around it.
2. Let that sound **grow**: small parts a small tone, large parts a deep one; a row of quick successes climbs a scale; the last part of a room closes the melody. Nobody has done this in a cleaning game so far as I found.
3. Put a **radio in the world**: silence, nature, soft music, or the player's own files. Off by default is fine, but offer it in the first minute.
4. Say clearly at the start that the game likes company: play it beside your music or podcast.
5. Keep tone and echo sliders for every sound that lasts for hours. Use plain names, such as Water darker or brighter.
6. Let a soft sound get warmer as you come close to the last dirt. That answers the biggest complaint without a single arrow on the screen.
7. The world should get a new sound when it is clean: a fountain that runs, a sign that hums, birds that come back.
