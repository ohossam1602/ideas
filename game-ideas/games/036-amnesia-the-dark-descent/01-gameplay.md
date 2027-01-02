# Amnesia: The Dark Descent: Gameplay

How to read the numbers: "(code)" = our own reading of the game's open source code (GPL-3, 2020). "(editor)" = standard values in the official level-maker's wiki of Frictional Games; single monsters in the game may be set differently. Both read 2026-12-25.

## 1. What the player does

He walks through a castle in first person, searches rooms, reads papers, repairs machines and hides. He never fights. At any moment he sees only the room, a tiny dot in the middle and, for things he can touch, a hand sign (`006-entrance-hall-with-run-hint.jpg`). There is no map, no arrow, no bar on the screen.

The decisions that come back all the time:

1. Do I use a tinderbox here, the lantern, or walk through the dark?
2. Do I search this room for supplies although I hear something?
3. Do I look at the monster to know where it is, or turn away so that my view stays clear?
4. Which of the open side areas do I do first?
5. Do I close the door behind me (safe, but slow) or leave it open (way out)?

**Goal of the whole game:** reach the Inner Sanctum and stop Baron Alexander. From the Nave, the fourth hall, on it has a second half: a barrier closes the Inner Sanctum, and only an orb rebuilt from six pieces takes it down (Agrippa says so in the Nave; Wikipedia, guides W and G). **Goals in between** stand in the journal as "mementos", one sentence each, such as "Follow the liquid trail and find its source" (guide W).

## 2. The four supplies

| Supply | Scale | What refills it | Rule |
|---|---|---|---|
| Health | 0-100 | laudanum +25 (**not for ours**: an opium drug); comes back slowly by itself up to a limit | shown only in the inventory as a heart that changes colour |
| Sanity | 0-100 | standing in light (slowly, up to a limit), lighting a lamp (small gift), solving a puzzle (large gift), and a hidden safety net when it stays very low (section 4) | shown only in the inventory as a brain, plus words such as "Crystal clear", a headache, shaking hands |
| Lantern oil | 0-100 | oil flask +25, oil barrels, some furnaces and chests | the lantern burns at a fixed speed and gets dimmer when the oil is low |
| Tinderboxes | number, no upper limit | found in drawers, shelves, chests | one box lights one candle, torch or lamp for ever; cannot be used twice |

(code and editor.) **How long a full lantern burns: no measured time found.** The speed is a setting whose value is not published, and no walkthrough gives a time. Players give only impressions: the oil is gone within a minute (N418) or within one or two (N428); others say merely that it runs out fast (N354, P362, P436). One speaks of five to ten minutes of fuel left, without saying how much oil that was (N34). An oil barrel fills the lantern so that lantern and flasks together make 100; if the player already has more, it gives only 10 (editor). So the barrel helps the poor and not the hoarder.

## 3. Light and darkness

- Twice a second the game measures the light at five points of the body. After about 10 seconds in the dark the loss of sanity has its full speed; about 3 seconds after coming into light it stops (code).
- A burning lantern always counts as "in the light" (code).
- In the dark a weak blue glow fades in round the player, as if the eyes got used to it (code). Shacknews called this effect "incredible" (2010).
- Candles, torches and lamps cannot be carried, blown out or lit from each other. Only the lantern moves. A gust of wind in a scene can put lights out.
- Darkness is also the best hiding place: see section 6.

**The dilemma in one line, by a player (translated from Russian):** "Darkness hides you from monsters and drives you mad. Light calms you and gives your position away."

## 4. Sanity

**What lowers it:** darkness; looking at a monster (within about 35 metres, at least two of five sight lines free); insects within 3 metres; fixed scenes such as a door that flies open or a torture memory (code). **Some rooms drain it as long as one stays inside, even with every light on:** the torture rooms of the Choir and the Transept (W), the rooms full of bodies in the Morgue and the tunnels of Justine (TV Tropes). Lighting the fire under the brass bull in the Choir costs a large piece at once (TV Tropes). W advises not to stay in them for long.

**What it does, step by step (code):**

| State | What the player sees and hears |
|---|---|
| while sanity is being lost | a dry crackle: quiet above 75, louder from 75 down to 51, loudest at 50 and below (code); a heart beats, louder and more often the lower the sanity |
| 65 and below | in certain places random events can start: insects crawl over the *screen*, footsteps behind the player come nearer, voices and whispering; the lower the sanity, the more often (editor wiki, code). In the Choir entrance and in the cages of the Transept dead bodies hang that are not there at high sanity (TV Tropes; at which value they appear is not known) |
| low (the limits are settings whose values are not published) | view drags behind the mouse, walls and edges bend in waves, ghost trails, heavy breathing (code) |
| 0 | Daniel falls down, the picture tilts by 35 degrees, the lantern goes out, he can only crawl for a while; every active monster in the area is called. Then he wakes with some sanity |

**The safety net.** If sanity stays below a low limit for a set time, the game quietly puts it back up to a set amount. The clock runs backwards while sanity is above the limit, so short dips do not count (code, `cLuxPlayerSanity::Update`; the settings are called SanityLowLimit, SanityLowLimitMaxTime and SanityLowNewSanityAmount, their values are not published). Grip names the reason: the studio wanted to cut down frustration "if the player had been insane for too long" (The Escapist, 2011). Nothing tells the player. So nobody who runs out of light is stuck with a broken view for ever. No review read mentions it.

**What it does not do:** the hint that monsters find you more easily when you are mad (our wording) is not true. There is no such rule in the code apart from the collapse at zero, and Grip has said in an interview that the hint is there to make players nervous (TV Tropes, trivia page). He also says that the whole game can be finished with sanity at zero (Game Developer, 2014).

**Reward sizes when a puzzle is solved (editor):**

| Sanity before | Big gift | Small gift |
|---|---|---|
| 0-24 | to 100 | +20 |
| 25-49 | to 90 | +15 |
| 50-74 | to 80 | +10 |
| 75-100 | +5 | +5 |

A blue flash and a deep breath come with it. Fans name that breath the most welcome sound of the game (TV Tropes).

**Why so vague?** Early on, sanity was a clear number system. Test players either gamed it or were annoyed. Four months before release the studio removed the healing potion for sanity, adapted the oil to the player's state and turned sanity from a challenge into a mood (Grip 2014). Players then made up their own theories, and that frightened them more.

## 5. Health, death and saving

- A monster's blow costs a random amount between a lowest and a highest value set for that monster (code). The editor's standard is 10 to 20 of the 100 health points; the values of the real monsters are not published. Wikipedia writes that he bears few attacks before he dies; players speak of one or two blows (P371, P464), two (N215) or several from a Grunt (P291). A Brute sometimes kills with one, sometimes not (TV Tropes).
- Damage comes from monsters, falls (three steps), hot steam in the Cistern, and red growth: it stings at random moments every 2 to 5 seconds, so a quick run through can be free (editor).
- Hurt means grain over the picture, panting and slower steps (code).
- **Death, normal mode:** the picture tips over, a line of advice appears ("Tread carefully", "Stay out of the water"), and Daniel wakes at the last check point in the same area with everything done so far, health 50 and sanity at least 40 (code). Lamp oil is not topped up: the lines of code that would do this are switched off.
- After a death the place may be changed: the monster stands elsewhere or is gone. The makers wanted this: repeating the same scene kills the fear and shows the machine behind it (Grip, GDC Europe 2011). Many players felt rewarded for dying (see `09-what-players-disliked.md`, point 8).
- The game saves by itself at every change of area and at important steps, and when leaving by "Exit and Save". Up to 20 dated saves are kept (code).

## 6. How monsters notice the player

These are rules for the walking servants, called Grunt and Brute in the files (code; standard values from the editor).

| Sense | Rule |
|---|---|
| Sight | about 10 m, tested every 0.3 s; three clear looks in a row are needed, so about one second |
| Darkness | about 4 m if the player stands still, has no lantern on and is in a dark place |
| Crouching without lantern | halves the sight range |
| Lantern on | the sight range is multiplied by 1.5 again at every look, and nothing shrinks it back (code; looks like a slip) |
| Touch | very near, the player is noticed from any side |
| Hearing | a loud enough noise (thrown stone, falling chair, running) makes the monster stop, turn and walk to that place |
| After losing sight | it still knows the way for one to two seconds, then searches near that place |

**What it does then:**

1. **Patrol:** walks from point to point, stops 1 to 3 seconds, groans.
2. **Investigate:** walks to a noise, looks round, gives up with a sound.
3. **Alert:** it has seen something and walks faster towards the player, while a hidden "terror" value fills up. These are seconds of mercy. It begins to hunt at once when it is nearer than about 3.5 m; else only when the terror value is full and the player has got more than 10 m away, keeps moving towards it, or has shut a door between them.
4. **Hunt:** runs at 3 m per second (walking is 1), calls others near it, breaks doors with 5 to 10 blows.
5. **Attack:** from within about 2 m it swings a claw (one of two movements, chosen by chance); from 2 to 4 m it lunges forward. Each of these is one blow with random damage (section 5), not a count of blows until death. After a hit it slows down for 2 to 4.5 seconds, so that the player can get away once.
6. **Search:** about 45 seconds, 4 to 12 m round the last known place.
7. **Leaving:** at the end of its route it disappears as soon as it is out of sight and more than 10 m away.

**Two things the player can build on** (both are real rules, not tricks):

- **Shut and bar doors.** A closed door stops a servant until it is broken, standard 5 to 10 blows. Crates, chairs or barrels pushed against it hold the monster up longer: it has to break the door and knock the things over (Wikipedia). Players do it and praise it (P269, P442, P854, P881); nothing holds for ever. In the second water chase shutting every door is the main tool (W).
- **Hide in a wardrobe or cupboard.** Get in, pull both doors shut, turn round, crouch and keep still until the steps or the door are heard leaving (W, Guest Room). The game gives its own hint about cupboards when it matters for the first time (TV Tropes). Guide G advises leaving one door of a wardrobe open in every room one searches, and the doors of possible hiding rooms too. The two guides name wardrobes as hiding places in the Archives, the Refinery and the Guest Room. For everything below they name none, only dark corners, the space behind crates or a stair railing, and hanging carcasses. About 52 reviews name closets or cupboards, most of them as the hiding place (keyword hits, 13 negative, 39 positive); one player needed a wardrobe only once in the whole game (N428).

Advice that follows: go round a corner, close a door and bar it, get into a wardrobe or crouch in the dark, lantern off, do not move, face the wall.

**Weak points players use:** a big box held before the face hides the player; monsters get stuck at furniture; they search only where the player vanished (reviews P355, P399, P530).

## 7. The enemies

| Name | First met | What it does | How to live |
|---|---|---|---|
| **Grunt** (servant, "gatherer") | Refinery; glimpses in the Archives | human shape, hanging jaw, claw on the left arm; patrols and hunts | wardrobe or dark corner, shut and barred doors, lantern off (`038-servant-close-in-lantern-light.jpg`) |
| **Brute** | Sewer (after TV Tropes already in the Morgue) | faceless and "metal-infested", a huge blade for a left forearm, runs faster than Daniel, can kill in one hit (TV Tropes) | run back early and crouch in a dark corner of the room before; a thrown stone draws servants away from the path (W, Sewer); the guides name no wardrobe where it walks |
| **Water monster** (fan name Kaernk, file name water lurker) | Cellar Archives | invisible: only splashes and sounds. Notices the player when his feet are in the water; walks to noises; stops to eat flesh that is thrown | stay on boxes and shelves, throw flesh or books as bait, close doors (`019-flooded-cellar-archives.jpg`). A heavy box thrown on it can kill it (TV Tropes, P499) |
| **The Shadow** | everywhere | no figure: tremors, roars, red growth that closes doors and stings; hunts Daniel only in fixed scenes | dissolve with acid, go round, run |
| **Hallucinations** | Archives | a servant that turns to smoke 3 m away | none needed |
| **Insects** | dark corners | harmless, cost sanity | walk on |
| **Suitors** (only Justine) | Justine | three blinded, twisted men who hear: Alois, Basile, Malo | stand still, close doors, throw things |

A thrown thing hurts a monster only if the blow is strong enough to count. A patrolling or idle one takes the full damage, one that has noticed or hunts the player takes a fifth (code). With many quick hits by heavy things a servant can even be killed, because it heals between them; it has no death movement, so this was hardly planned (TV Tropes).

**How often?** Rarely. The studio's rule was "just a few monsters and each encounter has a story to tell" (Den of Geek, 2018). No monster actually attacks until about a third of the way in (fan list on TV Tropes). Most of them are placed for one moment: the player takes the key object, the monster appears.

## 8. Hands and physics

- **Hold the left mouse button and move the mouse.** Doors and drawers follow; levers and cranks are pulled; wheels are turned by circling the mouse (`014-laboratory-acid-valves-with-hint.jpg`).
- Loose things are lifted, pulled nearer or pushed away with the wheel, turned with R and thrown with the right button. They hang 1 to 2.2 m before the player and are thrown at 10 m per second (editor). Heavy things slow the player down.
- Doors have weight: they close by themselves when almost shut, count as open at 70 percent of their way (code), show damage in three steps and break (editor).
- Things that must fit (cog on a pin, pipe in a wall) snap into place in one second when they come near (editor). This hides the clumsy last centimetre.
- Bottles break, chairs can be stacked, books and boxes thrown. But books do not burn, curtains cannot be opened, candles are stuck to the table; players notice it (Bit-tech 2010, Worthplaying 2011).

**Moving.** Daniel walks, runs while the key is held, and crouches with a key that toggles; water, wounds, heavy things in the hands and the collapse at zero sanity slow him down (code). A jump goes higher the longer the key is held, up to a limit (code, MaxJumpCount). He can lean left and right round a corner. During a remembered voice (white flash, brown tint) his walking and running get their own lower speed until the voices end, and every monster in the area is reset (code, FlashbackMoveSpeedMul; `049-memory-red-trail-to-the-refinery.jpg`). One player minds that this slowness is used so often (P589, translated).

## 9. Kinds of puzzles

| Kind | Example | What the player understands |
|---|---|---|
| Collect and mix | four chemicals for acid; two liquids for an explosive | read a note, find parts, use the machine |
| Repair | elevator: three rods, coal, cogs, levers | one big goal made of small ones |
| Set in balance | six levers with a number above and one below each: what is pushed up and what is pulled down must each add up to 8 | a note gives the rule |
| Copy the twin | set three weights at the same unequal heights as in the room opposite | look first, then turn until it clicks |
| Physical | jam a water wheel with a pipe, pull down a bridge with a stone | the world behaves like the real one |
| Build your own tool | three parts make a hand drill; hammer + chipper; copper tube + hollow needle = syringe (the drill only makes the hole for it) | combine things in the inventory |
| Way over water | jump from box to box, bait | think under pressure |
| Fetch and assemble | six pieces of the orb in six torture rooms | courage as price |

**Several answers are allowed.** The collapsed laboratory stair can be climbed with loose planks, barrels or a box. The key in the cell pipe comes out with water or with an iron bar. The jammed bridge over the Cistern falls by a stone or a jump. The cell has two ways out, the key in its pipe too (guides W and G). All answers stand in `02-content.md`. This is one reason why players praised the puzzles.

**Finished puzzles heal.** Solving gives sanity, so progress is the best medicine.

## 10. Hard Mode (Xbox 28 September 2018, Windows 2 October, Linux and Mac 9 October)

| Rule | Normal | Hard |
|---|---|---|
| Saving | by itself | only by hand, 4 tinderboxes each time |
| Sanity 0 | collapse | death |
| Death | wake up near by | last own save or main menu |
| Monsters | as above | sight x1.15, hearing much finer, search time x2.5, run x1.2, turning x1.35, double damage from blows; the running player is twice as loud and is heard a quarter farther away (code). One blow then kills (TV Tropes, P877) |
| Supplies | plenty | fewer: players say tinderboxes are cut massively (P315, P877), oil too (P315); a barrel always gives only 10 (code). One player writes that at most eight tinderboxes can be carried in this mode (P315); no other source says so |
| Warning music | yes | no |
| Eyes in the dark | normal | weaker, half as far, slower |

It can only be chosen at the start and not changed later (Frictional, 21 Sep 2018). The achievement Illuminatus, every tinderbox, cannot be earned in it, because fewer boxes lie about (Steam news, 9 October 2018). A Machine for Pigs and Justine do not have the mode.

## 11. Winning, losing, endings

There is no way to lose for good in normal mode. The end has four forms: Alexander escapes and Daniel dies; Daniel topples three pillars and walks out free; Daniel throws Agrippa's head, which he has cut off and kept alive with a tonic, into the portal; or he waits in his cell for minutes and is taken by the Shadow. Details in `05-story-and-characters.md`.

## 12. The first 15 minutes, step by step

Order from two walkthroughs (Cyberly, GamesRadar); the minutes are a guess.

| Minute | Place | What happens | What is taught |
|---|---|---|---|
| 0-1 | dark halls | Daniel staggers along and tries to keep his name and home in mind; the player steers only half; he falls | story question, unsure body |
| 1-2 | Rainy Hall | he wakes; thunder, rose petals, a pink trail; first memento: follow the trail | journal, goal without an arrow |
| 2-3 | room beside him | a door that must be pulled by hand; table with candle and first tinderbox; a chair | grabbing, turning things |
| 3-4 | hall of armour | helmets come off, a gate stays shut; wind throws a door open | things are real, the house acts by itself |
| 4-6 | lit room | bottles break; three more tinderboxes, in cupboards and on a table | search everything |
| 6-7 | corridor upstairs | a roar, the ground shakes, Daniel falls | something big is here |
| 7-8 | small black side room | one tinderbox at the far end, crackling, view gets worse | darkness costs sanity, greed costs too |
| 8-9 | next room | the lights go out while the player is inside | light is not safe for ever |
| 9-11 | Old Archives | wind again; the lantern lies on the floor, a chest beside it | the lantern, first oil decision: burn oil, light a torch or run |
| 11-13 | end of the trail | oil and the letter, which says that he chose to forget, must kill Alexander and is hunted by a shadow (`056-note-screen-daniels-note.jpg`) | the goal of the game |
| 13-14 | same room | a lever moves a shelf: hidden way | look closely at walls |
| 14-15 | Entrance Hall | huge hall with one light shaft, first voices from the past, red growth blocks the cellar | hub, long goal, first obstacle |

No enemy can hurt the player in this time. Leaving the game here gives the mocking achievement "NOPE" ("Left when things were getting interesting", review N527).

## 13. How the game teaches

- One short text at the top edge, once, when a thing is needed for the first time (first wheel, first run, first potion). It never comes back and can be switched off.
- Pages before the first start say how the game wants to be played (a player quotes "play in darkness to increase immersion", review N775) and set the brightness with a picture that should be just visible (code). Grip found that this short notice "made a huge difference" (2017).
- Every new danger is shown once without risk: first a shape that vanishes, then a servant behind a door, then the real one.
- Advice after death says what to do in this very place.
- Voices of the past often speak the solution near the machine (`015-memory-of-the-recipe.jpg`).

What it does not teach: whether a thing must be pushed or pulled; that some obstacles can be broken (a wall for which the game even says it cannot be, N502; a cracked window that hardly looks cracked, N389; a rusty pipe to be jerked to and fro, met about 60% into the game without a hint, N725); that the side story is in the start window.

## 14. Where tension, relief and laughter come from

**Tension**
- *The water hall* (Cellar Archives, Archive Tunnels): the enemy cannot be seen, only splashes come nearer. The player must jump, close doors and turn a wheel while standing in the water. Bit-tech (2010) praised it and many players single it out (P872); a few disliked it (N16, N57, N94, N105).
- *The closet in the Guest Room:* the player reads a page, a servant breaks in, a wardrobe with its door already open stands beside him.
- *The piano in the Archives* plays while the player is in another room and stops when he comes near.
- *The warning music* begins when a monster has been near for two seconds and may go on after it has left; only looking out gives certainty (code).
- *Greed:* the best supplies lie at the end of black rooms.

**Relief**
- The four halls without monsters, with calm music. The Back Hall comes right after the water chase; the makers' commentary says it is there to "reset" the player before the next climb.
- The blue flash and deep breath after a puzzle.

**Laughter** is rare and mostly not planned: in the Wine Cellar a barrel falls on Daniel's head after he takes a thing he needs; Alexander's dry answers ("Well, that too"); monsters that break a door which stands open.

**Satisfaction:** machines that really start to move, a door closed in the last moment, understanding a diary.

## 15. What the makers tried and threw away

| Idea | Why it went |
|---|---|
| Darkness itself as the only enemy, light puzzles with mirrors | rooms made no sense, mood was gone |
| Short levels with a score and hubs like Super Mario 64 | "just didn't feel engaging" |
| Weapons (some weeks in 2009) | players thought of fighting or found the fighting bad |
| Coins for chests, a completion number on every door | made the castle a game board |
| Sanity potions | previewers said they were "ruining the atmosphere" (2010) |
| Many jump scares in the Study | cut to a couple; players were then "much more scared" |
| Punishment by death | repetition kills fear |

(Grip 2011, 2014, 2019; Game Developer 2011.) Remains of coins, sanity potion and percent counter are still in the files.
