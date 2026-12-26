# Lawn Mowing Simulator: controls and interface

**In one sentence:** built for a gamepad with analogue triggers, good there, bad with keyboard and mouse, and wrapped in menus that look clean but need too many steps. About 150 of the 861 negative reviews name the controls, most of them keyboard and mouse: it is the second biggest complaint after repetition.

## 1. Controls on each platform

| Action | Xbox / PlayStation pad | PC keyboard | Switch (`087-controls-on-loading-screen.jpg`) |
|---|---|---|---|
| Accelerate | Right trigger, half pressed = slower | W (only full) | ZR, or left stick: tilt = speed |
| Brake, reverse | Left trigger | S | ZL |
| Steer | Left stick | A / D | Left stick |
| Look round | Right stick | Mouse | Right stick |
| Start engine | Hold X | Hold Z | Hold X |
| Blades on / off | X | Z, tapped (holding Z starts the engine) | X |
| Throttle full / idle | D-pad right / left | T / I | D-pad right / left |
| Cut height up / down | D-pad up / down | E and C | D-pad up / down |
| Change camera | Y | not found | Y |
| ProView (shows uncut grass) | Hold right stick | Hold Ctrl | Hold right stick |
| Get off | Hold B | Q | Hold B |
| Lower a front deck | B | not found | B |
| Cruise control | Not at first; later there, a player with a pad names it in Aug 2026 (button not found, LB is our guess); another looked for it in vain in July 2024 | TAB, then W / S change the speed | L |
| Stripe roller down | not found | not found | R |
| Drive mode (EGO only) | not found | not found | A |
| Pick up, get on, empty the box | A | F | A |
| Run | RB | not found | R |
| Trim | not found | Hold left mouse button | not found |
| Menu: back / confirm / options | B / A / Start | Backspace / Enter / ESC | B / A / + |

(Sources: Switch loading screen; prompts in pictures; for Run on Switch a screenshot at App Trigger; player reviews. All in-game keys can be changed since 25 Aug 2022. Z for the blades: the game's prompt as a player quoted it (July 2022). A Hungarian player of June 2025 likewise uses one key for both, held to start the engine and pressed again to start cutting (the game shows Z, which is Y on his keyboard). Cut height: E and C is the prompt in a Prima Games picture; players name R and C (Aug 2025) and C and Q (June 2025).)

**Steering wheels.** Five Logitech models at launch with force feedback (Steam news, 2021-08-05), all wheels since August 2022, wheel can be switched off so that it does not disturb. Those with a working wheel are very happy. But since September 2025 about 28 negative reviews in 15 months complain about steering wheels that work badly or not at all. Ten of them name the Logitech G29, G920 or G923, and a few of these write that the wheel worked before. We found no answer from the studio to them.

**Zero-turn mowers** have two levers in real life. In the game one stick steers. "Why is driving a zero-turn mower not using the two sticks on a controller?" (player, July 2022; the same wish in 2023 and 2024).

**VR version:** hands grab levers, trimmer and tools; steering by stick or by a virtual wheel; many comfort options, still nausea (XR Source, 2024-03-30).

## 2. The main problem: speed

The whole game is about keeping a speed just below overload. A trigger can do that, a key cannot: W means full speed. So keyboard players tap W for hours. "Every second is a battle against the throttle" (player, 2025).

How it came to this: a month before release the studio wrote that "the number of people playing with a keyboard would likely be quite low in the grand scheme of things" (Steam news, 2021-07-07). On Steam that was wrong. Cruise control came one month after launch (10 Sept 2021), is not explained in the tutorial, and starts at full speed unless you press W and TAB nearly together.

Even with a pad it hurts: holding a trigger half pressed for "30 min to 3 hours" (player, July 2022). Reviews name carpal tunnel, arthritis and a hand after a stroke. This is the clearest comfort lesson of the game.

## 3. Camera

One button steps through the views in a fixed order. We know three kinds: behind the mower, first person, and a fixed view from high above, which comes right after first person (Prima Games, 2021). The high one is best for edges, and one has to click through the others each time. A player of 16 Aug 2021 speaks of "2 separate wide camera modes" with different up-and-down ranges, so there may be a second wide view (not confirmed).

Faults: mouse axes were inverted differently in each view (three separate switches since 16 Aug 2021); in 2021 and 2022 camera speed could only be set from 60 to 100%, in steps of 10, and about a dozen reviewers name this limit as a fault (Aug 2021 to Dec 2022); the head turns only in a small angle on the mower; branches cover the view. By 2026 the complaint had turned round: one player had the camera at the maximum and still needed four or more swipes of the mouse to look behind (Jan 2026), another found the default of 100% far too slow and went up to "140 or 160" (Feb 2026). So the scale now goes beyond 100%; the patch notes we have do not say since when. The studio answered the first of the two that this is "likely not something we will be able to revisit now" (Steam answer, 2026-01-23). About 35 negative reviews describe motion sickness, mostly on foot or in first person.

## 4. On-screen elements while mowing

See `061-stiga-gazebo-two-thirds-done.jpg` and `073-engine-overload-warning-switch.jpg`.

| Place | Element | Comment |
|---|---|---|
| Top right | "Progress 65.8%" with a white bar and a yellow mark at the goal; clock | Best motivator. The mark for the goal is easy to miss |
| Below it | Second value in stripe jobs, "Stripe Rating" (`070-stripe-guide-from-above.jpg`) | Clear |
| Right, under this | Black box "Notification" for hints and warnings | Repeats the same hint every time you stop; feels like nagging |
| Bottom right | Round dial: speed in the middle, fuel inside, load as white arc that turns red, "!" mark | Most important sign, far from where the eyes are |
| Left of it | Throttle bar with rpm | Hardly needed: only two states |
| Under it | "CUT HEIGHT: 6.00cm", "ENGAGED" / "NOT ENGAGED" | Shows your height, not the asked one |
| Above it | Bin in a ring that fills | Clear |
| Bottom left | Three bars: vehicle, engine, blade condition | Clear |
| In the world | Light pillar at the trailer, small bubble "Pick up object" (`053-ground-check-stick.jpg`), light-green arrows for stripes | Good, belongs to the place |

**Missing:** a small map, the recommended height next to your own, sparkle on the last tufts, a picture before and after. The hint on wrong height does not say which height is right (player, 2025).

**ProView** makes uncut grass shine while a button is held. It works while you stand still and, by one player's account (Aug 2024), also while you drive on cruise control. That player complains: "It's as if you must stand still for your eyes to work properly."

## 5. Menus

**Main menu:** a row of icons on top: briefcase (Career), stopwatch (Quick Mow, Switch), star badge (Challenge), steering wheel (Free Mow), shopping cart (add-ons). Large picture of machines behind (`084-career-save-slots.jpg`, `081-quick-mow-menu.jpg`).

**Career:** six tabs: HQ, map pin (jobs), person (staff), garage with wheel (mowers), garage with hand (trimmers), curve (statistics). Top right always: firm, money, reputation bar, weather, date (`089-hq-screen-upgrade-running.jpg`).

| Good | Clumsy |
|---|---|
| One look for all screens: black tiles, one yellow | Icons without words; the active name stands far left |
| The job sheet has everything on one page (`082-contract-sheet.jpg`) | To change an attachment you must leave the job and go to the garage |
| Test drive for each mower from the shop | A mower already given to somebody is not marked |
| Bill as a clear list (`083-contract-results.jpg`) | No "repair all"; each part one by one |
| Statistics per mower: hours, distance, area, cost, earnings (Complete Xbox) | Text runs over the picture of the machine (`088-ego-z6-garage-page.jpg`) |
| | ESC opens options, Backspace goes back: against all habits |
| | No way to leave the game from most screens; one tester could not stop a Quick Mow (Pure Nintendo) |
| | "Delete career" is next to the way out; one player deleted his firm by accident while trying to leave (Sept 2025) |
| | Button to upgrade the garage dead in Traditional Chinese (player, Dec 2021) |

The game "manages to make dealing with their UI and button controls far more tedious than the actual lawn mowing" (player with 26 hours, Apr 2026).

## 6. Teaching

A test yard with boxes, prompts in play, tips while loading. Details in `01-gameplay.md`. The largest gaps: cruise control, how to get off, where to empty the box, what ranks bring, that you may stop early. In a newer version new players could not go on before they had test-driven all three starter mowers (player, Feb 2026; the studio says one is enough).

## 7. Saving

| Date | State |
|---|---|
| Aug 2021 | Saves only between jobs; three slots |
| Sept 2021 | Cloud saves on Steam |
| Sept 2025 | Saving in the middle of a job (free update beside Heritage Park), four years late. Test drives are still not saved, and one player of April 2026 did not find the function |

About 36 negative reviews complained about the missing save. After the change some turned their vote: "They have added saving mid job, so I am happily enjoying the game now" (a review from June 2025, changed later).

## 8. Accessibility

| Has | Lacks |
|---|---|
| Larger text (Aug 2022) | Colour-blind help: "Do not play this game if you are red-green colorblind", although this player voted up (Aug 2022) |
| All keys and buttons free to choose (Aug 2022) | Hold-or-tap choice for long presses |
| Any wheel or joystick, on and off | Speed limiter on the pad |
| Motion blur can be switched off; separate volumes | Clear choice of field of view (one player set it above 90 in Aug 2022, others say there is none) |
| Vibration on and off | Sound shown as picture (deaf player, 2025) |
| Free Mow without damage, fuel or clock | Difficulty or "no fines" switch in the career |

Until August 2022 nothing could be remapped, and that shut at least one player out: "I'm heavily dependant on customizable controls. This game has none." (July 2022). One late but right update cured that.

**Steam Deck:** verified, good for short sessions, since the sleep button works as pause; players report 25 to 30 pictures a second and no graphics choices.

## 9. Lessons for a new game

1. Design for the **weakest input first**: one finger or two keys must be enough to hold a perfect speed.
2. Speed on the **mouse wheel** or as three gears; auto-drive on straight lanes.
3. Put the load sign **at the mower**, not in the corner: colour of the deck edge, sound, shake.
4. ESC is always "back". Every screen has a visible way out. Deleting asks twice and lies elsewhere.
5. A hint is shown **twice at most**, then never again.
6. Save always, at any second.
7. The "eyes" of the player cost nothing: ProView as switch, also while driving.
