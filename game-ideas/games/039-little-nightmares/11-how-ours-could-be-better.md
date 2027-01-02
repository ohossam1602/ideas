# Little Nightmares: How Ours Could Be Better

## How to read this file

- "08-5" means point 5 in `08-what-players-liked.md`, "09-3" means point 3 in `09-what-players-disliked.md`.
- Everything here is **our own proposal**. Numbers such as "0.2 seconds" are starting values for tests, not facts about Little Nightmares.
- **Nothing is copied:** no yellow raincoat, no feeding ship, no blind long-armed servant, no twin cooks, no names, rooms or riddles from the original. If a drawing or a room reminds a tester of the original by name, we change it.
- **Working example.** To keep the ideas concrete I use one invented place: *an old department store that closes for good in seven nights, and a child as high as a hand who lives in it.* Each floor sells one kind of thing and has one very large grown-up who works there: the window dresser, the tailor, the lift man, the bookkeeper. It only shows how a rule looks in practice; the studio may choose any other place.

**The sentence behind all of it:** players love *where* they are and hate *how it answers their hands*. So we keep the dread and mend the hand.

## Keep as an idea

| Idea | Why (08) | How it becomes ours |
|---|---|---|
| One feeling for the whole game | 08-1 | Ours, for example: the feeling of being somewhere after closing time where I should not be |
| A tiny hero, everyday things as landscape | 08-6 | Goods instead of ship rooms: gloves, hat boxes, lamps, carpets, price cards |
| One colour that belongs to the hero alone | 08-2 | A colour and a shape of our own, tested as a black outline at 5% of picture height |
| Rooms cut open, full of use | 08-2, 08-13 | Shop floors, shafts, storerooms, the back of the shop window |
| Grown-ups who work and have one clear sense | 08-5 | A job first, a habit second, the danger last |
| Hiding and escaping by a hair | 08-7 | Kept, but honest (points 6 to 8 below) |
| Quiet, with music only when it matters | 08-3 | One tune that belongs to the hero and changes |
| A story without speech | 08-4 | Clear *what*, open *why* |
| A great turn near the end | 08-8 | Prepared by signs, followed by a chance to answer |
| One friendly act that wins nothing | 08-12 | Kept, and the world remembers it |
| No cheap frights, hardly any blood | 08-9 | Say it on the shop page |
| Noise that covers noise | 01, section 5 | Best trick of the original, used once there. We build a whole chapter on it |

## Drop

| Drop | Why (09) | Instead |
|---|---|---|
| Run, jump and grab held together | 09-1, 09-11 | At most two inputs at once |
| Jumps that depend on guessing the depth | 09-2 | Precision only on lines |
| Save signs that do not mean that one wakes up here | 09-4 | One sign, one meaning |
| Traps that cannot be seen the first time | 09-8 | Every danger shows itself once on something else |
| Hands that pull the hero through the air | 09-10 | It counts only when it touches |
| Several equal things of which one works | 09-9 | If one can be climbed, all can |
| Credits before the last scene, scenes that cannot be skipped | 09-12 | Last scene first; hold a button to skip |
| The key to the story as a paid extra | 09-17 | The main game answers its own riddle |
| Locked shop items in the chapter list | 09-17 | Shop only in the shop |
| Vibration and sway without a switch | 09-14 | Both from 0 to 100 |

**Not for ours** (studio rules, and things that hurt some players):

| In the original | Clean replacement |
|---|---|
| Spell of the Lady, powers taken by eating her | Power by things: the master key, the light switch of the whole house, the loudspeaker |
| Shrine and statuettes of the ruler | A founder's portrait and a brass bust in each hall |
| Children as meat, sausages as rope | Lost things and forgotten people are packed, priced and sent away; rope from cloth, belts, curtain cord |
| Bottles on the feast table, a cigarette break | Tea, soup, steam, a sneeze, a nap |
| Hanged man | An empty chair with a coat over it that looks like a person for a second |
| Fat bodies as sign of evil | Greed shown by pockets, bags and behaviour |
| Robe and mask of a real culture for the villain | Fashion of an invented house |

## Improvements

### 1. The hero answers at once
*Play. Answers 09-1; keeps 08-6.* The body starts to move within two frames of the stick; turning costs no time. Smallness is shown by hair, clothes and short steps that follow *after* the movement. Her shape for collisions is a smooth capsule that slides round corners and never stops at a finger. A jump still counts 0.1 seconds after leaving the edge, a grab 0.2 seconds too early or too late.
**Test:** ten newcomers run a course with twelve jumps. Goal: fewer than two falls each, and nobody uses the word "slippery".

### 2. Free ground, straight lines
*Play and look. Answers 09-2; keeps hiding from 08-7.* Two kinds of ground. *Free* ground (floors, tables) for walking round, under and behind. *Lines* (beams, rails, shelf edges, ropes) onto which she snaps, and from which she leaves only by jump or a clear push sideways. Jump from line to line is always right in depth. Under her feet lies a small contact shadow, and in the air a soft spot shows where she will land.
**Test:** no more than one death in twenty comes from a misjudged depth.

### 3. The direction stays until you let go
*Play. Answers 09-2 and 09-14.* When the camera turns, the walking direction stays tied to the path until the stick returns to the middle. In a rocking room the *things* rock, not the picture.

### 4. Two fingers are enough
*Comfort. Answers 09-11.* Push the stick halfway: creep. Fully: run. Ledges are gripped by themselves; the grab button is only for carrying and pulling, and can be "hold" or "press once". Every button can be changed, on the pad too, with a ready one-hand layout.

### 5. What is solved stays solved
*Play. Answers 09-4.* The game saves after each solved step and keeps the state of the room: the moved box, the opened drawer, the carried key. From failure to control: at most 3 seconds. Way back to the difficult spot: at most 10 seconds. Leaving the game costs nothing: the same room, the same state. The save sign shows only at the true place of return.
**Test:** measure seconds lost per death; the middle value must stay under 12.

### 6. An honest first attempt
*Play. Answers 09-8.* A careful person must be able to pass every scene the first time. Each new danger strikes a thing or an animal before it can strike the hero (a falling shutter crushes a hat box). Before each grab there are at least 0.8 seconds of warning in picture *and* sound. Changes of direction in a chase are shown one room earlier, for example in a mirror or on a floor plan.

### 7. Failure in two steps
*Play. Answers 09-8 and 09-4; keeps 08-7.* The first mistake is seldom the end: she loses a shoe, is locked in a glass case, is put into the wrong box and has to get out of a new place. Only the second one leads back. So the fear of being caught gets a face, instead of a black screen that one has seen ten times.

### 8. Near misses made on purpose
*Play. Answers 09-10; keeps 08-7.* A chaser is as fast as the drama needs: he slows a little when the player stumbles and speeds up when the player is far ahead. He may cheat only in the player's favour. If the hand does not touch, it did not catch.
**Test:** eight of ten first runs end within one arm's length, and eight of ten succeed by the second try.

### 9. You can see what they know
*Characters and play. Answers 09-10; keeps 08-5.* Every grown-up has three moods that can be read from afar as a shape: *works* (bent over), *wonders* (stands up, tool in the air), *hunts* (coat open, light on). Whether one is hidden is told by the hero: she puts a hand over her mouth, and her colour goes dull. The reach of a noise can be seen on real things: tea trembles, hangers swing.

### 10. A working day that can be changed
*Characters. Answers 09-5 and 09-19; keeps 08-5 and 08-13.* Each grown-up has five to seven tasks that repeat in a loop of about two minutes (iron, measure, fetch thread, drink tea, look at the clock). The player learns it by watching and *changes* it: hide the scissors, ring the wrong bell, let the kettle boil. So each large room has at least two solutions, and none of them needs a video.

### 11. Each trick comes three times
*Play. Answers 09-5.* Learn it in peace, use it under pressure, mix it with another. No idea is used once and thrown away, and the last fight uses only what one has learned. Example:

| Trick | Learn | Pressure | Mix |
|---|---|---|---|
| Noise covers noise | Lift bell hides a step | Three bells, one long carpet of buttons | Bell, plus an object sent ahead |
| Thing as shield | Walk behind a trolley | Trolley rolls down a slope | Trolley between two lamps |
| Weight | Hat box holds a flap | Boxes are taken away one by one | Your own weight and a helper's |

### 12. One tool that grows with her
*Play. Answers 09-5 and 09-19; keeps 08-10.* No list of skills. One simple thing, for example a tape measure: in the first chapter it is a rope, then a bridge, then a trip line, then a pulley. Each use is found by the player in a harmless room.

### 13. One language of signs
*Look. Answers 09-9; keeps 08-10.* A thing that can be used always looks the same: wood or metal worn shiny by many hands. Never a sign without use, never a use without a sign, the same from first to last room.
**Test:** show still pictures for five seconds. Nine of ten testers point at the right thing.

### 14. Help that comes only to those who are stuck
*Comfort. Answers 09-9; keeps the empty screen of 08-10.* After about 40 seconds without progress the hero looks at the right thing. After 90 the light there moves a little. After 150 a small picture sign offers a hint. Whoever wants none switches it off; whoever wants more gets it at once.

### 15. Clear what, open why
*Story. Answers 09-6; keeps 08-4.* Five questions must be answered inside the game, without a word: Who am I? What is this place? What do they do here? What do I want? What did it cost? Names stand in the world: sewn into a collar, on a pay slip, on a label. Only the *meaning* stays open.
**Test:** after the end, eight of ten testers tell the same events and at least three different meanings.

### 16. A turn one could have seen coming
*Story. Answers 09-16; keeps 08-8.* The hero does something wrong with the player's own hands. But there were five small signs before; on a second run they are plain. Afterwards there is one quiet chance to answer for it, without a menu and without a message "your choice counts".

### 17. Fear that climbs
*Pace. Answers 09-15.* The worst one is only *heard* in the first hour, met in the middle, and understood at the end. Each chapter is as long as the one before or longer. Each brings one new kind of danger, and body shapes never repeat.

| Part | Feeling | New |
|---|---|---|
| 1 | Wonder, first unease | Scale, hiding |
| 2 | Being heard | Noise |
| 3 | Being seen | Light and shadow |
| 4 | Being followed | Speed |
| 5 | Being understood | The grown-ups know her name |
| 6 | Turning round | She is the one they fear, or the one they need |

### 18. Darkness with an edge
*Look. Answers 09-13; keeps 08-2.* Black lies *around* the way, never on it. Rule for every room: edges, holes and handles stay readable in a greyscale picture at half brightness. Three ready settings (night, room, daylight) with a test picture, and each changes only the way, not the black.

### 19. A comfort page from the first day
*Comfort. Answers 09-11, 09-12 and 09-14.* Sway, vibration, hold or press, more time in chases, captions for noises with an arrow, sliders for music, effects and voices, big signs, skipping of scenes and credits. A list of hard subjects before the start, for parents too.

### 20. An evening's price for an evening, and the whole truth inside
*Business. Answers 09-3, 09-17 and 09-18; keeps 08-11.* Aim: five to six hours without filler for about 15 dollars, with fair regional prices from the first day. The length stands on the shop page. An extra chapter later shows *another* place, never the missing answer. A better edition is an update of the same game: same app, same saves, for everybody who owns it, however he got it.

### 21. A reason to come back
*Story and play. Answers 09-19; keeps 08-12 and 08-15.* The second run is not the same: one sees the store from another height, as one of those who only stood at the edge before (a mouse, a doll in the window, a child of a guard). What was found in the first run is a scene there and not a number. And the last picture shows everybody to whom one was kind.

### 22. No dead ends in the machine
*Technique. Answers 09-7.* Needed things that fall or get stuck come back to their shelf after some seconds. The pause menu has an entry that starts the room again. A robot plays every room each night, in all orders. The game asks for no special processor functions; it survives sleep, lost window, changed headphones and a pulled pad. A small team mends faults for three years.

### 23. Loose things that never block
*Play and look. Answers 09-1; keeps 08-14.* Everything can be touched, rolls, rings and falls. But in a chase, small things fly aside for the hero and stay in the way of the big one.

### 24. Waiting is play
*Pace. Answers 09-5 and 09-12.* Nobody stands behind a table and counts. While hiding, one can do something small and useful: untie a shoelace, look into a pocket, move a label. Long walks are only used once, and each shows something new.

## On phones

The mobile version of the original shows what goes wrong: basic moves are hard to find, double taps are missed, the view is too far away for a small screen, controls slip in chases (store reviews, file 07). Praise goes to the closeness in the hand and to playing without buttons (Pocket Gamer).

1. **Own design, not a shrunk one.** Precision jumps are replaced by *right moment* instead of *right place*.
2. **One thumb:** pull anywhere = walk, pull far = run, tap a thing = go there and use it, hold still = hold your breath and hide. No buttons on the picture. Pads work too.
3. **Scenes of three to five minutes,** each with a clear end. The game is saved the moment one leaves it.
4. **Camera about 1.5 times closer** than on PC; the hero is never smaller than about 7 millimetres.
5. **By day and without sound:** daylight setting, and every important noise also as a visible movement. No riddle by sound alone.
6. **First ten minutes teach by doing;** no page of instructions.
7. **Fair money:** first chapter free, then one payment for all. No adverts, no energy, no paid random boxes.
8. **Small first download** (goal: under 500 MB), plays offline, save shared with PC.
9. **Upright or sideways?** A tall building fits an upright picture: shafts, shelves, stairs. Try it early; it would set the game apart (own guess).

## On PC

1. **Runs on old machines:** 60 pictures per second at 1080p on a card of the class of a GTX 1050 (goal; for comparison, this game asks for at least a GTX 460 in the version of 2017 and a GTX 650 Ti in the Enhanced Edition, file 04, section 14), quiet fans, frame limit in the menu.
2. **Keyboard as a first-class way to play:** at most two keys at once, mouse for light and look, lines instead of odd angles, signs change at once with the device.
3. **Every pad,** with free buttons and the choice which signs are shown.
4. **Screens:** borderless as normal setting, very wide screens with more room to see instead of black bars, captions in three sizes.
5. **Handhelds** such as the Steam Deck: brightness test, large signs, 40 pictures mode, sleep at any time.
6. **For lovers:** a photo mode without interface, a visible clock for fast runs with a start at each chapter, a list of finds that can be opened in play.
7. **Two on one sofa** as an option where the idea allows it (fresh idea 5).

## Fresh ideas

As far as their descriptions tell, none of the games in file 10 has these.

### 1. The place is emptied while you live in it
Seven nights, the same floors. Every night more has been sold: first the shop is a jungle, at last it is bare boards, light squares on the wallpaper and an echo. Hiding places vanish, distances grow, sounds become naked. The player knows each corner and sees it die.
- **One minute:** you run to the hat shelf that saved you yesterday. It is gone; its shadow is still on the wall.
- **Good for:** 09-5 (known rooms, new play), 09-19, 08-1, and for our budget, because rooms are used again *on purpose*.
- **First test:** one room in four states, grey blocks only. Is the fourth more frightening than the first?
- **Risk:** repetition. Each night must change the rule and not only the furniture.

### 2. The tube post: noise that arrives later
Old stores send money capsules through air pipes. You put something into a tube; about twenty seconds later it bangs out on another floor. So you can be loud *later, elsewhere*. You plan: send the bell, creep to the door, wait, now.
- **One minute:** three tubes, two grown-ups, one alarm clock. You send yourself a distraction and must be at the right place when it comes.
- **Good for:** 09-5, 09-8 (planning instead of dying), and the best trick of the original, thought further.
- **First test:** paper and stopwatch: two rooms, one tube, one guard.
- **Risk:** waiting. The time in between must hold a task.

### 3. Every giant has lost something small
A thimble, a letter, the photograph from a locket: things that slipped under the boards, where only somebody tiny can find them. You can flee from every grown-up, or bring back what he misses. That means coming closer than ever, with full hands. If you dare, his day changes for ever: he leaves a door open, he looks away once.
- **One minute:** you stand on the tailor's table, a hand's breadth from his fingers, and put down the thimble.
- **Good for:** 08-5, 08-12, 09-16, 09-19. The bravest act is not running but giving.
- **First test:** one enemy, one lost thing, two endings of the room. Do testers want the second after they have seen the first?
- **Risk:** it could take away the fear. He must stay dangerous until the last second, and one of them must *not* be thankful.

### 4. Being seen makes you big
A dream rule instead of a life bar: each time somebody notices her, she grows a little; each time she stays unseen for long, she shrinks. Big means strong and quick, but the hiding places no longer fit. Small means safe, but the drawer is too heavy. So one *wants* to be seen at times. In the end one must decide how large one can live.
- **One minute:** the hole in the wall is too tight. Back into the dark, breathe, be forgotten, then through.
- **Good for:** 08-6 (scale as a rule), 09-5, 08-8 (a change that is told by the body, without powers or spells).
- **First test:** three sizes, one room, one lamp.
- **Risk:** players must see at once what fits. The holes are marked by the hero's own outline.

### 5. The second player is the house
One plays the child. The other plays no figure but the *building*: puts out a lamp, lets a lift go up, shuts a door, makes a tap drip. Each act is heard by the grown-ups. The two may help each other, and the house may have secrets of its own. Alone, the house is played by the game and learns from what one often does.
- **One minute:** "Light off, now!" The hall goes dark, he stops, she runs; but the switch has clicked, and he looks up to the ceiling.
- **Good for:** 08-15 (playing together, also with somebody who never holds a pad), 09-2 (the second one sees the room from another side).
- **First test:** a second pad with four buttons in one room of any prototype.
- **Risk:** the house must never be bored. It needs its own aims, for example keeping one floor asleep.

## What to build first

1. **Two weeks:** one grey room with improvements 1 to 5. No art. If the hand is not a joy here, nothing else counts.
2. **Four weeks:** one grown-up with a working day (9, 10) and one honest chase (6 to 8).
3. **Then** one finished corner of six square metres with light, sound and one lost thing, to find our own look.
4. **Only then** chapters.

(The weeks are a guess for a small team.)

**Ten sentences a tester should say:** I knew why I failed. I was back at once. I saw where I stood. I knew what I could touch. He heard me, and it was my fault. That was close! I want to know what he does when nobody is there. I felt sorry for him. I have to show you this room. Is there more?
