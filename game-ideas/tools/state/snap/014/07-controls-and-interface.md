# Firefighting Simulator – The Squad: controls and interface

Sources in short: "FAQ" = the publisher's own help document, state 5 December 2022; "picture" = read from the screenshot named; "guide" = Steam guide "Squad Commands", November 2020, recommended by the publisher; "P…/N…" = number of a Steam review in our sample. Everything read on 2026-12-25.

## Controls on foot

| Action | PC keyboard and mouse (FAQ) | Controller on PC (FAQ) | Xbox (pictures) | PlayStation (FAQ text) | Switch (pictures) |
|---|---|---|---|---|---|
| Walk | W A S D | left stick | left stick | left stick | left stick |
| Look | mouse | right stick | right stick | right stick | right stick |
| Interact: pick up, put down, connect, open, carry, climb | E (hold) | lower face button | X (hold) | Square | Y (hold) |
| Use tool: spray, chop, pry, saw | left mouse button (hold) | right trigger | RT (hold) | R2 (hold) | ZR (hold) |
| Sprint | Left Shift | press left stick | press left stick | – | press left stick |
| Crouch | Left Ctrl | right shoulder button | B | – | A |
| Camera: other shoulder or zoom | middle mouse button | – | Y | – | X |
| Flashlight | F | right face button | A | – | B |
| Command wheel | Space (hold) | left shoulder button | LB (hold) | L1 (hold) | L (hold) |
| Quick command menu, list of all tasks | Tab | – | – | – | – |
| Order mate 1, 2, 3 | 1, 2, 3 | D-pad left, up, right | D-pad left, down, right | D-pad left, down, right | D-pad |
| Order all mates at once | 4 (picture) | – | fourth direction | – | fourth direction |
| Order: put out this fire | right mouse button + 1, 2, 3 or 4 | – | RB + D-pad | R1 + D-pad | R + D-pad |
| Next objective in the list | small key sign, not legible | – | press right stick | – | press right stick |
| Menu; picture | M; Alt + F12 | – | – | – | – |

"–" means: not found. Consoles offer **four fixed layouts**; the game asks for one at the first start, so the console columns show the layout of our pictures only (`020-truck-rear-remove-cap-prompt.jpg`, `017-arrival-squad-and-hydrant-line.jpg`, `027-rescue-past-ladder-victim-is-safe.jpg`). The FAQ shows all layouts as drawings, but robots.txt does not allow programs to fetch them.

## Controls in the truck and on the ladder

| In the truck | PC key | Controller on PC |
|---|---|---|
| Accelerate / brake and reverse | W / S | right / left trigger |
| Steer | A, D | left stick |
| Handbrake | Y | right face button |
| Emergency lights | J | D-pad up |
| Siren | U | D-pad left |
| Horn | H | left face button |
| Headlights | L | D-pad down |
| Left / right indicator | Q / R | shoulder buttons |
| Camera: chase or cockpit | C | press right stick |
| Put the truck back on the road | Backspace | press left stick |

| On ladder or platform | PC key | Controller |
|---|---|---|
| Arm up / down | W / S | left stick |
| Arm left / right | A / D | left stick |
| Arm longer / shorter | R / F | right / left shoulder button |
| Second arm of the basket alone | Left Shift (hold) | left face button on PC, Triangle on PlayStation, Y on Xbox |
| Change between arm and nozzle | C | press a stick |
| Leave the basket, only near the ground | E | Square on PlayStation, X on Xbox |

Steps at the ladder truck (FAQ): pull out the side supports → enter the basket → move the arm → change to the nozzle → bring it down → leave. One hand tool may be taken up, a hose may not.

**Problems.** One key for brake and reverse annoys (N851); in early 2021 one player found no handbrake (N340). **Steering wheels** work only on PC, only for driving and without force feedback (FAQ); a Logitech G920 could not be set up properly (P45), the steering was stiff without a setting to change it (N351), an update in 2023 broke key settings and wheels for one player (N703). TheXboxHub calls the ladder arm "horribly imprecise"; Pure Nintendo's reviewer skipped all ladder calls for this reason.

## Giving orders to the computer mates

| Input (PC) | What happens |
|---|---|
| Tap 1, 2 or 3 while looking at the ground | That mate walks there |
| Hold 1, 2 or 3 for about 3 seconds | That mate follows; the same again stops it |
| Tap 1, 2 or 3 on a marked door or window | He fetches the right tool himself and opens or breaks it |
| Tap on a tool, extinguisher or hose | He picks it up |
| Tap on a victim | He carries the victim to the ambulance by the shortest safe way and comes back |
| Tap on the fuse box | He cuts the power |
| Right mouse + number on a fire | He pours water on that spot |
| Space: command wheel | Hose part (set up or fetch the next hose and follow; extinguisher), tool part (axe, pry tool, saw), top: stop and hold, bottom: close. The wheel takes the colour and number of the chosen mate; 1, 2, 3 or the mouse wheel change the mate |

Sources: FAQ; guide; training text in `004-training-order-mate-to-open-door.jpg`. Mates can bring an extinguisher but not use it: this was never planned differently, says the publisher (answer to N742, sense, from German). They cannot use ladders, baskets or truck nozzles (guide). A supply hose could not be ordered in 2020; since August 2022 it can (Steam news, Update 1). Their names cannot be changed (FAQ).

## On-screen elements on foot

There are two generations of the display.

| Element | First PC version (2020) | Console version (2022), today also on PC |
|---|---|---|
| Goal list | Dark band top left with a small diamond, thin capitals: "SEARCH AND RESCUE" and below it "incapacitated victim in bedroom" | Bigger bold text with a green ring; finished lines turn green; "Switch objective" above it |
| Clock | Top middle, thin and pale | Top left in a dark box |
| Mates | Strip top right: number, tool sign, task sign, distance in metres, colour line | Three dark boxes with a direction sign, colour diamond, tool and task sign and words such as "Starting quenching", "Moving to rally point" |
| Colours | mate 1 magenta, mate 2 teal, mate 3 orange; the same colours float over the figures | the same |
| Water | Blue bar bottom right with a drop | The same, turns red when nearly empty (`053-burning-post-low-water.jpg`) |
| Fire signs | Round grey signs with a flame on every burning spot; they shrink and vanish. In the settings they can be changed into **numbers** or switched off (FAQ) | Newer pictures show white flame signs without a circle (`093-new-fire-signs-dark-dining-room.jpg`) |
| Messages | none found | Short lines top right: "Ready at Rally Point", "Reached Target Quench Position", "Moving to Rally Point" (`093-new-fire-signs-dark-dining-room.jpg`), "Beware: Closed doors may be opened to reach target" (`092-bathroom-dinosaur-new-display.jpg`) |
| Usable things | Small white squares; the near one opens a dark label "(Hold) Remove cap – connect attack line here" | the same, clearer label |
| Key help | List bottom left, always visible, small | List bottom left, always visible, large |
| Time warning | Red band top right "Fast Mission Time expired!" (`035-fast-time-expired-man-inside-car.jpg`) | the same idea |
| Subtitles | Coloured band low in the middle, colour of the speaker | the same |

That today's PC version also uses the new display is read from Japanese PC pictures with keyboard keys and the new boxes; the date of the change was not found (guess: crossplay update of 6 May 2025, because players reported changed controller keys and a missing fire order after it, N885, N933).

## On-screen elements while driving

Goal "Respond to emergency call", clock, speed (mph or km/h), distance to the target, name of the district, small map with a blue route, key list, and in the console version the names of the crew. White corner marks on the road show the only allowed parking place (`009-cockpit-arrival-street-fire-downtown.jpg`). Leaving the truck works only inside these marks (P718). At the scene the same kind of marks frames the stretcher (`026-victim-carry-hydrant-suburb.jpg`). A second person in the cab may also look through the windscreen (FAQ).

## Menus, step by step

1. **Main menu**: New Game or Continue, Settings, Credits; level and points top right (`001-main-menu-new-game.jpg`).
2. **City map** ("Interactive City Map", ICM): pins for calls. Calls with a **truck sign** "have a bigger driving part" and put the licensed trucks forward; the others carry a **fire sign** (FAQ). Colours: white new, beige random, grey finished, blue introduction; locked pins carry a lock until the level is reached. The card shows name, picture, reward in points, "Find session" and "Begin" (`002-city-map-mission-card.jpg`). Drag to move; the mouse wheel zooms on PC (FAQ; in July 2022 a player still missed it, P253). A dice sign marks random calls. *Dice: not for ours; use a shuffle arrow or a small question mark.* A beginner's map shows many locks and a single open call (`083-city-map-level-3-with-legend.jpg`).
3. **Lobby** ("Mission Start Screen"): four figures in front of the truck, choice of truck (unsuitable ones are grey), kind of round, starting task of each player, challenge settings, start (`003-lobby-home-crafting-four-firefighters.jpg`).
4. **Kind of round**: PC "Single player", "Multiplayer" or "Steam Invite only"; consoles "Host New Session" or "Friends Only". The Public Session Explorer (magnifying glass, or D-pad up) lists open rounds; one may join calls not yet unlocked at home (FAQ).
5. **Drive or start on scene**: the choice appears for calls the host has finished once.
6. **Arrival film** of about 20 seconds (P836), which the Enter key skips (`086-arrival-film-skip-button-diner.jpg`); then the **scene** and a countdown "Debriefing in …" (`065-burnt-restaurant-debriefing-countdown.jpg`).
7. **Results**: mission name, district, state, crew with levels, three bonus boxes, "Unlocks", statistics such as water used, rooms aired, doors and windows (`067-results-screen-bonus-and-statistics.jpg`, `084-results-screen-slow-player-unlocks.jpg`).

## Settings

| Tab | Options |
|---|---|
| Gameplay | language, miles or kilometres, invert camera, vibration, controller layout; display parts one by one: fire signs (flame, number, off), distance of mates, **path of the mates**, goal marks and more |
| Controls (PC) | every key can be changed, with a reset button; mouse sensitivity, camera sensitivity for controllers, invert |
| Audio | separate sliders for master, menu, surroundings, effects, music and voices; subtitles on or off |
| Graphics | four steps (low, medium, high, epic) for various points; fire and smoke particles, shadows, textures, effects, view distance, picture finish; "Fire emits light" on or off; global illumination; screen scale; vertical sync; NVIDIA DLSS; 640 × 480 to 4096 × 2160 |

Sources: FAQ; PCGamingWiki; Steam news. In 2024 a changed key for the truck also changed the walking keys (P627). Console keys cannot be changed beyond the four layouts (FAQ); the PlayStation 5 version uses adaptive triggers and fine vibration (FAQ). The makers' own advice against stutter: global illumination off, screen scale about 70, "Fire emits light" off (FAQ; answer to N875). That removes the most beautiful part of the picture.

## How the game explains itself

- A playable **opening call** ("Baptism of Fire") before the menu, then a free training ground with eleven short lessons. The whole training takes 20 minutes (P363) to an hour (Pure Nintendo).
- Voice and text of the mates during the call: "Captain, that chemical fire needs a CO2 extinguisher" (translated from a Japanese subtitle, `043-chemical-fire-needs-co2.jpg`).
- Labels on the truck: "hoses inside", "nozzles inside" (FAQ).
- The key list never leaves the screen.
- A long help document outside the game explains hoses, orders, fire kinds and rounds once more. In reviews the publisher answers again and again that mates act only on orders (N867, P778): the game itself did not make this clear enough.
- Players praise the start (about 50 of 992 positive reviews in the sample); one calls it a small course (P327).

## Saving

- One single player profile; the game saves by itself after each finished call; saving by hand does not exist (FAQ).
- **Nothing is saved inside a call**, although big ones last 20 to 60 minutes. A stuck mate at minute 26 of 30 means starting again (P526).
- No cloud saving on Steam: several players lost everything with a new PC (N748, N754, N780, N827, P797, P873). Xbox and Switch have cloud saves (store pages).
- One player offers his finished save file in the forum, so that others can start at each fire without the drive (P757): a sign that the lock on skipping annoys.

## Accessibility and comfort

| Topic | State |
|---|---|
| Subtitles | Yes, in 14 languages |
| Text size | Not adjustable as far as known; the first PC display was small and thin, the console display is large |
| Colour-blind help | Not found (FAQ and PCGamingWiki list none). Colours of mates are doubled by numbers or directions |
| Difficulty steps | None; it "depends on factors such as how many flames to quench or how many victims to save" (FAQ). Challenges and hidden display parts make it harder, nothing makes it easier |
| Long holding | Water: the button stays pressed for minutes; one player names repetitive strain injury (P452). No switch "press once" was found |
| Holding to interact | Every action needs a circle of about 3 seconds (P718), others felt 5 seconds (N331) |
| Motion sickness | Rare, one report within an hour (N630). No slider for the field of view (N54) |
| Camera in rooms | The helmet covers up to 40 % of the view in tight rooms (P836) |
| Offline | Alone the game runs without internet after the first start (FAQ) |

## What is clumsy

1. **Exact aiming at tiny points.** "every interaction from picking up items, opening doors, to climbing through windows requires you to look at a very precise place" (P836); aiming badly drops what one carries.
2. **Only one thing in the hands, and a fixed order.** With the hose in hand no nozzle can be picked up: drop hose, take nozzle, attach nozzle, take hose (N302).
3. **One key for all.** "E" does everything (N268), so the wrong thing is often done.
4. **Only one goal is explained at a time**; the key for the next goal failed for some (N941).
5. **The basket arm** needs many small corrections.
6. **Mates are ordered by looking**, so the player must turn away from the fire to use them.
7. **The key help covers the picture** for the whole game.
8. **Played, random and locked pins** look almost alike.
9. **Good helps are hidden.** Numbers on fires and visible paths of the mates exist, but none of the reviews we read mentions them; only one tells of playing without the fire signs (N259).

## Lessons for a new game

- Teach with one door, one hose, one order; then hide the help.
- Replace the three-second holds by short real gestures; make every hold a choice between hold and tap.
- Let the thing itself glow a little instead of opening a label.
- Let each player save, pause and leave at any time.
- Give each player a starting task on the first screen, as this game does; it helps strangers without a chat.
- Offer an easier step too, not only harder ones: slower fire, stronger water, longer patience of victims.
- Give the display one voice: who, what, how far, how much water. The boxes of the console version are the better model.
