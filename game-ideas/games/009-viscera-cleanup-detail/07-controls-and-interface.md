# Viscera Cleanup Detail: controls and interface

Sources: patch notes (Steam news), PCGamingWiki, IndieDB, the Japanese player wiki, three Steam guides, a Steam forum thread, texts read from pictures, reviews. The game was not played. Of the menus only the options could be seen (098, 099); the others are described from texts.

## Principle

Nearly everything one must read or press stands inside the world: number pads, machine screens, a card reader, clipboards. The makers said it in 2013: "In keeping with our design of having minimal HUD and on-screen UI, we have a system for putting the UI on a panel on the side of the machine" (IndieDB, 2013-09-05). In play the screen shows only the tool in your hands and an outline round the thing you hold; a thin aiming circle can be switched on, and the speed mode adds three figures in the top right corner: a running clock, the score and the par time. That gives the clean look praised in 04, and it is why many players do not know what they should do.

## Controls

### Keyboard and mouse (PC and Mac)

| Input | Does | Note |
|---|---|---|
| W A S D, mouse | walk, look | |
| Space | jump | on the spot = dry your boots |
| Shift | walk slowly | holds full bins steady; option "Always Run" |
| Left button | hands: take, press; mop: wipe; sniffer: organic; welder: fire | |
| Right button | hands: let go; mop: hit; sniffer: rubbish and holes | |
| Hold left + move mouse | turn the held thing; pull levers; light a flare | since v0.60; "Activate" and "Rotate" can be separate keys since v1.03 |
| Hold left + press right | stick a note or photo to the wall | since v1.13 |
| Number keys, wheel | pick a tool: mop (1), hands (2), sniffer (3), pocket computer (5) | 1 and 2 from the slot numbers of the pad file and the guide's names (below), 3 also P496, 5 from the patch notes (v0.60) |
| E | throw | since v1.145 (2021) |
| own key | drop tool, push to talk, next and previous tool | |
| Tab, Enter | jump between boxes and new line in reports | |
| ~ | console of the engine: `fly` (move through the air instead of using the lift, N371), `DebugShowViscera` (typed with the sniffer in hand, it marks the mess still left, P585), `killnearestmess` (by its name it removes the nearest mess; guess) | players use it to get out of dead ends; since v0.33 (September 2014) `fly` and `killnearestmess` are blocked in speed mode (patch notes) |

All keys can be changed. The direction in which things turn cannot (N747).

### Gamepad (PC)
Official full support. Default buttons of an Xbox 360 pad as one player copied them from the game's file `udkinput.ini` (Steam forum, 30 June 2018); a Steam guide to the Shadow Warrior level gives the same direction pad and uses the bumpers and triggers in the same way (guide 1142536711).

| Button | Does |
|---|---|
| Left stick, right stick | walk, look (the guide names the sticks the other way round) |
| A | jump |
| X | tool slot 5, the pocket computer (patch notes, v0.60); the file also binds it to "Use" |
| Y | drop the tool |
| B | throw (since v1.145, 2021; before that "change posture") |
| LB, RB | previous and next tool |
| Direction pad up, down, right | mop, hands, sniffer (tool slots 1, 2, 3; the names are the guide's) |
| Direction pad left | tool slot 4: the broom in the guide's level, not confirmed for the main game |
| Right trigger | main action: wipe or sweep, take with the hands, switch the sniffer's mode (guide) |
| Left trigger | second action: put the held thing down (guide) |
| Right stick pressed | talk |
| Back, Start | score list, menu; in split screen Start also joins |
| Walk slowly | not found: not among these bindings, nor in the guide or PCGamingWiki. Patch v0.27 (May 2014) lists "Gamepad support for walking" but no button; perhaps it is enough to push the stick a little (guess) |

In the pocket computer the triggers are used, not the bumpers (v1.091). All players in split screen need a pad, even if one uses mouse and keyboard (PCGamingWiki). Weak points from reviews: the pad picks the wrong tool (N664), tools of two players switch at random (N785), it "lacks the accuracy to clean stuff fast" (P225), forms and menus are "maddening" with it (N664); a player with arthritis could not share pad and keyboard as other games allow (N505). One player prefers it because the mouse is too quick for his eyes (P416).

### Steam Deck
One player finished the whole game on it; the first start needs the touch screen (N885). 14 Deck reviews, 71% positive (VaporLens, 2026-04-03).

### Phone, console
Do not exist. The makers looked at a port in 2023 and found the old engine in the way (Steam news, 2023-10-20). Ideas for phones: file 11.

## Menus

| Screen | Content |
|---|---|
| Main menu | Start Assignment, Join, Office (go straight home), Options, Switch Game (main game or an add-on), Workshop list, Clear Office Data (asks first) |
| Choice of level | list from small to large, icon for official or player-made, short text, estimated time, "Best Performance" for finished levels |
| Game Rules | standard, Speedrun, time limit, ghost mode and so on (02). One player found this page empty in early access (N85) |
| Server list | search, direct address, password (P467), kick menu in the game |
| Pause menu | save, options, leave with a random joke sentence (since v0.24); no loading (P939) |

The menus got their look in May 2015 (v0.46): a brown clipboard with a metal clip, coffee-stained paper, typewriter letters and ticks as if drawn by hand; behind the text stands the mopping figure of a warning sign (098-options-clipboard-display.jpg). One list, big boxes, the chosen page in a red frame. The words are not explained. The menu has music of its own (06).

## Screens in the world

**Clocking machine** (001, 002). A screen as large as a television on a grey block with crank, arrow, number keys and a slot. When the hands point at it, a small yellow hand appears on the screen as the pointer. First view: "Please swipe your card and pull the crank. Attention: do not put gum on or around the device. Any and all perpetrators will be bumped up for reassessment. Thank you, and have a productive shift." Then "Punch Out?" and the question: "Has your janitorial work here met the requirements of the company as well as your own high personal standards?" with four answers:

1. more paperwork for extra marks,
2. "I am proud of my performance and certain it will meet with approval...",
3. "I don't care. I'm done here and the union's got my back...",
4. not done yet, just checking.

(2) and (3) end the job with the same result, though (3) sounds rebellious (Japanese wiki). In the background stands the customer's sign, at the bottom his motto, here "Waste No Profit". Name chips are put into the same machine.

**Report form** (details from the Steam guide 670115376, "Punchomatic Cheat Sheet"). It holds:

- **Incident Particulars:** boxes such as Aliens, Guns, Mutations, Military, Viruses, Explosives, AI, Rituals, Homicide, Suicide, Other (what is right in each level: 02);
- **counts:** dead aliens, shell casings, bullet holes, things burnt;
- **one death report per name chip,** with 24 causes to tick, several of which may be right: Shot, Bitten, Eaten, Burned, Blown Up, Dragged, Murdered, Eviscerated, Crushed, Thrown, Decapitated, Liquefied, Frozen, Dismembered, Stricken, Sliced, Impaled, Contorted, Stabbed, Slain, Ritualized, Halved, Impact, Other;
- **text boxes,** which only need to be filled, a union ID box, and a union report (a complaint about the company) that costs marks if anything is written in it.

The counts are checked against the level; of the tick boxes only the incident particulars and the causes of death are checked for truth, the other boxes merely want a tick. Players write the numbers down on paper beside the keyboard. Criticised as long and fiddly (09, point 14); loved by others as comedy (08).

**Result and office** (003, 004). First a clipboard "Employment Review" fills the middle of the picture: a slanting stamp ("Exceptional"), name, age, occupation "Junior Executive Janitor", status, and a short comic story of the shift, "After gazing at the hideous mess before you, you chuckled to yourself and set to work." In the room behind hangs a blue board "Work-Notice and Conduct Report" with result, time taken, team size and remarks on the forms. Newspaper pages and letters are pinned to the shelves (one headline: "Overturned barrel slays worker"), monthly photos stand in yellow frames.

**Speed mode:** three figures stand in the top right corner: the running clock in white, the live score in red and the par time in yellow (101-speedrun-clock-score-par.jpg; Steam guide 332986059 says the par time is read there).

**Machines:** arrow button or lever, state light, short joke text. **Vending machine:** pages with a picture, name and advert. **Number pad:** keys, display that flickers when a digit is right. **Sniffer:** a hand screen with bars and beeps (006).

## Settings

| Group | Options |
|---|---|
| Display (098) | resolution, window, gamma, V-sync, field of view 80 to 160 degrees (90 in the picture), split screen mode (vertical in the picture), "View Bob", five settings for shadows, light complexity with "No Flickering", light shafts, motion blur, bloom, lens flares, smoothing, sharpness, particles, mop drips, camera screens, less welder light |
| Against dizziness | "View Bob" off (its help text jokes about Bob), motion blur off, "Visual Aid HUD" on: a ring in the middle (since v0.26). It stands on another page and is off in the picture (099) |
| Content | gore off (bodies no longer burst; the blood stays), "Filter Profanity" |
| Physics | physics quality (keeps casings in the bin, costs speed), limits for splats and loose things |
| Audio | master, effects, music, ambient; "Text-To-Speech" for chat, "Global Radio", "Use All Songs" |
| Controls | mouse speed, invert, "Always Run", gamepad speed and invert, two columns of keys (keyboard and pad) |
| Reading | size of notes and pocket computer |
| Preferences (099) | employee name, colour of shirt and overalls, minutes between automatic saves, "Pickup Highlighting" (the outline), name tags |

Frame rate is capped at 62; a file must be edited to go higher, and above 144 the player walks faster (PCGamingWiki).

## Saving

- Anywhere, plus an automatic save (since v0.26, April 2014). Several files, with the automatic one apart from them, since v0.46 (May 2015). Steam Cloud.
- Loading only from the main menu (P939); old files can be deleted only while a level is running, not in the main menu (N992).
- Trophies have a file of their own, and since 2016 a dated copy is kept each time you clock off.
- The files lie open in the folder Saves (AutoSave, Save0 and up, OfficeData with door codes, TrophyData, TrunkData, IncidentReportsData); careful players copy them before clocking off, so that being fired can be undone (Steam guide 332986059).
- Weak points: stacks slide when loaded, flesh returns from inside walls, very full levels crash while loading (limit of 3,000 saved footprints since 2019, loading in portions since 2021).

## Tutorial and help

None. The only help: a briefing, texts in the options, a link to the fan wiki in the main menu (since 2016), notes in the office. Players fill the gap with guides and a teaching level. "This game doesn't teach you its rules, and its rules aren't fun" (N588).

## Accessibility

| Question | State |
|---|---|
| Colour-blind mode | none (PCGamingWiki lists none). Red blood on red metal and blue blood in blue light are hard even for others |
| Text size | notes only |
| Subtitles | none ticked on the store page (Steam, 2026-12-25); only the Shadow Warrior level speaks |
| Hearing | sniffer also shows bars |
| One hand, slow hands | no aids; precise dragging is needed all the time |
| Dizziness | wide view and no head movement help some; still 3% of unhappy reviews name it (09, point 9) |
| Languages | English only; hard for a game full of notes |
| Violence | can be softened, not removed |

## What is clumsy

1. You cannot see your own feet, yet boots are the main danger.
2. A held body or bin covers half the view.
3. The same click takes, turns and presses, so number pads and tight corners go wrong ("incredibly difficult to deal with", P890 on the pad in Evil Science).
4. No sign how full the mop is in blue or red light.
5. No list of open duties and no progress; a painted square has one word in it, such as Crates or Barrel, and nothing says how a thing must stand in it.
6. Welder, broom and shovel have no place on the belt and must be carried and put down.
7. The first start is "extremely loud" even after turning it down (N838).
8. The machine asks whether you are done, but not whether you know that forty stains are left.

## For a new game

Keep the screens in the world, the outline and the empty view. Add: feet that can be seen when looking down, see-through held things, one key that shows the open duties of this room, large buttons on pads, belts for all tools, separate click for press and take, bars and shapes beside colours, and a first room that teaches by doing. Details in 11.
