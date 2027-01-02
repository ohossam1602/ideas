# Untitled Goose Game: Sound and music

Main sources: interviews with the sound designer Em Halberstadt (A Sound Effect, 2019-10-10; podcast "Honk!" on gameplay.co, 2021-08-19) and the composer Dan Golding (Game Developer, 2019-09-24; Zone Out, 2020-04-01; Mixdown, 2024-03-15; paper for DiGRA Australia 2020). Read 2026-12-25.

## 1. In short

A quiet village and a very loud bird. Nearly everything is soft, dry and pleasant; the honk is not. A piano plays only when something happens between goose and people, and it plays *with* them, "a silent film pianist, sitting next to you" (Golding). About 135 of 999 happy Steam players name music or sound, about 130 the honk alone (own count).

## 2. The music

| Point | Fact |
|---|---|
| Style | One solo piano, no song, no voice, no drums |
| Pieces | Six of the piano Preludes (1909 to 1912) by Claude Debussy, newly recorded; the notes are free of rights, recordings usually are not |
| Mood | Playful, stumbling, a little proud; closer to silent film than to a concert |
| Size | First piece: 2.5 minutes cut into about 357 bits; other pieces 196 to 425 bits (Wikipedia) |
| Album | "Untitled Goose Game" at Decca, 27 March 2020; ARIA award nomination (Wikipedia) |

**Which piece plays where** (listed by player P1, not confirmed by the makers):

| Place | Prelude |
|---|---|
| Menu and credits | Bruyères |
| Garden | Minstrels (confirmed as the piece of the first trailer) |
| High street | Les collines d'Anacapri |
| Back gardens | Hommage à S. Pickwick Esq. |
| Pub | La sérénade interrompue |
| Way home with the bell | Feux d'artifice |

A nice match: the "interrupted serenade" for the pub, "fireworks" for the escape.

### How the music follows the player

1. Each piece was played twice: **high energy** as written, and **low energy**, slower, softer, partly deeper.
2. Both recordings were cut at the same places, about every beat. Bit 211 of the soft one is the same music as bit 211 of the strong one.
3. Every bit keeps its full echo. Bits overlap as if the pianist held the pedal, so the music can stop or change anywhere and still sound natural.
4. Before each bit the game asks for the state of the world:

| State | Meaning | Music |
|---|---|---|
| Nothing | Nobody knows of the goose | Silence, only birds and feet |
| Aware | People are near, look, wonder | Next bit from the soft recording |
| Chase | Somebody runs after the goose | Next bit from the strong recording |

5. The bits stay in their order, so the piece remains one piece. Golding had the number of possible versions worked out: at least 10^52 for a prelude.

**How it began:** for the 2017 trailer the piece was only meant to come out of the gardener's radio. A film-trained member of the team cut the pictures so well that viewers believed the music reacted. They looked forward to it, so the team had to build it (Mixdown; podcast). A first try with 26 long bits failed: a bit of 11 seconds "bulldozes through the micro narratives of each moment".

**Why it is funny:** "The funniest game music happens when the music isn't really in on the joke" (Golding, Mixdown). Never a wink, never a "boing". Silence was the wish of House House and gives joke and music room.

**What it tells the player:** first notes mean "someone has noticed". A visually impaired reviewer writes that the score "helps cue you when people are coming close" (Can I Play That, 2020-02-22).

## 3. The honk

- At first a duck's quack from a free library stood in. The first new goose sounds were wild and funny, but the team missed one thing: the quack had been **neutral**, so every player could put his own feeling into it.
- Final version: very short, plain bits from a real close-up goose recording (library "Animal Hyperrealism" by Mattia Cellotto).
- **No limit** on repeating it. That was an oversight, and stayed: "another opportunity to be as annoying as possible" (podcast).
- It changes with place and thing:

| Where, with what | Sound | How it was made |
|---|---|---|
| Into the well | Long echo | Echo switched on by nearness to a hardly audible water sound |
| Into the drain pipe | Louder (Gamepretty) | not found |
| Harmonica in the beak | Honk with wrong chords | Random harmonica notes laid over a thinned honk |
| Walkie-talkie | Crackling, and it comes out of the other device | Filter, radio echo, static, a button click |
| Glass bottle | Muffled and hollow (P128) | not found |
| Second goose | Different voice | Polygon, 2020-08-18 |

- The pad shakes with every honk (P925).

## 4. Sounds of things

About 160 things, all recorded in house and garden by one person, with the rule: *what is pleasant?* before *what is right?*

- Each thing: lift, let go, fall on three different grounds (concrete and grass are named in the interviews, the third is not), soft or hard by speed; big things also have a drag sound, made by moving them in a circle without pause.
- Volume and pitch follow the speed of the fall by a curve set by hand for each thing.
- Things are often something else: goose feet are a rubber glove slapped softly; wings are cloth and sackcloth; the mallet a ball on a rubber spatula; the watering can the lid of a small fire bowl. The rake really was put in a lake.
- Big moments are rare and therefore large: the desk breaks in three steps (slide, creak, crash in wide stereo). "The Goose doesn't actually destroy much so we wanted it to feel very satisfying."
- Walk through the house: a hidden chain of random crashes, as in a cartoon.
- The bell: singing bowl for bumps, antique bells for ringing. Rings when lifted, when running and in sharp turns; silent at a careful walk.
- Model castle: pull, creak, crumbling plaster at each peck, one of the hardest jobs of all.

## 5. Voices and places

- People only grunt, mumble, gasp and grumble, muffled, as if through a wall. Recorded by staff of the sound studio; the designer herself is shopkeeper and artist. No language, so no dubbing; only the lists had to be translated.
- Each of the five areas has its own quiet bed of sound: single birds, a distant bell, a river that grows as you come near.
- Every animation has its own cloth sound. Nobody mentions it; everybody feels it (our reading).
- Church bells end the timed challenges. Version 1.0.5 made the TV shop phone louder, so that it is heard while its owner patrols in the bell run (goose.game/history).

## 6. How sound helps the player

| Sound | Information |
|---|---|
| Piano starts | You are noticed |
| Piano goes wild | Run |
| Piano stops | Forgotten, go on |
| Radio | Where he will run to |
| Feet: slap or pad | Running is loud, walking quiet |
| Ding | The scales are heavy enough |
| Bell | You are too fast |
| Harmonica | The old man will sit down soon |

Without sound the game can still be solved: every important noise has a picture (strokes, bubbles, zigzags; see `04-art-and-look.md`, section 7).

## 7. What players and press say

**Good**

- "The music flows with the game depending on how you're interacting with the environment." (P40)
- "the sound design is fantastic with a lot of attention to details like the surface" (P402)
- "tricked thousands of unsuspected people into listening Debussy's Préludes for hours" (P557)
- Destructoid, Hobby Consolas and Game Developer praise the piano as part of the comedy; one player compares it to a live show that turns tense, deflated, rousing or comic with the situation (P449, translated), another says a funny piano tune comes in at the right moment of a prank (P516, translated).
- Best Sound Design at the Australian Game Developer Awards 2019 (Wikipedia, House House).

**Less good**

- Among 920 unhappy texts we found only six against the music (word search in the main languages of the sample, every hit read): too much silence or hardly any music (N460, N763), annoying or tiring (N448, N181), strange and random (N839), no effect on the writer (N849). About 16 others praise it although they did not like the game (among them N235, N570, N638).
- Only one instrument for a whole village: the areas sound more alike than they look (our view).

## 8. What to learn

1. Decide first what silence means. Here it means freedom.
2. One neutral, unlimited, silly sound on its own button is worth more than fifty jokes.
3. Cut music at every beat, two strengths, long echoes: small team, big effect, no generator needed.
4. Keep everything else soft, then one loud thing is funny.
5. Record many small surfaces: grabbing and dropping is what the player does a thousand times.
6. Never let the music laugh.
7. For ours: choose another sound world (for example one reed, one plucked and one struck instrument, each belonging to a person), so that the ear knows *who* has noticed. The goose game can't do that.
