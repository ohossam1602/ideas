# Octodad: Dadliest Catch: Controls and interface

Sources are named in short form; addresses are in `12-sources.md`. What we say about the look of the screen comes from our own look at the pictures.

## 1. The idea of the controls

The player does not steer a person. He lifts one foot, swings it, sets it down, lifts the other. The rest of the body follows like jelly. The makers wanted controls that are "awkward without being frustrating" (post-mortem, part 3) and found three keys:

1. **The foot obeys quickly, the body does not.** Tight control of the foot, little weight; the chaos comes from everything behind it.
2. **Hidden help.** Forces push him over steps, carry throws a bit further and act wherever the designers placed a help zone; the grabbed thing jumps to the tentacle.
3. **One arm is enough.** A single player steers only the right arm; the left one moves by itself. Two-arm control was tested and dropped, because a mouse cannot do it. In co-op the left arm can have its own player (Steam reviews).

## 2. Controls per platform

### Gamepad (PC, PS4, Xbox One, Wii U, Switch): the recommended way

| Action | Input | Remark |
|---|---|---|
| Lift left or right leg | hold left or right trigger | |
| Swing the lifted leg | left stick | let go of the trigger to set it down |
| Move the arm over the plane | left stick without trigger | |
| Raise or lower the arm | right stick | |
| Grab and let go | one button: R1 on PS4 (Stevivor, trophy guide), A on the Xbox 360 pad (Digital Trends) | click once, not hold |
| Glance with the camera | D-pad, in the direction pressed | one player, who finds it "not helpful" (P180); another says that one can only look a little to the left and right (translated, P238) |
| Lie down flat | B on the pad of a Steam guide's author | he used it under the X-ray machine in Medical Mess; no other source names it |
| Pause | start / options | |

Arm and legs work at the same time and the game knows which one is meant. This automatic change came late, as an answer to criticism of the first game, and never worked for the mouse (post-mortem, parts 2 and 3).

### Mouse and keyboard

| Action | Input |
|---|---|
| Left or right leg | hold left or right mouse button and move the mouse |
| Change between legs and arm | space bar or middle button (walkthrough, players) |
| Grab and let go | left click in arm mode |
| Raise the arm | hold right button and move the mouse, or turn the wheel |
| Pause and list of orders | Esc |

This is where most of the anger comes from: the player must remember the mode himself. Critics: "utterly unplayable" with mouse and keyboard (GameWatcher). Players are split: about 100 of 1,000 positive reviews name a pad, mostly as advice; a handful find the mouse fine or even better.

### Other inputs

| Device | How | Judgement |
|---|---|---|
| Mac trackpad, several fingers | supported | one player found a MacBook Pro trackpad the most enjoyable way of all; two others advise against a Mac laptop without a mouse |
| Windows 8 touch screens | supported (Steam) | one player: great for the first hours, then "an exercise in tedium"; on Windows 10 crashes and a pause button that did not work (N280, Oct 2016) |
| PlayStation Move | one wand: front button = right leg, back trigger = left leg, wave to step; the arm follows the wand, the Move button grabs. Also two wands or wand and Navigation controller | "Controlling Octodad's limbs 1-to-1 feels natural" (makers) |
| PS Vita | its own sticks and buttons, or two players on one device, one on each side | one player who began on the Vita remembers it fondly (P949); nothing about comfort was found |
| Apple TV | the App Store page lists PlayStation, Xbox and MFi pads for the app; whether the remote of the Apple TV works was not found | not found |
| Phone and tablet | right half of the screen = right leg, left half = left leg; two fingers tap to zoom in to the arm, one finger drags it; Bluetooth pads work | "less precise", five minutes stuck with a key at a door (Pocket Gamer, MobileSyrup); one Chinese player found the phone more comfortable than the mouse |
| Steam Controller, Steam Deck | official bindings for the first; Deck praised by several players, 2022 to 2025 | good |

Everything can be remapped (press kit). Unknown pads must be set up by hand first (PCGamingWiki).

## 3. Small rules that make the hand feel right

From the makers' article "All Under Control" (Oct 2012) and the post-mortem:

- When the arm mode begins, the arm hangs at **shoulder height**, where door knobs are.
- The grab point is chosen by size and by the line between tentacle and camera; once chosen it stays until grabbed, so it does not jump.
- The thing that would be grabbed gets a **green rim** (`007-pink-cake-toppled.jpg`, `066-finished-task-struck-through.jpg`).
- Throwing uses the speed of the tentacle. No throw button.
- The body checks for a ceiling and ducks.
- Many players never discovered that the arm can go up. Therefore a gate in the tutorial must be lifted and a later one repeats it.
- The mouse needed too much wrist movement; the distance for steps forward and back was doubled in effect.

## 4. On-screen elements

| Element | Where | What it says | Picture |
|---|---|---|---|
| Order ribbon | bottom centre | blue band with a short sentence in white, small picture of the target at the right | `013-making-coffee.jpg` |
| Eye tab | left end of the ribbon, orange-red | open eye = somebody sees you, closed line = nobody does | open: `013-making-coffee.jpg`, closed: `021-back-garden-with-hand-mower.jpg` |
| Suspicion bar | thin white wedge on top of the ribbon | fills from left to right with purple ink and gets higher to the right | `036-vending-machine-half-suspicion.jpg` |
| Sight dots | in the world | white balls from the watcher to you | `010-aisle-with-tutorial-card.jpg` |
| Ink splash | in the world | flies from the broken thing to the bar | – |
| Finished order | ribbon turns red, line through the text, tick | done | `066-finished-task-struck-through.jpg` |
| Subtitles | top centre, white with black shadow | everything that is said; mood of the bubbling between asterisks; the chef in capitals | `072-chef-fujimoto-holds-octodad.jpg` |
| Teaching card | left quarter of the screen | title, three to five lines, one simple drawing | `010-aisle-with-tutorial-card.jpg` |
| Tie found | full screen, blue and white rays, 1/3 | reward | `017-tie-found-pose.jpg`; an important item is held up the same way (`109-mango-soda-reward-screen.jpg`) |
| Clock and count | small games only | seconds, number of hits | `053-block-the-urchins.jpg` |
| Speedrun clock | top left, optional | two clocks, orange and blue. Reviews speak of level times and makers' times to beat in Free Play, and a story timer came with the patch of 14 Oct 2014; which of these the picture shows was not found. Guess: orange is the whole game and blue this level, since the makers speak of "level and game timers" (post-mortem, part 2) | `103-speedrun-clocks.jpg` |

**What is good:** four pieces of information (order, target, watched or not, danger) sit in one small ribbon in one place. Nothing else covers the picture. The first game had a separate badge in the corner (`099-first-game-2010-suspicion-meter.jpg`).

**What is missing:** no arrow or outline to the target, no warning before one is seen, no sign that shows arm or leg mode clearly (mouse), no sign of the camera limits.

## 5. Menus

- **Main menu** (`001-main-menu.jpg`): pale panel at the left with NEW GAME, CO-OP (off or number), SHORTS, EXTRAS, SETTINGS; behind it a real, wrecked corner of the church. Free Play is not in this picture; for when it opens see `03`, section 2.
- **Pause:** list of open orders, restart from save point, settings (walkthrough, trophy guide). A picture was not found.
- **Free Play:** choose chapter and save point; shows ties and best times; a sign for "no ties here"; hint at the secret level; last choice is kept.
- **Tie list and Stats** (which menu opens them was not found): a panel on the right with a Back button. The tie list shows the chosen tie large (`101-menu-ties-list.jpg`), and picking one puts it on; the worn one is written in red (Steam guide); Stats counts ties, time with arms and with legs, steps, objects grabbed, times caught and tasks (`102-menu-stats.jpg`).
- **Settings known from patch notes, press kit and reviews:** difficulty (at least Easy, Medium or normal, Hard; see `01`, section 4); "Auto Mode Switch", the automatic change between arm and legs (patch note of 25 Apr 2014, which names it for the Mac trackpad); screen size, window without frame, smoothing; shadow and shader quality; "Level Quality" (lighter levels taken from the Vita version, 2015); "Low Detail" (no rain, fewer bits); number of physics threads; loudness in three groups; speaker layout; subtitles; language; pad off; bindings.
- Explanations pop up when the pointer rests on a setting (patch note). A model of Octodad bounces about in the options menu, so that one can compare how he looks and moves with other video settings (P337).
- **"Physics threads" in a public menu** is a sign of a small team under pressure: players had to repair stutter by hand in the first two weeks.

## 6. How the game teaches

| Step | Where | Method |
|---|---|---|
| arm left and right | dressing room | nothing can go wrong, nobody watches; "You're not getting out of this room until you know what you're doing" (maker, Gamasutra 2013) |
| arm up | mirror, gate | the way is blocked until it is done |
| legs | reception hall | a big soft room full of things that fall nicely |
| throw | window | target large, presents endless |
| being watched | chapel | one card, then the walk down the aisle |
| memory help | later gate | repeats what most people forget |

The church was tested every other week with new people; a bouquet-throwing game and hidden corners were taken out, because they confused. The price: too much time went into the tutorial, too little into the end (post-mortem, part 2).

**Where teaching fails:** some goals are riddles. A player asks how one should guess that a bow tie must be held to the neck (Steam, 2014); another never learned to throw; the opening titles can be steered but do not say so.

## 7. Saving

Automatic at save points, about every order or two; a small tune confirms it. The last save point can be loaded again from the options menu (trophy guide). Cloud saves on Steam; since April 2014 a spare copy is loaded if the file is broken; an update of 14 October 2014 that could wipe saves was taken back the same day. No saving between PS4 and Vita.

## 8. Co-op

- 2 to 4 players at one device; keyboard and several mice (since Oct 2014), several pads, or a mix.
- One lead player owns the menus (guess). Who works which limb can be chosen (Kotaku; P66, P622, P698: "Co-op lets you pick which players control which limbs"); where in the menus was not found (guess: in the CO-OP line of the main menu); "roulette" deals them again after each order.
- In the usual split for two, one has the legs and the other only one arm: a player finds this unfair and asks for both arms against both legs (P674). Others play left side against right side (P471, P514), so the setting allows more than that player found (our reading).
- Online only by streaming (Steam Remote Play Together); several players did that with success.
- In the opening titles arm players have nothing to do (makers).

## 9. Accessibility

| Helps | Hurts |
|---|---|
| subtitles, captions for sounds, moods written out | every step is steered by hand: pain in hand, wrist or fingers named in 7 reviews (own reading; three of them name the mouse, none a pad; see `09`, point 15) |
| Easy, on which the suspicion bar does not fill except in the cases that end the try at once (TV Tropes) | no speed setting, no option to hold or toggle legs (not found) |
| see-through body can be switched off (148Apps) | red and green are used for order and grab rim; no colour-blind mode known (PCGamingWiki) |
| full remapping, many devices | moving, tilting camera cannot be calmed: dizziness or nausea named in at least 7 reviews |
| voices | small games with short clocks |
| 12 text languages on PC | App Store page: the maker states no accessibility features |

A pleasant exception: a player with joint problems writes that he finds the hero "very relatable", and several parents play with children of five and six.

## 10. Comfort and technique

- One player praises "frequent and fast loading checkpoints"; early versions could throw the player from one defeat into the next; the cure was a "Two second safety delay added on level load" (patch of 7 Feb 2014).
- Modest needs: at least 2 GB of memory and a graphics card like the NVIDIA 8800 GT (Steam). World of Kelp and the ship are the heaviest places.
- Size: Switch 715 MB, iPhone 289.9 MB (store pages).

## 11. What is clumsy, in short

1. Mouse mode switch.
2. Camera that turns the directions round in the middle of a step.
3. Depth: one cannot judge where a tentacle hangs in the air.
4. No sure way to untangle legs except wriggling. The first game had a hidden "go limp" key (Q). Here one Steam guide names B on the pad for lying down flat; whether it frees a caught leg is not said.
5. Ladders and escalators: the step input does not fit a thing that needs rhythm.
6. Touch: big finger over small target.

## 12. For a new game

| Problem | Proposal |
|---|---|
| Mode switch on the mouse | click on an object = arm, click on the floor = leg; no mode at all |
| Camera flips | keep the stick direction until the player lets go, then turn it |
| Depth | a soft shadow dot straight under each hand and foot, stronger when high |
| Tangled | hold one button: all limbs relax and pull home in one second, with a funny sound |
| Before being seen | the first sight dot appears grey and hollow for one second, then turns white |
| Tired hands | "easy grip": tap to lift, tap to set down |
| Phone | see `11-how-ours-could-be-better.md`, "On phones" |
