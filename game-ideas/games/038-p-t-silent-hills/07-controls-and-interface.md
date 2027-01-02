# P.T. (Silent Hills): controls and interface

## 1. Controls on PlayStation 4 (original)

| Input | Action | How often used |
|---|---|---|
| Left stick | walk | always |
| Right stick | look | always |
| R3 (press the right stick) | lean in and zoom; hold about 2 seconds to collect a photo piece or to answer the phone; hold up to 34 seconds at the hole in the wall (times from the port) | the main action |
| X | gouge the photo | once |
| Microphone | say "Jack" | once |
| Options button | pause, options | rarely |
| Vibration | short knocks; long pulse in the last riddle | rarely |

- No other button does anything. The touch pad, the light bar and motion are not named in any source.
- **Doors** open by walking against them (Prima Games).
- There is no list of controls in the game. The only hint is "R3" on a fallen picture in loop 2 (`033-r3-hint-written-on-photo.jpg`).

## 2. Controls in the PC port (October 2026)

| Input | Action |
|---|---|
| Mouse, W A S D | look, walk |
| Right mouse button | zoom |
| Left button, Enter or E | act |
| Esc | pause |
| Alt + Enter | full screen |
| F10 | PC settings |
| F6 / F7 | free camera / photo mode |
| J (can be set) | takes the place of the spoken word |
| Any gamepad | works like the PS4 pad, the shown buttons change with the device |

Source: port page on GitHub, 2026-12-25. Sprint is an extra option there; off keeps the original pace.

## 3. What is on the screen
- **During play: nothing.** No cross, no goal, no button, no name, no light meter.
- **Subtitles** when switched on: thin white letters with a dark rim, low in the picture, left-aligned (`068-completed-portrait-with-text.jpg`). They also translate text on walls and photos. On the first start they follow the language of the console (port); Prima still tells everyone to check first that they are on.
- **Texts in the world:** wall writings, clock, crash screens.
- **Loading:** a picture of a sunny forest, then the invented studio logo with a spooky sound (BFI, 2024-08-12; `002-key-art-forest-stump.jpg`).
- **Title:** never at the start. Only the ending shows a name.

## 4. Menus

| Screen | Content |
|---|---|
| First start | options screen once, then the opening voice (port) |
| Options | brightness with a picture of a skull scan: "Adjust the brightness until only the left image is visible."; subtitles: off or one of 7 languages; camera up/down and left/right: normal or reversed; back; quit (`071-brightness-screen-photo-piece.jpg`, `089-options-screen-pc-port.jpg`) |
| Hidden in it | the sixth photo piece lies on the brightness picture; press R3 |

Everything is on one page. No difficulty, no volume, no speed of view, no loop choice, no credits.

**Good about it:** it fits the game; no box, no loud colour; the skull scan makes even the brightness menu uneasy.
**Bad about it:** thin grey letters on black, no way to change text size.

## 5. Tutorials
None in words. The house teaches by doors, light and by blocking the way (see `01-gameplay.md`, sections 4 and 12). It works for walking and zooming, it fails for X, microphone, step counting and standing still.

## 6. Saving
- Automatic when you go through a door. No sign tells you that it saved (none is named in any source).
- After a break you start again at the last loop reached. The last loop is the exception: you begin in the start room before it (port).
- Photo pieces stay when you are caught or start again (allthings.how, 2026-10-09).

## 7. Accessibility and comfort

| Topic | Original | PC port adds |
|---|---|---|
| Subtitles for speech | yes, 7 languages | 7 more languages, size and background |
| Captions for sounds, with direction | no | yes |
| Text size | no | yes |
| Remap buttons | no | yes |
| Hold or toggle zoom | hold only | choice |
| Sensitivity, dead zone | no | yes |
| Wider view | no, fixed 55 degrees high | up to 20 degrees more |
| Head tilt and blur | cannot be switched off | each with its own switch |
| Flashing pictures | shown | "reduced flashing" option |
| Microphone | asked for; whether it works without one is open (`01-gameplay.md`, section 6) | key or trigger can stand in; microphone test |
| Faster walk | no | optional sprint |
| Fear level | no | no |

(Port files and page, 2026-12-25; pictures `090-graphics-menu-pc-port.jpg`, `091-pc-settings-pc-port.jpg`.)

**Who is shut out in the original:** deaf players (three laughs, phone and steps are sound clues), people without a microphone or who cannot speak (unless the silent way that two forum players tell of works, see `01-gameplay.md`, section 6), people who get seizures from flashes, people who get sick from tilt and blur, and everyone who cannot read small thin letters. For red-blind people the red loops are likely much darker than meant (own remark, not tested).

## 8. Comfort
- Walking is slow and even; no complaint about the speed was found in the reviews and posts searched. A blogger praised the footsteps and the light swaying because it feels like really walking (2014-09-01).
- The low picture rate makes turning smear: "Lots of blurring" (forum player, AVForums, August 2014).
- Loop 13 with blur, red light and speed is the hardest part for sensitive stomachs (guess; no complaint about sickness was found in the reviews read).
- Nothing helps the very scared: 3 of 46 reviews and 5 or more forum posts say that it was too much (see `09-what-players-disliked.md`, point 6).

## 9. What is clumsy
1. **The "use" action is a stick click.** R3 while aiming with the same stick makes the view slip.
2. **No sign that something can be used.** One player tells of an hour of "hammering every controller button against every possible object" (Quarter to Three, 2014).
3. **Zoom and collect are the same action** but need different holding times (none, 2 seconds, 34 seconds). Letting go too early gives no message.
4. **X is used once** and never announced.
5. **The microphone:** no setting, no test, no picture of a microphone. Players asked each other whether the headset or the pad listens, how loud, which word.
6. **No loop choice** and no way to see the ending again without playing.
7. **Quitting in the last loop** costs the way back.

## 10. For our game

| Element | Our rule |
|---|---|
| Look closer | one big, easy button or tap; same holding time everywhere (half a second); a soft ring shows the hold |
| Usable things | the thing itself reacts: a small breath of light or a sound when you look at it long enough; can be switched off by purists |
| Voice | optional fun, never needed |
| First start | five clear questions: brightness, language, text size, sound captions, comfort (tilt, blur, flashes) |
| Fear level | full night, or with a night light: fewer sudden scares, softer peaks, ghost keeps more distance |
| Saving | small sign, loop choice after first finish, may also be used by those who stopped |
| Screen | stay empty; show help only when the player stands still for long or asks for it |

Phones and PC are treated in `11-how-ours-could-be-better.md`.
