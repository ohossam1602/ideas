# Amnesia: The Dark Descent: Controls and interface

"(code)" = our own reading of the open source code (GPL-3, 2020). Menu layouts were checked in the pictures named. Review numbers (N = negative, P = positive) point to the collected Steam reviews.

## 1. PC: keyboard and mouse

Default keys, as the options screen shows them (`061-options-input-and-keys.jpg`). Every action can have a second key, and "Set default keys" restores the list.

| List | Action | Key |
|---|---|---|
| Movement | forward, back, left, right | W, S, A, D |
| Movement | lean left, lean right | Q, E |
| Movement | run (hold), crouch (toggle), jump | Left Shift, Left Ctrl, Space |
| Actions | interact: grab, pull, open | left mouse button |
| Actions | throw | right mouse button |
| Actions | turn the held thing | R |
| Actions | lantern on and off | F |
| Misc | inventory | Tab |
| Misc | journal, mementos (task list), last read text | J, M, N |
| Misc | crosshair dot on and off | X |
| Fixed | lean freely: hold and move the mouse (not in the key list) | Left Alt (code) |
| Fixed | pause menu | Esc |

The mouse wheel moves a held thing nearer or farther in steps of 15 cm (editor wiki).

**Hands-on moving** is the heart of the controls: hold the left button and move the mouse as the object would move. A drawer is pulled towards you, a door swung, a lever dragged, a wheel turned by drawing circles. The game says so in its own hint (`014-laboratory-acid-valves-with-hint.jpg`): "Hold down LeftMouse and do a Circular Motion with the mouse to turn the wheel. The wheel will turn in the same direction as you rotate."

## 2. Gamepad and consoles

The PC code carries this gamepad layout (button names as on an Xbox pad):

| Button | Action |
|---|---|
| left stick, right stick | walk, look |
| A, B | jump, crouch |
| X, Y | lantern, journal |
| right shoulder, left shoulder | interact, throw |
| left trigger, right trigger | run, lean |
| D-pad right, D-pad left | mementos, last read text |
| D-pad up, D-pad down | held thing farther, nearer |
| left stick click, right stick click | crosshair, turn held thing |
| Back, Start | inventory, menu |

- Button pictures are Xbox 360 style only and appear only in hints (PCGamingWiki).
- PlayStation 4 (2016): the studio promised "some minor changes to menus and GUI to make it a bit more console friendly" and otherwise the same look and sound as on PC (Frictional FAQ, 21 Oct 2016), in 1080p at 60 frames for the main game and Justine.
- Exact button layouts of the PS4, Xbox One and Switch versions: not found (official posts, store pages that answered, console reviews).
- Phones: no official phone version is confirmed. Game Informer's info box names Android (2021); no other source was found.

## 3. Menus

**Start window of the PC version** (`058-launcher.jpg`): the title art with a red rose, tabs "General", "Graphic options", "Sound options" (video device, quality with a "Detect" button, language), and four buttons: "Remember" (the extra short stories), "Launch game", "Cancel", "Justine" (the side story). Players say the side story is hard to find: Steam asks at the start whether to run the game or this window, and only this window has the button (P685, P834); another opened it from the game's folder (P625).

**Main menu** (code): Continue (only if a save exists, asks yes or no), Start Game, Load Game (only if a save exists), Custom Story, Options, Change Profile, Exit. "Start Game" opens a window with two buttons, Normal Mode and Hard Mode, each with a short description.

**Pause menu** (code): Back To Game, Options, "Exit and Save", Exit To Main Menu. In Hard Mode "Save" replaces "Exit and Save"; it costs 4 tinderboxes, shows how many you have and is grey with fewer than 4. A save can be loaded only from the main menu, not from the pause menu.

**Player-made stories** open their own window with "Start" and "Cancel" inside the game's frame (`063-custom-story-start-window.jpg`).

**Before the first start** the game shows some pages with a picture, a text and music, among them how to set the brightness: a slider from 0.3 to 2.0 and a picture that should be only just visible (code). Loading screens show a picture and a short story text, never repeat one before all were shown, and stay long enough to be read, or until a key skips them (code).

## 4. What is on the screen

While playing there is almost nothing:

- a tiny dot in the middle (can be switched off);
- a hand sign when something can be used; the editor knows the signs grab, push, ignite, pick up, level door and ladder; items also glow faintly when Daniel is near them (fan list, TV Tropes);
- subtitles for voices, when switched on;
- a hint now and then at the top edge: the word "HINT" in red and one or two white lines (`006-entrance-hall-with-run-hint.jpg`);
- developers' commentary as turning yellow gear icons standing in the rooms, when switched on (`057-developers-commentary-icon.jpg`).

No bar for health, sanity, oil or tinderboxes, no map, no compass, no arrow. Worthplaying noted the missing on-screen display and that health is given in words (2011).

### Inventory (`055-inventory.jpg`)

| Where | What |
|---|---|
| left | a heart (health) above a brain with its spine (sanity); both change their look with the value |
| middle | 6 x 3 places for carried things |
| bottom | field for the name and text of the chosen thing |
| right | tin with the number of tinderboxes, oil gauge of the lantern, the journal book |

The room stays visible, darkened, behind the frames. Pointing at the heart or brain gives a sentence on the state, double-click uses a thing, dragging one onto another combines them, and a wrong try answers that it does not work (code).

### Journal and texts

The journal has three parts: Notes, Diaries and the quest list ("Mementos"). A found paper fills the screen as a handwritten page with the same words in clear print on top and its title above; the diaries are read aloud (`056-note-screen-daniels-note.jpg`, wiki). Long texts are split into pages, and the N key shows the last text again (code).

## 5. How the game teaches the controls

1. Each hint comes once, at the moment the thing is first needed, and never again; hints can be switched off (code; `059-options-game.jpg`). Example from the first hall: "To run, hold down LeftShift while moving."
2. The first rooms need only walking, a door, a drawer and one candle (see `01-gameplay.md`, section 12).
3. After a death a line of advice about this very place appears; it has its own switch ("Show death hints").
4. Not taught: whether a door is pushed or pulled; that some obstacles can be broken (a wall for which the game even says it cannot be, N502; a cracked window that hardly looks cracked, N389; a rusty pipe to be jerked to and fro about 60% into the game, N725); where the side story is.

## 6. Saving

- The game saves by itself at area changes and key moments; up to 20 dated saves are kept and the oldest is deleted (code). "Continue" loads the newest.
- No free saving in Normal Mode; players who want it say so (N149, N152 with a monster that would not leave a door).
- A hidden setting allows quick saving: `AllowQuickSave="true"` in the user settings file, then F4 saves and F5 loads (PCGamingWiki).
- Hard Mode: only your own saves. Justine: no saves at all.
- One player lost the progress between a Steam Deck and a PC although Steam reported the cloud as synced (N978, 2025).

## 7. Accessibility and comfort

| There is | Missing |
|---|---|
| subtitles, and a separate switch for sound captions (`059-options-game.jpg`) | text size and font choice |
| hints and death hints on or off | field-of-view slider: fixed at 70 degrees (vertical), only a config file changes it (PCGamingWiki) |
| crosshair on or off, two styles of hand signs | switch for head bob and view sway |
| brightness slider with a test picture (`060-options-graphics.jpg`) | colour-blind mode (PCGamingWiki) |
| switches for Bloom, Image Trail, Sepia, Radial Blur and Insanity, in the advanced graphics list | separate volumes: one master slider only (`062-options-sound.jpg`) |
| invert, mouse smoothing (on in the screenshot), sensitivity (`061-options-input-and-keys.jpg`) | help for deaf players: GameCritics (2010) said that without the sound cues the game would be much harder |

The blur and distortion switches lie one level down, so many players may miss them (our guess): sickness, blur, sway or white flashes still appear in about 115 of 1,037 negative reviews read (see `09-what-players-disliked.md`).

## 8. What is clumsy

| Problem | Who says it |
|---|---|
| Doors in flight: "There is no way to know as you are running towards the door which way you need to swipe" | N638; Engadget (2010) too: the controls got in the way when slamming doors and turning round in a chase |
| Grabbing and turning feel old on a pad | levers are awful with an Xbox pad (N712). The press on the Xbox One version (TheXboxHub, 2018) wrote that the game "feels very dated in its mechanics, especially when grabbing objects" |
| Pad on PC: buttons cannot be reassigned | N665 |
| Look axes reversed with a pad over Steam Link, no option to fix it | N289 (2015) |
| Mouse input feels "drunk and imprecise" and still sluggish at top sensitivity | N710 (2021) |
| Resolution and screen shape: ultrawide breaks (N896), picture moves into a corner (N990), "resolution glitches" without detail (N991) | as named |
| No borderless window; menus do not grow at 4K | N1027; PCGamingWiki |
| Text off centre with Windows display scaling | P834 |

The other side: many players praise the hands-on doors and drawers as the reason the game feels real (see `08-what-players-liked.md`). Destructoid wrote that the physics controls, the slow walk and the dark make play feel "awkward and ponderous" and would punish any try to fight back, which the game rightly does not offer (2010).
