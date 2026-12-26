# Amnesia: The Dark Descent: Sound and music

"(code)" = our own reading of the open source code. Player numbers are counts from the 2,036 reviews read.

## 1. Who made it

| Part | Name | Source |
|---|---|---|
| Music | Mikko Tarmia (Finland; also did the Penumbra games) | Wikipedia; indiegamefans, 2021 |
| Environment sounds | Tapio Liukkonen | indiegamefans, 2021 |
| Daniel | Richard Topping | Destructoid; TV Tropes |
| Alexander | Sam Mowry | Destructoid |
| Agrippa | Bill Corkey | DualShockers |
| Justine (side story) | Emily Corkery | TV Tropes, trivia |
| Wilhelm and his men | Dan Zullo | TV Tropes, trivia |
| the mother and the girl | Lani Minella | TV Tropes, trivia |

Award: Excellence in Audio, Independent Games Festival 2011.

## 2. The music

- Made from samples of real instruments only, **no synthesizers** (Tarmia, soundctrl interview, 2012).
- Tarmia did not play the game while composing. He worked from pictures and descriptions of events, made quick sketches per event and polished them in the last weeks. He got no reference tracks.
- The soundtrack album is only 34 minutes long, while a play-through takes about 8 hours (indiegamefans). Music is used sparingly.
- Short pieces of one to two minutes, dark orchestral, sometimes piano, often closer to "soundscapes" than songs (Cubed3, 2015). The calm Back Hall uses acoustic guitar with a choir; "Theme for Unknown", one of the longest, uses an organ far in the background.
- Figures have their own themes with variations; Daniel's is three notes and returns in the menu, the Guest Room and at diaries (fan list, TV Tropes).
- Full track list: not found (the music database refuses programs, the album page is gone).

## 3. How the music follows the monsters (code)

Each monster carries three layers. They lie over the music of the area.

| Layer | Starts | Ends |
|---|---|---|
| Danger | a monster has been near for 2 seconds; fades in over 6 seconds | 6 seconds without one; fades out over 6 seconds |
| Search | the monster looks for the player; fades in over 1.5 seconds | waits 1.2 seconds, fades out over 5 |
| Attack | the hunt; lies over "search" | same as search |

- The area music comes back where it stopped. All monster music stops when the player dies.
- The danger layer can play although the monster has already turned away, so only looking gives certainty. A fan list names this as a source of fear; one reviewer says the noise at the door never ended (N152).
- Hard Mode switches the danger music **off**: no warning (Frictional, 2018).

## 4. Key sounds and what they tell

| Sound | What it means | Detail (code) |
|---|---|---|
| Dry crackle | the dark is eating your sanity | three strengths: above 75, 50-75, below 50. Made by crushing egg shells at a microphone (Grip, 2014) |
| Heartbeat | sanity is low | up to three times faster as sanity falls |
| Panting, whimpering | very low sanity or wounds | every 0.5 to 5 seconds |
| Deep breath with a blue flash | a puzzle is solved, sanity returns | fans call it the most welcome sound of the game |
| A voice that notices, a voice that gives up | a servant heard or saw something; it stops searching | the player learns both |
| Splash, splash | the water monster | one per second when it walks, every 0.6 seconds when it runs: the only way to judge how far it is |
| Footsteps behind you, each nearer and quicker | a trick of low sanity | nobody is there |
| Roars and earth tremor | the Shadow | |
| Piano from another room | something plays in the Archives and stops when you come near | fixed scene |
| A girl sobbing, voices, whispers | memories and sanity events | the world's sound drops to about 40% during a memory |
| Blows on wood | a servant is breaking the door | five to ten blows (editor values) |
| Thunder, wind, creaks | the castle itself | the official level guide places wind behind windows and creaks behind walls |

## 5. How sound helps play

1. **Warning before sight.** Grip: a sound cue before the monster gives the player time to worry (Den of Geek).
2. **Distance.** Splashes and footsteps show where the danger is without a map or an arrow.
3. **Own noise counts.** A falling chair, a thrown stone or running brings a servant to that spot; a throw can lure it away.
4. **Imagination.** Players built long, tense situations for themselves "only because of a few sound effects" (Grip, "Gaps of the Imagination", 2017).
5. **Teaching.** Voices of the past often speak the solution next to the machine.
6. **Barrier for deaf players.** GameCritics (2010) warned that sound cues are used very often to announce monsters and that the game would be much harder without them. There is a switch for sound captions, off in the screenshot (`059-options-game.jpg`).

The options offer one master volume only; music, voices and effects cannot be set apart (`062-options-sound.jpg`).

## 6. Voices

- Diaries are read aloud in Daniel's voice; voices of the past are played as if the walls remembered them.
- Alexander talks to Daniel from far away.
- Press opinions split: Destructoid found Topping "a bit too calm and composed", as if he "were recording an audiobook", but Mowry perfect as a sinister Prussian baron; Gamereactor called the acting "ropey"; Bit-tech "flatter than an infinite plane"; DualShockers called Corkey's Agrippa "bland and somewhat goofy".
- A player: the diary reading "felt like he was just reading something out of a billboard" (P635).
- The voice acting is named in about 15 negative and 32 positive reviews in English and in about 30 Russian ones, several of which praise the Russian dub (keyword count; P172, P251).

## 7. What players say

- About 275 of 999 positive reviews mention sound or music; about 100 of all reviews read name headphones (keyword count in several languages).
- "The Dark Descent also boasts the best score of any horror game" (P996, 2026).
- "It takes clever design and spooky sounds." (P396)
- "PLAY IN THE DARK. WEAR HEADPHONES. KEEP THE GAMMA LOW." (P603)
- Press: Game Informer called the audio design "perfect" (9.25, 2010). Gamereactor gave sound 8 of 10.

**Complaints**

- "There is an infuriating ~2s audio loop that plays in many areas" (N638); short loops also named in P260.
- The sanity crackle is annoying rather than scary to some (N657, N864).
- Monster noises that never stop wear off (N152).

## 8. What a sound designer can take from it

- One sound per state of the body (mind, heart, breath), layered, so that no bar is needed.
- Give each danger its own distance signal.
- Let music start a little too early and end a little too late: certainty must cost a look.
- Keep loops long and vary them: players notice a two-second loop for hours.
- Add separate sliders and visual cues for players who cannot hear (see `11-how-ours-could-be-better.md`).
