# Five Nights at Freddy's: controls and interface

## Controls on each platform

| Platform | How you play | Source |
| --- | --- | --- |
| **PC (2014)** | Mouse only. Pointer to the left or right edge: turn. Click LIGHT or DOOR: on, click again: off. Pointer onto the bar at the bottom: monitor up, again: down. Click a box on the map: change camera. Escape: **ends the program**. Alt+Enter: window; start option /NOF: window. Keys cannot be changed | Pixel Twelve guide, PCGamingWiki, reviews |
| **PC, Microsoft Store** | As the console version; also works with a pad, uses the screen's own resolution | PCGamingWiki |
| **Phones, first version** | Tap; larger buttons, text and map | `015-first-phone-version-office.jpg`, `026-first-phone-version-camera-map.jpg`, App Store review |
| **Phones, remaster** | Tap; small buttons as on PC; how turning works by finger: not found | Google Play pictures, App Store |
| **Consoles** | Pad, with a pause screen; no bar at the bottom of the picture, because a button lifts the monitor (`011-office-left-hall-lit.jpg`); which button does what: not found. Switch also takes touch; Xbox also keyboard and mouse | Nintendo, Xbox, Vandal pictures |
| **Steam Deck** | One player: works with the pad, better with the mouse, moving through the cameras is "awkward AF" | P889 |

The control idea is excellent: five things to press, all of them things that a guard would really press, all inside the room.

## Menus

| Screen | Parts | Remarks |
| --- | --- | --- |
| Title | Name in thin white letters, New Game, Continue with the night's number below, later 6th Night and Custom Night, up to three stars, version number, "©2014 Scott Cawthon" (`001`, `002`) | A list of words with ">>" as the pointer. Fast and clear. New Game wipes the save without asking |
| Custom night | Four portraits, level 0 to 20 with arrows, a scale "(0-2)easy (3-6)med (7-12)hard (13-20)extreme", Ready (`060-custom-night-menu-pc.jpg`; phones use square brackets, `005-customize-night-menu.jpg`) | The best menu of the game: one glance, four numbers |
| Pause | Only on consoles: Continue or Menu, over a darkened room (`006-console-pause-menu.jpg`) | "CONTNUE" is misspelled |
| Settings | **None on PC** | See below |

## What is on the screen while you play

| Element | Place | Shows | Good | Weak |
| --- | --- | --- | --- | --- |
| Clock and night | top right | "5 AM", "Night 3" | Only full hours: keeps you guessing | - |
| Power left | bottom left | Percent as a number | Exact, always there | Drops without saying why |
| Usage | under it | One to four bars: green, green, yellow, red (`061-right-door-shut-light-on.jpg`) | Reading by colour and number | What a bar costs is never told |
| Door and light panel | on the left and right wall | Red = open, green = shut, white = light on | Part of the room, no floating icon | Red for "open" is a danger colour, some take it the other way round (guess) |
| Monitor bar | bottom centre | Grey frame with a double arrow | Large target | Opens by accident (N65, N29) |
| Camera map | bottom right on the monitor | Eleven boxes, lines for walls, "YOU" | Also the floor plan of the game | Hides a corner of the picture, on the first phones its middle (`026`) |
| Room name, white frame, red dot | over the camera picture | Which camera | Feels like a real recorder | - |
| Mute button | top left, first part of the call | Stops the caller | Fair to repeat players | Vanishes; beginners do not see it |

During a blackout all of it disappears. That is the strongest use of an interface in the whole game: the loss of control is shown by the loss of the controls.

**Sizes, measured by us on `010`, `015`, `026`, `027`, `039`** (share of the screen's width):

| Part | PC, 1280x720 | First phone version | Phone remaster |
| --- | --- | --- | --- |
| Camera box | 4.5% (58 x 38 points) | 8% | 4.6% |
| Door button | 3% (38 x 80) | 4.3% | 3% |
| Whole map | 31% | 57% | 32% |
| Monitor bar | 46% (595 x 42) | 54% | 46% |

On a phone screen 14 cm wide a camera box of the remaster is only about 6 by 3 mm *(our sum)*.

## Tutorial

There is no tutorial. The phone calls and the labels do the work (see `01-gameplay.md`, section 10). For many that is enough and part of the charm; the maker wanted to avoid "endless tutorials" (IGM). For others it is not: one Spanish player says that neither the way to play nor the meaning of the sounds is clear (P748).

## Saving

- Automatic, after each won night, one slot only.
- Kept on PC in `%APPDATA%\MMFApplications\freddy` (PCGamingWiki). No cloud save on Steam; consoles have it through their own services (Nintendo, Xbox).
- No save inside a night. Leaving means midnight again: "EVERY TIME I I LEAVE THE GAME FOR A SECOND IT MAKES ME RESTART THE NIGHT" (N512).

## Accessibility

| Need | PC 2014 | Later versions |
| --- | --- | --- |
| Subtitles | none | phones: 11 languages; Xbox: 11 supported languages listed; Switch and PlayStation: not found (Nintendo lists only English) |
| Volume, brightness | none | not found |
| Colour blindness | none; door buttons rely on red and green, but the label and the door itself help | not found |
| Hearing | none: kitchen, laugh and steps have no visual sign | not found |
| Light flashes | no switch; the game itself shows a warning as it starts (P78; Pocket Gamer on phones; its wording, and whether it names flashes, is not known); several players warn people with epilepsy (P390, P481) | Nintendo prints a general warning |
| One hand | yes, mouse only | yes, touch |
| Difficulty help | none | paid or built-in cheats |
| App Store page | - | "The developer has not yet indicated which accessibility features this app supports" |

A French player asked for dubbed calls because he does not understand English well and had to look up how to play (P186); a Japanese player built his own patch with subtitles and full screen (P96).

## Comfort: what is clumsy

Ordered by how often it comes up in the reviews we read (about 116 of 995 negative ones are about such technical points).

1. **Escape kills the game.** "pressing escape closes the game entirely without warning" (N5); "i keep pressing esc and having to restart my game" (N580). A few enjoy it as a joke (P444).
2. **No settings at all**, nine years later still not: "there's not even a settings menu in the game" (N754).
3. **No pause.** A phone call or a visitor costs you the night.
4. **Pointer not held in the window.** With two screens it slips to the other one, the game loses focus and you die (N458, P763).
5. **Fixed 1280x720** and no window setting in the game. Alt+Enter or the start option /NOF give a window (PCGamingWiki), but pulling that window larger leaves the picture small (N458). On some screens the picture does not fit: it is cut off (N471), sits in a black box (N479), is "WAY too big" (P221) or is stretched on ultra-wide screens (PCGamingWiki). One player asks for borderless mode and adjustable resolution (N916).
6. **The monitor flips up by accident.** "Accidentally opening your camera view when moving the cursor side-to-side is the scariest part of the game" (N65).
7. **Light stays on** when forgotten, since it is a switch and not a push button (N29).
8. **New Game next to Continue** without a question (N725, N918).
9. **Crashes and black screens** on new Windows (N899, N945, N955, N981, N991).
10. **Phone remaster:** buttons smaller than in the first phone version. A player who had beaten the hardest setting on the old one calls the new touch areas "abysmal" (App Store, 26 May 2020).

What we would change: `11-how-ours-could-be-better.md`, improvements 16 to 19.
