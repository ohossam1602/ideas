# Inside: sound and music

Sources: an interview with the sound director (MCV, 2015-07-23), the report on his talk "A Game That Listens" (Game Developer, 2016-07-22), an interview with a former level designer (Medium/Kotaku UK, 2018), Wikipedia, press reviews and our own reading of 2,095 Steam reviews. We could not listen to the game ourselves and the talk is on a video site that refuses programs; so single sounds are described from these sources, and gaps are marked.

## 1. In short

- **Composers and sound designers:** Martin Stig Andersen, with SØS Gunver Ryberg. Andersen also made the sound of Limbo.
- **Middleware:** Wwise inside Unity (PCGamingWiki; title of a studio talk).
- **Style:** hardly any music, hardly any silence either. Rooms hum, machines groan, water presses on the ears. Now and then a faint, glassy synthesizer tone rises and disappears.
- **The one voice** is breath.
- **Prizes:** best audio at the Game Developers Choice Awards; best audio design from Edge for 2016 (Wikipedia). Nominated for best music and sound at The Game Awards 2016.
- **Players:** about 28 % of the positive reviews praise the sound (our count, about 283 of 999). About 20 of 1,096 negative reviews complain that there is no or too little music.

## 2. The music

| Question | Answer |
|---|---|
| How much? | very little. "no background music for majority of the game" (P754); guides and reviews name only single moments |
| When? | mostly together with danger or wonder, or to pull the player on. "Musical cues, soundtracks that faintly play in the background" (P814); one negative reviewer: music, when there is any, fits the moment (N415) |
| What does it remind people of? | a dark drone: a player names the bands Sunn O))), Swans and Godspeed You! Black Emperor "doing sound check" (P806) |
| Model of the composer | cheap horror films of the 1980s with synthesizers, but only as a vague memory: he did not want a real synthesizer score |
| Why this mood? | "haunting tones often contrast with something horrible taking place"; faint echoes of synths shall draw the player on "like a siren song" (Andersen, MCV) |
| Songs, singing, lyrics | none |
| A separate album | not found in our sources |

**How the special colour was made:**

1. Play a synthesizer sound into a **real human skull** with small transducers.
2. Record what comes out with contact microphones on the bone.
3. Clean and restore the result. It sounds "sombre, chill" (MCV). A player explains it well: one hears it as one hears one's own head from inside (P985).
4. Mix with the grain of early **12-bit** samplers and delays.
5. Send all of it, live in the game, through a copy of a big 1980s studio reverb (convolution). This glues footsteps, machines and tones into one space.

(For our own work: a skull is not needed. A wooden box, a metal pipe, a water tank or a ceramic pot with contact microphones gives a colour of its own.)

## 3. The key sounds

| Sound | Where | What it tells the player |
|---|---|---|
| Breath of the boy: calm, quick, panic, gasping after diving, held | always | how near the danger is, how long the air lasts |
| Heartbeat | when hunters come close or he hides (P38, P800) | you are nearly caught |
| Footsteps, changing with the ground: earth, leaves, metal, wet floor | always | place and weight; being alone |
| Dogs barking far away, then nearer | 1.8 and all dog scenes | run now, before you see them |
| Rain | forest edge, farm | gloom, cover |
| Corn against cloth | cornfield (N29) | closeness |
| Lorries, humming cables, transformers, fans | everywhere | something is still running here |
| Steps of the row in time and the whirr of the camera | queue (P92) | the beat you must keep |
| Alarm or signal before the wave, blast, falling dust | bridge | the clock of the level |
| Muffled ringing when the head goes under water | all water (N29) | other rules now |
| Sonar-like and metallic echoes under water | submarine (P985) | size of the dark space |
| Grunts and groans of the husks | mine and later | they are heavy, clumsy, perhaps alive |
| Tune from loudspeakers and a tape recorder, made of three different tones (P583) | beside orb 5 and in one more place (Kotaku) | the hidden code: each direction of the lever has its own tone |
| Wet slapping, many moaning voices | Huddle | many people, pain, strength |
| Nothing | after a leap into water, after a wave | relief (P305) |

The whole tune has 14 notes in two halves of seven (see `01-gameplay.md`, section 10).

## 4. Breath: the best idea of the sound

- Real breathing was recorded from relaxed to panic. The program blends between these rhythms without a break, depending on what is happening.
- **The sound leads the animation:** the rise and fall of the chest is driven by the data of the breathing sound, not the other way round (MCV).
- It takes the place of three interface elements at once: the stamina bar, the danger sign and the air bar.
- Players name it as the thing that ties them to the boy: "That simple audio touch wordlessly gives you a connection to the protagonist" (P806). Others: "I can hear you breathe" (P42), his panting in an empty room (P474), sobs of fear (P957).
- A studio talk was given on this subject alone ("The Boy From INSIDE", AES 2016). Its text could not be opened by us.

**Weak side:** the air limit under water is given only by three clouds of bubbles and by breath; some players drown without understanding why. "There's no breath bar to warn you when you'll drown." (P864, still positive).

## 5. Sound as a rule of play

1. **The wave.** Sound and flash come before each blast. Movement, lamps and hiding places follow this beat. The studio hooked such scenes to the time of the music instead of the less steady time of the game (MCV).
2. **The queue.** The steps of the others give the rhythm; whoever listens has it easier than whoever looks.
3. **Dogs.** One hears them before one sees them, so sound is the warning and the picture the punishment.
4. **The code.** A tune is the only key to the hidden ending. A player can solve it by ear.
5. **Machines.** Different clicks and groans tell whether a lever has reached its end (general impression from reviews that praise "real" machine sounds, P5, P523).

## 6. Dying and starting again

This is the most useful technique for our own team:

- In most games music and speech start again with each new try, and that annoys. Playdead treats a death and a loading of the game as two different things.
- After a **death** sound and music flow on through the black picture; the mix changes softly into the living state. Time in the player's room does not jump back, so the music does not either.
- After **loading** a game on another day, the start sounds are played again, because now one wants to hear them.
- For each such case there is a separate mix and transition (MCV).
- The talk calls a game without this feedback a "dancer unable to hear" the music. Here the game listens to the sound and waits for it.

## 7. Sound made early

- The sound man was in the project from the start, not at its end. He could ask for a change of level when a scene became tiring to the ear, and the team could ask him for a new build-up that spans a whole part.
- **The cornfield** had no rain at first. He put the sound of rain in, everybody loved it, and the scene was changed to fit (interview Buchardt).
- **The Huddle** had its sound before it had its shape: five to seven improvised-theatre actors were tied together and moved through a wood while he recorded their steps (Buchardt). Voices and body sounds came from the performance group SIGNA (Wikipedia). In addition, "oily naked people getting slapped with pieces of meat" (PC Gamer).
- Character sounds were recorded, built into the game and then recorded again to fit the way they are used (MCV).

## 8. Voices

- No spoken word in the whole game. No name is called, no guard shouts a sentence.
- The boy: breath, gasps, a cry in a fall, sobs.
- Husks: small grunts, noticed by a developer as a loving detail (James Cox, Game Developer, 2016).
- Because there is no speech, nothing had to be dubbed; only the menus are translated (14 languages on Steam).

## 9. Sound of the menus

- The title fades silently into the first scene. Scrolling and choosing have different clicks; "resume" makes no sound at all, so that one is back in the world at once (James Cox, Game Developer, 2016).

## 10. Technical side

| Point | State |
|---|---|
| Output | stereo named on Steam; PCGamingWiki lists more details without a clear state |
| Volume | one slider for everything, ten steps (`003-options-volume.jpg`) |
| Separate music, effects, voice | no |
| Subtitles or sound captions | none. No speech, but bark, wave signal and code are not shown as pictures either |
| iPhone, iPad | the mute switch silences the loudspeaker, which looks like a fault to many (Playdead FAQ) |
| Vibration | on or off; PC only with Xbox-type controllers; two players missed it (N237, N564), another found it weaker than in Limbo (P17) |
| Fault | no sound on a Mac (N643) |

## 11. What players say

**Liked**

- "The sound design in this video game is my favorite I have ever experienced." (P412)
- Sounds change with distance and with walls in between; this alone makes suspense (sense of P50).
- The forest chase: barking that grows without a dog in sight, the leap, the splash, then everything is mute under water (P305).
- Many advise headphones and a dark room (P19, P81, P412).
- Because music is so rare, it works like an alarm: when you hear a melody, you will freeze, writes a Russian player (sense of P605).
- The effect can be too strong: one player finished the whole game with the sound off, because he could not bear the pressure, and listened to it only afterwards (P299).

**Disliked**

- "there's literally no music, just footsteps" (N650). It makes some sleepy (N634, N564) or feels unfinished: "the game is just SILENT" (N158).
- "the constant ambient drone actually became a little grating after a while" (P806).
- Without music the ending has less force (N634).
- No own volume for tones and effects.

**What this means:** sparse sound works when something happens. In long empty walks (see 09-2) the same silence turns into boredom. The complaint about missing music and the complaint about empty ways are often in the same review.

## 12. For our own game

1. **Give the hero one bodily sound that never stops** (breath, a rattle, a bell, a wet step) and let it carry fear, effort and health.
2. **Let sound come before the picture** in each threat, one to three seconds earlier.
3. **Hang timed scenes on the beat of the sound**, never on the frame clock, and show the same beat by light for people who do not hear it.
4. **Keep the music running through death.** Separate transitions for "try again" and "load".
5. **Choose one physical object as the filter of our world** and send all tones through it.
6. **Three or four real themes** at the turning points (first wonder, first friend, change, end). This answers the criticism without giving up the quiet.
7. **Empty walk = sound event.** When the hands have nothing to do, the ear gets something: a passing train, a radio far away, a flock of birds.
8. **Sliders for music, effects and hero;** a switch for sound pictures (barking mark, wave ring, notes of a code as colours).
9. **Bring in the sound person in the first month** and let him or her change levels.
