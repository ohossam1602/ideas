# PC Building Simulator: controls and interface

Read on 2026-12-25. Key table read from a picture of the settings page (`093-key-bindings-keyboard-and-gamepad.jpg`), the rest from pictures, patch notes ("Steam news", date), PCGamingWiki, press tests and reviews (N/P numbers). "Guess" marks our own conclusions.

## 1. Platforms and input

| Platform | Input | State |
|---|---|---|
| Windows PC (Steam and others) | mouse and keyboard; gamepad since 26 July 2018 (v0.8.7) | best way to play; Steam says only "partial controller support" |
| Steam Deck | gamepad, touch, own on-screen keyboard supported since 5 April 2022 (v1.15.3) | runs (P790) |
| Linux | through Proton, not official | "near-flawlessly", crash with alt-tab now and then (P699); P849 |
| Mac | none on Steam (TV Tropes names a Mac and Linux version of 2018; Steam and PCGamingWiki do not) | |
| PlayStation 4, Xbox One (13 August 2019) | gamepad moves a mouse pointer | slow but usable: PlayStation players give 4.34 of 5 |
| Nintendo Switch (13 August 2019) | sticks move a pointer; touch screen in handheld and tabletop play; 7.5 GB, nine languages (no Polish), also runs on Switch 2 (Nintendo store) | "It simply doesn't work on Switch" (Nintendo World Report, 5.5 of 10) |
| Phone or tablet | no own version; only Steam's remote play | |

## 2. All keys

| Action | Keyboard and mouse | Gamepad (Xbox names) |
|---|---|---|
| Walk | W A S D | left stick |
| Run (since 4 August 2020) | hold Shift | not found |
| Look | mouse | right stick |
| Scroll | wheel | right stick |
| Action | left button | A |
| Second action | right button | X |
| PC power on or off | P | Y |
| Leave the bench or screen | E | B |
| Menu | Esc | menu button |
| Show or hide the interface | H | none |
| Inventory | I | view button |
| Install mode | 1 | cross up |
| Remove mode | 2 | cross left |
| Cable mode | 3 | cross right |
| Pipe mode | 4 | cross down |
| Show or hide the job panel | Tab | LB |
| Move the camera sideways | middle button (hold) | RB |
| Turn the camera | right button (hold) | none (stick) |
| Zoom | wheel | LT and RT |
| Open the BIOS while starting | F2 or Delete | RB or LB |
| Change a BIOS value | no key | cross left and right |

The gamepad buttons can be changed in the same list (Steam news 2018-07-26); of keyboard and mouse only the keys (section 9).

### The menus

**Main menu** (`001-main-menu-early-access.jpg`, version 0.7.6, spring 2018): the logo with a fan top left; Career (large, with "New Game" under it), How to Build a PC and Free Build; two small square buttons bottom left, gears (options) and a door with an arrow (leave); the version number bottom right; behind the words a finished red and black PC on the desk with monitor, keyboard and mouse. Later changes (Steam news): links to social sites and to the latest news (2018-09-06), a working PC instead of the still picture behind the menu (2018-10-04), a Continue entry (named on 2018-12-12), Hard Mode reached from here (1.0).

**Pause menu** (Esc): no picture of it was found among those collected. The patch notes give these contents:

| Where | What the Esc menu offers | Since |
|---|---|---|
| Free Build | "Freebuild Options": the tool upgrades as switches, and a reset of the Free Build save | 2018-04-12 |
| Career | switches for each bought tool upgrade ("Tool Upgrade Options") | 2018-06-28 |
| Esports Expansion | the same tool switches | 2020-08-13 |
| Esports and IT Expansions | difficulty settings (timers, hidden goals and more), to be changed at any time; the note of 2021 puts them in this menu; for IT also extra tutorials for newcomers | 2020-10-29 (Esports), 2021-10-28 (IT) |

**Options screen** (the gears):

| Part | Contents | Source |
|---|---|---|
| Input and gameplay | sliders Look Sensitivity, Gamepad Cursor Sensitivity, Zoom Sensitivity; tick boxes Enable Razer Chroma, Invert Y axis, Show tool tips, Edge scrolling (the camera moves when the pointer touches the screen edge); button Key Bindings, which opens the table of `093-key-bindings-keyboard-and-gamepad.jpg`; an option to hide the IT tablet (since 2021-10-28) | `101-options-game-and-input-settings.jpg`; Steam news |
| Video | resolution and refresh rate; a picture quality setting from low to high (one player sees no difference between the two ends, N518); PCGamingWiki names a cap of 200 pictures a second and shows this panel only as a small strip, so the full list was not found | Steam news 2018-04-05; N247, N518; PCGamingWiki |
| Audio | two volume sliders, music and effects (they did not work until 2018-10-18); the loud start sound of a PC has none of its own | PCGamingWiki; Steam news; N320, N358, N699, N869 |
| Credits | a button since 1.3 | Steam news 2019-06-26 |

Other menus are part of the game's own screens: the mode bar at the bench (section 3), the inventory, the in-game PC (section 5) and the choice of workshop (`02-content.md`, section 1).

## 3. The basic movement: five modes

Everything at the bench is done in one of five modes at the bottom of the screen (`006-dusty-case-blow-out-dust.jpg`, `041-sunlit-bench-with-job-panel.jpg`): **Install, Remove, Cable, Pipe, Power**.

1. Choose the mode (key or button).
2. Install: the inventory opens, take a part, its places light up orange, click. Then **hold** the button on each screw until it is in.
3. Remove: hold on screws, click the part.
4. Cable: hold on the plug until it is loose or taken, then click the green socket.
5. Pipes: click a connection, choose a route, bend it.
6. Air can and paste are taken from the group "Tools".

**Good:** a pointer label always says what a click would do ("Blow out dust", "Close", "Install RAM" with the name of the part, `019-placing-a-memory-stick.jpg`). Wrong places cannot be used, and a red outline shows what stands in the way.

**Tiring:** a large case has some 30 to 60 holds (guess); nothing can be done to a whole group until you buy the quick tools. 44 negative reviews name it.

## 4. What is on the screen

| Element | Place | Content | See |
|---|---|---|---|
| Status plate | top right, all through the career | stars (one to five, halves), level with green bar, money in a navy field | `036-omega-os-boot-in-wood-office.jpg` |
| Job panel | right, at the bench | sender, title; tab "Objectives (2/3)" with red and green squares; tab "Parts: 190 $" with the price of the parts fitted so far, which goes on the bill (0 at the start of a job); PC status | `041`, `100-five-work-modes-and-job-panel.jpg` |
| PC status | lower part of the panel | one line that names the *first* thing missing: "Missing part(s)", "Incomplete case", "CPU needs thermal paste", "Ready to boot" | `012-status-line-needs-thermal-paste.jpg` |
| 3DMark ring | panel, lower right | last score of this PC | `041`, `042-job-with-a-3dmark-target.jpg` |
| Mode bar | bottom middle | the five modes with their keys: 1 install, 2 remove, 3 cable, 4 piping (tubes of a water loop; greyed when it cannot be used), P power | `006`, `100` |
| Mouse hints | bottom, while carrying | two or three icons with a verb | `011-green-outline-and-mouse-hints.jpg` |
| IT Expansion: its own plate | top right | XP bar, level, a face (probably the mood, guess), money | `094-it-expansion-welcome-mail.jpg` |
| Leave button | top left | door icon; until October 2018 the word "Exit" | `041`, `006` |
| Dot | middle | aim while walking | `014-first-workshop-with-ghost-benches.jpg` |
| Paper note | on bench or parcel, in the world | kind of job, first name | `036`, `043-corridor-full-of-parcels.jpg` |
| Esports: timer and money | top right | pink field with tenths of seconds, dark field with money | `068-arena-soccar-with-turquoise-floor-lights.jpg` |
| Esports: phone | lower right | time, chat with red number, likes; in the chat the only answers are seven emoji buttons (effect not found) | `059-esports-first-room.jpg`, `066-chat-with-a-player-emoji-answers.jpg` |

The status line is the best single element: it saves the player from wondering why nothing happens. It hides the *second* problem, though, so one goes back and forth.

## 5. The shop PC

A whole desktop with icons, windows that can be moved, a bar and a clock (`003-uncle-tims-first-mail.jpg`, `035-own-desktop-with-few-programs.jpg`). All management happens here.

| Window | Good | Weak |
|---|---|---|
| **E-mail** | coloured edge for open jobs, an icon per mail (wrench or fan on jobs, a person on other letters; what wrench and fan stand for was not found); labour, budget, stars and level at a glance; "PC Stats" shows every part of the customer's PC before you accept (`027-job-mail-with-hidden-wishes.jpg`) | one single inbox for offers, running jobs, bills, adverts: "all shoved into a single email inbox" (N984); no folders, no search (none seen) |
| **Shop** | pictures, four facts per part, search; filters since 29 October 2020, price filters in the inventory since 25 November 2020; categories: processors, cooling, mainboards, memory, graphics cards, storage, power supplies, cables, cases, case fans, tools (`098-healer-mail-with-repair-rites.jpg`, Russian) | the search is lost when you leave (N570); no list and no button to buy the same again; "remember the name of the component then open a new screen" (N570) |
| **Inventory** (key I) | nine colours, search box, tick "Fits this PC", red stamp INCOMPATIBLE (`023-inventory-with-incompatible-stamp.jpg`) | nothing stacks (N228), new parts land at the end of the list (N386), new and used mixed; marks for used and new came in October 2020 |
| **Bill window** | a clear closing scene: goals, invoice, wishes, stars, one sentence of the customer (`028-invoice-with-customer-review.jpg`) | shows hidden wishes only when it is too late |
| **Will It Run?, Part Ranking, Market** | each answers one question well | must be bought, installed from the stick, and each installation wants a restart (N122, N984) |
| **Bongle** | reviews as they really look on the internet (`029-review-site-with-one-star.jpg`) | read once, then forgotten (guess) |
| **Cloud Notes** (since 22 December 2020) | write on any PC | text only, a separate program; came 33 months late |

**Calendar on the wall:** a month at a glance, green deliveries, red bills, orange jobs, "End day" (`024-calendar-with-rent-and-deliveries.jpg`). Only four lines per day are shown, and long names are cut; with many orders it becomes "very inconvenient" (P704, translated).

**IT Expansion:** a tablet that opens anywhere, also at the bench, with tickets, calendar and shop. It answers most of the complaints above; a Japanese player with 148 hours finds it handier (P933).

## 6. The missing piece: notes and links

The largest interface complaint (77 of 995 negative texts, about 14 of the positive ones). When six PCs wait and eight parts arrive, the game does not say which part is for whom.

- "There is no way to know exactly what part is for which pc" (N110).
- "I felt myself spending more time checking the emails and trying to remember which parts went in which computer than I did actually working on the computers" (N472).
- "Putting the information on the paper note at the bench would have solved this ... let me make my own notes, I am not a computer" (N269, translated from Portuguese).
- "I really wish there were an estimate sheet" (N122, 69 helpful votes, translated from Korean); this player keeps a real text file open beside the game.

**Lesson:** a management game must do the remembering, so that the player can do the thinking.

## 7. Tutorials and help

| Help | How it works | Judgement |
|---|---|---|
| "How to Build a PC" (main menu) | black room, floating parts, white cards; each part is named and explained; then you build one PC (`017-how-to-build-a-pc-labels.jpg`) | a teacher shows the game in his lessons (P577); 29.6 % of players finished it. Some never find it, as it lies outside the career (N864, N558) |
| Pop-ups in the career | one window per new thing: first PC, dust, diagnosis (`002-first-pop-up-level-1-minus-15-dollars.jpg`, `013-help-window-diagnose-whats-wrong.jpg`) | short, clear, come at the right moment |
| Tim's mails, Dr Waterman's job | teach paste and test by a story | best part |
| Overclocking, water loops, benchmark goals | hardly explained | "I didn't really understand it" (P120, translated from German); 27 negative reviews miss guidance |
| Difficulty switches | Esports: timer, hidden goals visible (29 October 2020); pause menu: difficulty and tutorials (28 October 2021). Hidden goals are extra wishes outside the task list, such as a certain desktop picture, paid with money and experience (TV Tropes) | came late: two years and more after the start |
| Hard Mode | takes away outlines and guides; pay halved (P684) | for experts |

## 8. Saving

- Several saves by hand, own names since 31 May 2018; possible at any time in the menu, also at the bench (guess from reviews that save before every purchase).
- **One automatic save**, written at the change of day. A new game writes over it; the game warns since July 2018. Hard Mode has its own since October 2019.
- Steam Cloud is supported.
- Saves of November 2018 and older cannot be opened in the new career.
- 34 of 995 negative reviews tell of lost or broken saves. Known causes: a single graphics card model that broke files (mended 23 March 2021), crash while saving.
- Because one missed wish costs stars, many players save before they hand a PC in and load when they lose a star: "Save scumming is practically required if you want to get 5 stars" (N196); a Japanese guide review explains the best moment (N267, 28 helpful votes). **When players reload to be allowed to play in peace, the rule is wrong, not the player.**

## 9. Accessibility and comfort

| Point | State |
|---|---|
| Change keys | walking and mode keys yes; mouse actions have no field in the list (`093`); PCGamingWiki: "Movement only. Mouse buttons not configurable". A patch note of 24 May 2018 says mouse buttons can be bound, but players still ask for it later |
| One-hand play | not possible without tricks. One of the four most voted reviews we read (801 votes, P263): "I am missing an arm ... wanted to use the forward and back buttons of the mouse ... please help me, I want to play" (translated from Portuguese) |
| Colour-blind mode | none (PCGamingWiki); red and green carry the goal state |
| Text size | not found; small on the Switch |
| Subtitles | not needed, no speech |
| Hold instead of click | cannot be changed (none found); hard for painful hands |
| Motion | wide view, jerky walk; no slider for field of view (N320) |
| Time pressure | none in the career; can be switched off in Esports |
| Reading | very much text; story mails stay English in at least the Korean version (Namuwiki) |
| Languages | ten; 28 negative reviews name bad or missing translation: programs of the IT Expansion have Chinese names in the mail and English names on the stick (P703, N208); three achievements state a wrong condition in Korean (Namuwiki) |
| Flashing lights | a switch to calm them was not found (settings pictures, patch notes) |

## 10. The consoles: what goes wrong

- Nearly all of the time is mail, shop or bench, and all three are made for a mouse: "Everything about the way you interact with the game" is the one minus point (Nintendo World Report).
- Tiny targets: a clip on a memory stick, a thin cable.
- The pointer slows and snaps to icons: a good help, not enough.
- Touch: "the game is so small on the touch screen that you can't really see what you're doing", and a wrong touch turns the camera.
- Plugging in a PC: "an awkward analog back and forth" (Kotaku).

## 11. What is clumsy, in order, with a mending

| # | Clumsy | Better |
|---|---|---|
| 1 | parts are not tied to jobs | order from the job; the box carries the customer's name |
| 2 | wishes are hidden in the letter and gone at the bench | a slip on the bench with all sentences of the letter that hold a wish, to be ticked |
| 3 | hold for every screw | one press per screw, hold for all of a part; choice in settings |
| 4 | restart after every program | one stick, one tick list, one restart |
| 5 | shop forgets the search | shop keeps state; "same again", "compare", "fits this PC" everywhere |
| 6 | walk to lamp, PC and door each evening | one "close the shop" button at the door |
| 7 | long bars without anything to do | hand over to the background, tell when ready |
| 8 | inventory without stacks | stacks with number, states "new, used, broken" as icons |
| 9 | mail for everything | three boxes: offers, work, post |
| 10 | pointer on a gamepad | jump from part to part with the stick, no pointer at all |

## 12. What is worth taking over

- A label at the pointer that says the next step in words.
- Outline colours, with a second sign added for colour-blind players.
- The status line that says what is missing now.
- The closing bill with a sentence of the customer.
- A paper note as the bond between desk and bench.
- A key that hides everything for pictures (first U, since 2 August 2018 H).
- Bought helps can be switched off again.
