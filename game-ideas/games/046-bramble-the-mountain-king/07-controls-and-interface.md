# Bramble: The Mountain King: Controls and interface

Sources: Pure Nintendo (Switch, 1 May 2023), PCGamingWiki, Magic Game World (default PC keys), PlayStation Store, SVG, the walkthrough by Into Indie Games with its pictures, PowerPyx, the makers' patch notes on Steam, Steam reviews (N and P numbers). **Not found:** pictures of the main menu, the options, the chapter choice and the death scene, and a full button table for PlayStation and Xbox. Where I looked is written in 12-sources.md.

## Controls

| Action | PC, keyboard and mouse | Pad (Xbox names) | Switch |
|---|---|---|---|
| Move | WASD | Left stick; the direction cross works, too, and one player finds that the boy walks faster with it than with the stick (P1067, translated, Russian) | Left stick |
| Run | Hold Left Shift | Hold right shoulder button (guess, after Switch) | Hold R ("Right to run") |
| Jump | Space | not found, probably A | not found |
| Crouch | Left Ctrl | Left shoulder button (guess, after Switch) | L ("Left to crouch") |
| Take, open, push, read | E | not found, probably X | Y |
| Back | R | B (seen as "Return B") | not found |
| Let go while climbing | not found | B (P833) | not found |
| Hold up the light, aim | Hold right mouse button | Hold LT | Hold ZL |
| Throw | Left mouse button, only when the white ring shows (N365) | RT | ZR |
| Turn objects, turn pages | WASD | Stick | Stick |
| Row | perhaps A and D: N375 names these two keys right after the rowing (translated, Russian; not certain) | LT and RT (N341) | ZL and ZR (guess) |
| Menu | Esc (guess) | Menu button | + (did not always react, Pure Nintendo) |

On a keyboard some scenes ask for two or three keys at once (081-three-keys-at-once.jpg: Space, E and Left Shift). The patch of 21 June 2023 repaired these for keyboards on which several keys together were not read. Players advise a pad (P838); one says he could not finish some parts with keys (N393).

## How it feels in the hand

- Olle turns slowly, starts slowly and has a floating jump. Press words: "sluggish" (PS3Blog, COGconnected), "clunky" (Shacknews, TheXboxHub, Use a Potion).
- Direction follows the camera. When the view swings, your "forward" changes under your thumb (N172, SVG).
- Aiming with a pad is stiff, so the game helps strongly: the ring jumps to targets. Without the ring the throw does nothing useful (walkthrough).
- The hold while climbing is automatic. Leaving it is not harmless: he can only jump off backwards, never to the left or right, and P833 died several times before finding that out (translated, Chinese).
- Running needs the stick pushed fully (N312). Some press jump all the time because it is faster (N320).
- **Hold, tap or hit fast?** The signs do not tell. Rowing, stabbing and turning differ (SVG, P617).

## What is on the screen

Nearly nothing. All signs are white, as if drawn with chalk or a pen, and use an old book letter.

| Element | Look | Where |
|---|---|---|
| Point of interest | A small white dot on things that can be used | 065-room-full-of-small-dots.jpg |
| Action sign | Double ring with the key letter; it takes the place of the dot when you stand close | 065, 068-library-of-the-lantern-man.jpg |
| Back | "Return" and a key in a ring, top right, only in close views | 080-shelf-with-signs-on-the-bottles.jpg |
| Turn | "Rotate" and a ring with four arrow keys | 093-clock-puzzle.jpg |
| Aim | Small ring with a cross in the middle of the picture | 066-karrhaxan-rises-from-the-water.jpg |
| Target | Larger white ring on the target | 038-aiming-at-the-pinecone-folk.jpg, 072-aiming-at-the-hanging-figure.jpg |
| Counting | White shapes top left: eight little gnomes, the missing one is pale; four berry heads on the farm | 016-hide-and-seek-counter.jpg, 017-herding-the-cloudberry-babies.jpg |
| Collected signs while mixing | Drawn signs top left | 080 |
| Hint in the world | "Sprint" and its key lie in perspective in the landscape | 018-sprint-hint-painted-in-the-world.jpg |
| Several keys | Two or three rings with small arrows | 081 |
| Dream signs | A ring of keys like chalk on a blackboard | 054-key-ring-in-the-rain.jpg |
| Subtitles | White book letters at the lower edge, middle | 007-storybook-page-with-subtitle.jpg, 100-climbing-the-sword.jpg |

There is no life bar, no map, no list of tasks, no arrow, no hint button, no bag. Nintendo Blast misses a place to look again at found things.

**Why it works:** nothing disturbs the picture, and the few signs look as if they came out of the storybook.
**Where it fails:** the hero can be covered by grass or fog, the ring in the distance is hard to see, and nobody says what a boss wants.

## Menus and options

| Option | Present? |
|---|---|
| Difficulty | No |
| Text language | 18 languages |
| Subtitles | Yes; the PlayStation Store calls them "Subtitles (Basic)": main story and main characters only |
| Volume | Total, effects, music, narrator |
| Brightness (gamma) | Yes, asked at the start; players advise to set it higher (P382). Reports differ on later changes: SVG had to change it often while playing, N412 writes the same about brightness and contrast (translated), but three could not get back to the setting after the start (N227, N370, N383). Where the setting hides stands in no source |
| Colour blindness | Three filters (for red, green and blue weakness) with a slider for strength |
| Picture quality | Several steps; frame limit 30 to 240; edge smoothing TAA |
| Switch off depth blur, motion blur, grain | Not in the menu (N38, P60, P1066). On PC by hand: P60 passes on lines for the file Engine.ini (under AppData/Local/Bramble_TMK/Saved/Config/WindowsNoEditor) that take away all three, and wishes them as options in the game; N38 says that most of the depth blur can be taken off there |
| Very wide screen | Not in the menu: black bars (037-ultrawide-screen-with-black-bars.jpg). On PC with outside help: PCGamingWiki names the Universal Unreal Unlocker against the bars, a line for Engine.ini that changes the angle of view, and "Lyall's fix"; N206 finds that the fix looks odd. The makers' reason, as P350 passes it on: one could see past the edge of the sets; P350 says that this does not happen |
| Skip film scenes | Yes (P132, translated, Japanese; the patch of 21 June 2023 repairs a fault that came "if you skipped the belltower cinematic") |
| Key change | Partly: moving and acting can be changed, turning objects and pages stay on WASD (P241); some mouse buttons can be chosen but do not react (N393) |
| Turn the up-down axis | For aiming and looking only |
| Vibration | Yes, praised (P700); PlayStation 5 with special triggers and pad speaker, on PC only by cable; there triggers and vibration may fail until Steam's own pad settings are switched off (P543, translated, Ukrainian) |

**The main menu** is hard to read: it is not clear which line is chosen, "BAD font choices and shading" (N142). At release the menu took button presses while it was still fading in, and "new game" was chosen first; the patch of 10 May 2023 repaired this, because players lost their progress that way.

## Saving

- One automatic save. No saving by hand, no second place.
- Checkpoints come very often, in bosses after most rounds.
- **Quitting costs ground.** Who leaves the game goes on from the saved place in the chapter, not from where they stood, and may have to clear the same part again (P515, translated, Japanese). N35 had solved a puzzle and stood in front of it again after the next start (translated, Chinese); P17 was set back 40 minutes in the first days after release.
- No sign tells when it was saved (P523).
- The pause menu can load the last checkpoint (the line stays untranslated in the Russian version, P756). That counts as a death for the achievement "Survivor".
- **Danger:** "Select chapter" starts that chapter and throws away the running place (N142, N210).
- **Lost saves, old fault:** in the first weeks the save fell back to chapter 2, Nearby Forest (N10, 3 May 2023), or was gone at the next start (P55, 5 May 2023; P70, 18 May 2023). The patch of 10 May 2023 repaired the fall-back.
- **Lost saves, never repaired:** a crash or a broken script wipes or ruins the only save (N230, 27 December 2024; P460, 5 January 2025; N247, 23 January 2025; N328, 14 December 2025). Steam shows no patch after 21 June 2023. Details in 09, Bugs named.
- Steam stores the save online. Hunters of the no-death achievement switch that off and copy the file by hand (P1080).

## How the player is taught

1. The bedroom teaches dots, turning, pages.
2. The first path teaches climbing and jumping without any sign.
3. The sister teaches throwing by a ball game.
4. A few words lie in the world.
5. From chapter 5 on there is no teaching; trying and dying replaces it.

## Accessibility: good and missing

| Good | Missing |
|---|---|
| Filters for colour blindness | Any help with difficulty: no slower mode, no longer time, no way past a hard part (only films can be skipped) |
| Narrator reads all books aloud | Signs on the picture for important sounds (N258) |
| Four volume sliders | Own slider for cries (N40) |
| Generous aiming help | Switch instead of holding for running, crouching, light |
| Little text | One-button version of fast presses and three-key grips |
| Warning before the start (flashing pictures, cruel scenes) | Filter for the cruelest scenes; the player is only warned, he cannot soften them |

P91 (89 votes) is typical: "Maybe if they add a casual setting for older gamers and kids I'll come back to it."

## Comfort by device

| Device | Facts |
|---|---|
| PC | Needs little; default settings heat some cards (P241) |
| Steam Deck | "Verified", but 15 to 60 frames (N187, N252, P601, P861). The film scene on the tower (the patch notes call it the lighthouse) at the end of the plague village stays black for some and blocks the game; the patch of 10 May 2023 was meant to skip it, yet reports go on until December 2026 (09, Bugs named). Ways out named by players: another Proton version (GE-Proton helped P861, and P936 finished the game on Linux with it and says that it runs smoothly, June 2026, translated, Portuguese; several other versions did not help N386), playing that scene on a PC (P640, N420), another player's save file (P841) |
| PlayStation 5 | Best equipped: pad speaker, triggers |
| Xbox | One report of sound behind the picture (Indie Games Devel) |
| Switch | Weak picture and pace; holding ZL for the light while balancing is tiring (Pure Nintendo) |

## What is clumsy, in order of weight

1. Heavy, slow hero in tasks that ask for exact steps.
2. Camera swings that turn the direction keys.
3. No help to see where a jump lands.
4. No word on what a sign wants (hold, tap, mash).
5. Light on a held button while climbing and balancing.
6. Chapter choice that wipes the place in the story.
7. Keys that cannot be changed.
8. Depth blur, motion blur and grain without a switch in the menu, and scenes that stay too dark.

## For our game

1. Direction on the stick stays the same until the player lets go of it, whatever the camera does.
2. A soft shadow or ring shows the landing place.
3. Every sign has three clear forms: a full ring for tap, a ring that fills for hold, a beating ring for fast presses. A setting turns all of them into "hold".
4. Light on or off by one press; hold only for aiming.
5. Touch screens: walk with the left thumb anywhere on the left half, tap an object to use it, draw a line to throw. Nothing in this game needs more than that (guess).
6. Three save places, and the chapter choice always opens a copy. The last good save stays until the new one is complete, so a crash costs minutes, not the whole game.
