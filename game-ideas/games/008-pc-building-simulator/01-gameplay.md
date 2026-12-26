# PC Building Simulator: gameplay

Read on 2026-12-25. Rules come from the Korean wiki article (Namuwiki, the fullest text on the career), the patch notes (Steam news with date), press tests, guides and the 1,988 player reviews we read. Numbers such as (N112) or (P195) mean review number 112 of the negative or 195 of the positive ones in our collection. Numbers such as (027) mean a picture in `images/`. "Guess" marks our own conclusion.

## 1. What the player does, sees and decides

You stand in a small workshop in first person. You see no hands and no people. You **walk** to objects, **carry** PCs, **work** on them at a bench with a camera that turns freely round the case, and **run the shop** on the in-game PC (mail, parts shop, bank, review site, calendar).

| You decide | Why it matters |
|---|---|
| Which jobs to accept | Refusing costs nothing (except the first story jobs, which cannot be refused); quitting an accepted job gives one star (Namuwiki) |
| Which part to buy | Must fit, must be equal to or better than the old one, must stay in the budget, should please a hidden wish |
| New or used | Used parts are cheaper; many customers lose a star for them |
| Which delivery | 10 $, 30 $ or 100 $: slow, next day, at once. You pay it, not the customer |
| What to do while a bar runs | With two or three benches you work in parallel |
| When to end the day | Only leaving the shop (or the calendar button) starts a new day; new mails, PCs and parcels come only then |
| What to buy for yourself | Tools that save clicks, benches, programs, your own PC, shares in the shop |

## 2. Modes

| Mode | Goal | Money | Parts | Source |
|---|---|---|---|---|
| **Career** | Pay the bills, earn stars and levels, buy the shop from Uncle Tim | starts at -15 $ | unlock with levels | Namuwiki |
| **Hard Mode** (from level 10 of the normal career) | Same, but port and cable guides are hidden and labour pay is halved; own autosave | tighter | as career | Steam news 2019-01-29, 2019-10-28; P684 |
| **How to Build a PC** | Lesson: build one given PC step by step in an empty black room | none | fixed set | 017; PCWorld |
| **Free Build** | None. All parts, tools and cases without limit; several saves; the total price is still counted | none | everything | 037; Namuwiki; TechRaptor 2021-10-28 |
| **Esports Expansion** (paid) | Serve a team for nine weeks, win matches and "likes", move to better teams | 1,000 $ a week at the start | everything open from the start | 062; SteamAH; P684 |
| **IT Expansion** (free) | Work through tickets as support worker, rise by levels, enlarge the office | each job pays one full sum, so cheap parts pay off (P704) | everything open; story jobs unlock with level | Namuwiki; P684 |

There is **no multiplayer**. The only contact with others was an optional leaderboard of the best own PCs (Wikipedia), Steam Workshop pictures for the wallpaper (Steam news 2019-12-17) and competitions run by the makers.

## 3. A day in the career

1. **Arrive.** The room can be dark; switch by the door. Switch on the shop PC (some seconds of start-up).
2. **Read mails.** Up to 4 job offers a day (Namuwiki; one player counted about 3, P31), plus story mails, bills, adverts, joke mails.
3. **Accept or reject.** Accepted PCs stand in the corridor the next morning; the corridor holds 8, the rest wait (Namuwiki).
4. **Order parts** in the shop program; choose delivery; pay.
5. **Fetch a PC** from the corridor. A yellow note shows the kind of job and the customer (010, 043).
6. **Set it on a bench.** Plug power, monitor, mouse, keyboard and the USB stick, one click each, or all at once with the Auto-Connect Tool.
7. **Work and test.**
8. **Put it back** in the delivery area. A goal line reminds you if this is the last step (041).
9. **Collect** from the mail: invoice, hidden wishes, stars, text of the review (028).
10. **Go home**: switch off lights and PCs (they count in the power bill), walk out of the door or press "End day" on the calendar (024). The next day begins at once.

There is no running clock inside a career day: no picture of the career shows one, and the day ends only by your own act. Pressure comes from due dates, bills and full benches. Weekends are marked, no parcels come then (024).

## 4. Handling a PC: the tactile core

| Step | How it works | Detail |
|---|---|---|
| Choose a tool | 1 Install, 2 Remove, 3 Cable, 4 Piping, P Power | tool bar at the bottom (042, 093) |
| Open the case | Remove mode; hold the mouse on each thumb screw; the panel then lifts off | drive cages, covers and power-supply shrouds can block other parts, exactly as in the real case (P33) |
| Take a part out | first its cables, then its screws, then the part | the part goes to the inventory; a customer's part carries his name |
| Put a part in | choose it in the inventory; places where it fits glow; click; close the clips or turn the screws | orange = target place, green = can be used, red = blocked (018, 019) |
| Memory | open the clips, push the stick in | all sticks must be of the same maker and speed; mixing is refused (Namuwiki) |
| Processor | lift lever, lay in, close lever, **thermal paste (one click)**, cooler, fan cable | forgetting the paste is the running joke and the worst mistake |
| Mainboard | stand-offs first (8 to 10), then the board, then as many screws | the step players hate most without the quick tool (Tom's Hardware 2018-04; P586) |
| Cables | click socket, click plug; the game draws the cable itself | no tying, no hiding behind the board; colours can be bought |
| Water loop | place radiator, pump/reservoir, blocks; then draw tube by tube from fitting to fitting, soft or stiff, any route; fill with coloured coolant; drain before changes | from version 0.9.0 (Steam news 2018-10-04) |
| Power on | button or P; BIOS picture, then OmegaOS desktop | a missing cable means no start; a side panel may stay open for tests |

**Physics:** there is almost none. Parts snap to places, nothing falls, nothing can be thrown or bent. The producer explained why: makers of the real parts would not like to see them melt or fly (PC Games Insider 2018-05-04). What *is* checked: cooler height against case width, card length, radiator places, board size, power connectors, socket and chipset. Collisions of odd cases can lock a part in for good (a bug, see `09`).

## 5. What the machine simulates

| Simulated | Rule |
|---|---|
| Fit | socket, board size, memory type, number of slots, cooler and card size, connectors of the power supply |
| Power | sum of watts against the supply; too little gives blue screens or no start. The players' calculator counts 30 W plus the processor plus the card or cards |
| Heat | processor and card warm up with load and clock speed; no paste or an unplugged pump gives absurd values (one player saw 1,254 degrees, P306) |
| Cooling (as worked out by a player, P933) | case fans give a small bonus with a cap; an all-in-one water cooler helps only the processor; a custom loop cools only what is in it, by the sum of its radiators, without a cap; each case has a hidden bonus |
| Speed | 3DMark total = 1 / (0.85 / graphics points + 0.15 / processor points), rounded down (program text of the players' calculator, see 12; picture `097-3dmark-result-with-both-scores.jpg`: 7,984 and 8,391 give 8,042). The often told sum graphics x 0.85 + processor x 0.15 (PCWorld 2018-03-31, Namuwiki) is wrong by up to about 1,000 points when the two parts are far apart: card 6,896 with processor 2,129 gives 5,162, not 6,181. Memory counts through speed and number of sticks, not size (calculator; Namuwiki) |
| Overclocking | base clock, ratio, voltage in the BIOS (031); graphics by a tuner program (032); every single part has its own luck |
| Damage | processor and memory can die from too much voltage, graphics cards cannot (Steam news 2018-06-21). Memory: 1.8 V safe, 1.85 V half die, 1.9 V nine of ten, 1.95 V all; processor: safe up to 1.70 V (Namuwiki), while the BIOS text warns above 1.5 V |
| Software | operating system from a USB stick, programs through "Add/Remove Programs", restart needed, virus scan; faster on SSD and M.2 (Namuwiki) |
| Power bill | lights and running PCs raise it |

**Worked examples** (our own calculation with the calculator's formulas and part data of version 1.15.3):

| Change | Result |
|---|---|
| Ryzen 5 1400, one memory stick at 2,133 MHz | 3,273 processor points |
| the same with two sticks (second memory channel) | 3,543 |
| two sticks at 2,666 / at 3,200 MHz | 3,716 / 3,890 |
| ASUS Strix GTX 1070 OC as delivered | 5,749 graphics points |
| the same with +100 MHz core / +100 MHz memory | 6,001 / 5,839 |
| two equal cards (205 cards that allow it: 131 SLI, 74 CrossFire) | 1.84 times the graphics points on average (0.83 to 2.21) |

A player cannot see these formulas. The game shows the result, a list that ranks parts, and "Will it run?".

**Not simulated:** graphics inside processors (a card is always needed, cheapest 75 $), the front-panel pins one by one, which slot a memory stick sits in (two sticks in any slots run as two channels, N826), memory timings (N162, P144), cable length and tidiness, optical drives, customers' data, noise, half-broken parts ("A part either 100% works or it doesn't", TechRaptor 2018-05-24). Players who build PCs list gaps like these again and again (N162 with 577 helpful votes, P144).

## 6. The ten kinds of jobs

From Namuwiki, checked against reviews and pictures. "Labour" is your profit, "budget" pays the parts; delivery is always yours.

| Job | What to do | Difficulty and catch |
|---|---|---|
| **Remove viruses** | Plug in, install the scanner from the stick, restart, scan, clean (008) | easiest money, no parts; alone only once or twice a month later on |
| **Clean out dust** | open the side, spray air at every part (006) | easy; one missed speck counts |
| **Replace X** | the broken part is named; new one must be equal or better; a new drive needs the operating system again | sometimes the budget is under the price of a new part, so only a used one works |
| **Upgrade X** | more memory, bigger drive, faster card, more lights, second card | lights: number and colour are counted; lights on graphics cards do not count. Two cards: check power supply and board |
| **Reach a 3DMark score** | calculate, change parts or overclock, run the test (042) | the hardest and most disputed job; 1 point too few is a fail |
| **Run a certain game** | look up minimum or recommended needs in the bought program "Will It Run?" | easy after buying the program |
| **Build a PC** | everything new, within budget, often with score or game | long; checks: starts, no part missing, paste |
| **Diagnose and fix** | find the broken part yourself (see 7) | parts can only be ordered after the test, so it takes two days |
| **Overclock** | reach a wanted clock | some wishes are impossible; for a repaired PC the old part must stay |
| **Install custom water cooling** | loop for processor, card or both | block, radiator and tank cost at least about 500 $; cards that come with a block start near 650 $ |

Many later jobs mix two or three of these.

## 7. Diagnosis: symptoms and causes

| What you see | Broken part |
|---|---|
| Nothing happens at the power button | power supply or mainboard |
| Fans turn, no picture | graphics card |
| Picture with a text at the bottom, for example "No CPU Found" | the part named |
| Starts, but finds no system | drive |
| Starts, crashes only in 3DMark, blue screen CLOCK_WATCHDOG_TIMEOUT | paste missing under the cooler |
| Starts, but the job is not accepted as done | virus, dust, fan or a drive |
| Everything works | nothing is broken: the next day the customer writes that it was his own cable |

Shortcuts players found: the budget gives the part away ("a budget worth exactly the broken part, to a dollar", N112); a brand the customer "loves" is often the broken part's brand; and any part that is taken out shows "broken" in the inventory, so taking everything out solves every case (ComputerBase 2018-04-02).

**Rules of the repair** (patch notes): a new part must be of a similar kind to the broken one; a processor that gets too hot first slows itself down; an unstable overclock or a graphics card that gets too hot gives a blue screen. Two cards in a badly cooled case were the usual cause of that, so the studio let players compare case fans.

## 8. Hidden wishes and the star rating

This is the cleverest and the most argued rule. The mail says more than the goal list (027). Each missed wish costs a star since version 1.0; some faults cost four at once.

| Factor | Words that hint at it | Rule |
|---|---|---|
| Job finished | none | quitting = 1 star |
| Budget | the budget number | over it = 1 star, but ordinary jobs forgive about 10 % (two guides: Steam guide 2114760715, Namuwiki; one player wrote in February 2019 that 10 $ over got him a one-star rating, N102); story customers do not mind at all unless a goal states a sum |
| Thermal paste | the reviews of Tim's time | forgotten = 1 star |
| Only new parts | "no second-hand" | one used part costs a star; new cases once came with "used" fans by a bug (fixed 2021-07-14) |
| Run 3DMark at the end | "I hear 3DMark is a great way to test stability" (027); a son who runs it every day, or a habit of testing after each change (Korean wiki) | must be the last step; any later change means a new run (N863) |
| Dust | "Is it ok that it's so dusty?" (028); the case looks grey (096) | every speck |
| Viruses | "I think I clicked on something bad" (028), odd pop-ups, slower than before | scan and clean |
| A favourite maker | "big fan of ..." | one part of this maker is enough |
| Cable colour | "I saw some great Plastic White ones" (027) | every cable of the PC must have it |
| Hurry | "as soon as possible" | more than two days costs a star; a stated due date missed = the job cannot be handed in any more |

The shop's stars are the average of the last 25 reviews (029, P125). At level 1 you begin with Tim's single star. Good stars open more and better jobs; late in the game many jobs ask for five stars, so a single slip shuts doors, and players save and load before each payment (P125, N196).

## 9. How customers behave

They never enter the shop: there are only names, letters, desktop pictures and reviews.

- **They notice:** missing paste, used parts, wrong cable colour, dust, viruses, lateness, a sum above the budget, a weaker part than before (since 2018-05-31).
- **They do not notice:** the cheapest cooler or drive, missing slot covers, a much better part than ordered, messy cables, and in the base career a changed desktop picture (TV Tropes; in the two add-ons some clients ask for a certain picture as a hidden goal, sections 13 and 14). Leaving a part out that is not asked for is no fault either (Namuwiki, TV Tropes).
- **They come back** with the same PC, changed as you left it. Whoever gave too much is later asked to top it: "Unless the customer asks, never hand over a higher-grade part" (P933, translated from Japanese).
- **They cannot be cheated easily any more.** In spring 2018 you could swap good parts for poor ones, or strip a PC and quit. Since 2018-04-26 quitting costs the value of missing parts, since 2018-05-31 parts must be equal or better. 64 of the 993 positive reviews still name the crook play as fun, 33 negative ones are angry that it went.
- **Story customers** write in chains of three to eight letters over weeks (see `05`). They seldom have hidden wishes, so they are safe five-star jobs (Namuwiki).

## 10. Winning, losing, difficulty

- **Winning:** at levels 6, 10, 15, 20, 25 and 30 Uncle Tim offers shares. With 100 % (87,500 $ in all) the credits run; the game then goes on without end (Namuwiki). With 25 % you may rename the shop.
- **Losing:** there is no game over. Below -3,000 $ the account is frozen and you can only sell or load (Namuwiki, SteamAH). You can also lock yourself out by selling the parts of your own office PC: no PC, no mail, no shop (TV Tropes).
- **Difficulty** comes from arithmetic (score, budget, watts), memory (whose part is this?) and reading. Hands never fail: the mouse only clicks the marked place.
- **It changed often:** budgets were "a bit too generous" in 1.3 and were cut again in 1.4 (Steam news 2019-08-28); benchmark goals were reduced in 1.3. Critics of the trade call it too easy (133 of 995 negative texts), others too strict (53 texts).

## 11. Overclocking in practice

1. Press F2 or Delete while the PC starts; open "CPU OC".
2. Raise the ratio; raise the voltage when it is unstable. Voltage does not change heat or power use, only clock speed does (Namuwiki), so experienced players set the voltage to the safe limit at once.
3. For memory, switch on XMP under "RAM OC", then go higher. Raising the base clock also raises the memory.
4. For graphics cards use GPU Tuner: core voltage, core clock, memory clock.
5. Test with OCCT (30 seconds or endless) or 3DMark. Too high: blue screen; back to the BIOS.

Processor overclocking opens at level 6, graphics at level 13 (Steam news 2018-06-21). A wanted clock counts as reached if a new part has that speed without any overclock (TV Tropes, Namuwiki).

## 12. Trading parts and PCs

- Removed old parts that belong to you can be sold at once for a small part of the price, or used again.
- **PC Bay** offers a few used parts a day (1 to 4), whole used PCs and broken PCs; delivery takes days to weeks. You sell by a five-day auction; prices move daily and the **Market** program shows them as curves (Namuwiki, P232).
- Best business late in the game: used top parts in one PC, overclock it, run 3DMark, sell it. The score sets the price (N112, Namuwiki).
- A case alone can only be sold through the slow auction.

**Money rules as worked out by a player** (Steam guide "Earn Money Faster", updated 2021-10-11; see 12):

| Rule | Value |
|---|---|
| A used part is worth | one third of the new price (the data of 1.15.3 agree: 0.33 to 0.35) |
| A used part fitted into a customer's PC is billed at | 1.25 times that worth |
| A single part on PC Bay | 0.8 to 1.2 times that worth, by the day's market |
| A whole PC on PC Bay | +100 $ once it boots; after a finished 3DMark run its parts count 1.0 times (1,000 points) up to 3.0 times (10,000 points and more), so a strong tested machine fetches the price of new parts |
| Budget | ordinary jobs forgive 10 % over it; story budgets can be ignored unless written as a goal |

So the clever player keeps every part he takes out of a customer's PC (they are free stock), fits new parts to customers, and builds used parts into tested machines for sale.

## 13. Esports Expansion rules

| Subject | Rule | Source |
|---|---|---|
| Frame | Nine weeks from Monday 4 May 2020; Monday to Friday in the workshop, Saturday match day | SteamAH; 061 |
| Order of games | week 1 a card game (1 player), weeks 2 to 3 a shooter (2), weeks 4 to 6 car football (3), weeks 7 to 9 a tactical shooter (4) | SteamAH |
| Tasks | from the manager by mail, from players by chat on the phone, from sponsors (their mouse for every player, for example) | Steam page; SteamAH |
| Money | weekly budget; what is left at the end of the week is lost; overspending lowers the manager's opinion (063) | P684, P704; Wikipedia |
| Reputation | "likes" per person, such as 8 of 12 (071); enough likes bring promotion and offers of the rival teams | Steam page; 071 |
| Match day | carry and set up PCs backstage and at the team stand under a clock of a few minutes (065, 068); then wait; something breaks at half-time (drive, processor, power supply, card) and must be mended before time runs out | SteamAH; Steam news 2020-08-04 |
| Seating | feuding players must not sit side by side | Steam page |
| The match | you never see it: a screen says "Match in progress", then the result (069, 070) | pictures |
| Hidden goals | some clients have extra goals that the task list does not show, such as a certain desktop picture; meeting them pays extra money and experience | TV Tropes |
| Answering | in the phone chat the player answers only with one of seven emoji buttons (a hundred sign, a pair of eyes, a grinning face, a cat, a monkey hiding its eyes, a smiling face, a face with sunglasses); sending 100 is a hidden achievement; whether the chosen emoji changes anything was not found (Steam guides, TV Tropes, patch notes, reviews) | 066; Steam guide 1794584293 |
| Help | since 1.9 the timers can be changed and the hidden goals shown (difficulty settings) | Steam news 2020-10-29 |

PC Gamer tested it and was "perpetually on edge and in fear of messing up" (2020-08-04). Only 55 % of 229 Steam reviews are good.

## 14. IT Expansion rules

| Subject | Rule | Source |
|---|---|---|
| Frame | support worker at Irratech; nearly all jobs are story jobs, plus random tickets | Namuwiki; P684 |
| Tablet | carried in the hand; mail, tickets, calendar and shops can be used anywhere, also at the bench | Steam news 2021-10-28 |
| New tasks | install and remove office programs, clean and defragment a drive, change internet settings, wipe a drive with "Eraser", mend the office printer, visit other rooms and places outside | Namuwiki |
| Printer | switch it off and on; if that fails, hit it (mending 5 printers by hitting them is an achievement); the hitting can be switched off | TV Tropes; Steam news; Steam guide 1794584293 |
| Hidden goals and help | as in Esports, some clients have unlisted goals (a certain desktop picture, for example) for extra money and experience; difficulty settings in the pause menu | TV Tropes; Steam news 2021-10-28 |
| Night shift | hand a job you do not like to a colleague; it is done, but without experience points | Namuwiki; P684 |
| Decoration | program "Dekor": sofas, coffee machine, vending machine, game consoles, posters; looks only | Namuwiki |
| Office | grows with level, the last one has a slide (058) | Namuwiki |
| Selling PCs | put them into a room; a buyer comes every Thursday; price by 3DMark | Namuwiki; P704 |
| Spare parts | Tim sends half-finished PCs; boxes of used parts are offered about every two weeks (with unknown content: **not for ours**) | Namuwiki; VGTimes (achievements) |
| Rating | up to five "Kudos" instead of stars | Steam news 2021-12-14 |
| Known fault | if you gain several levels at once, story jobs can be skipped for good | P684 |

## 15. The first 15 minutes, step by step

Built from VICE, Tom's Hardware, Namuwiki, the pictures 001 to 013 and reviews; the minutes are our estimate (guess).

| Minute | What happens | What is taught |
|---|---|---|
| 0 | Menu with a finished red PC behind the text; Career, New Game (001) | the dream first |
| 1 | You stand in the dim office: level 1, one star, **-15 $**. A window says there is mail and sends you to the PC by the door (002) | one goal, one place |
| 2 | OmegaOS starts. Uncle Tim writes: he is off, the bank is empty, rent and power are due each month, one job is open, and "don't forget the thermal paste" (003) | the frame, the main rule, the joke |
| 3 | First job: remove viruses, already late. It can only be accepted | job mail, goal list |
| 4 | The PC stands in the corridor with a yellow note (010). Pick it up, carry it to the bench | walking and carrying |
| 5 to 6 | Plug in power, monitor, keyboard, mouse and USB stick one after the other; press power; first start-up picture | cable mode, order of things |
| 7 to 9 | Open "Add/Remove Programs", install the virus scanner, restart, scan, remove (008) | software work, waiting |
| 10 | Carry the PC back, collect **100 $** in the mail: from -15 to 85 | the reward, the way out of debt |
| 11 | Switch off light, walk out: day 2 | the day loop |
| 12 to 15 | New mails: DR Waterman's PC, sold by Tim **without paste**. Open the case, take the cooler off, one click of paste, cooler back on, run the whole 3DMark. No pay, because it was the shop's fault | opening, screws, the big rule, benchmark, a joke at your cost |

Then come a drive swap, a memory upgrade, the first fault to find (013) and at about level 2 or 3 the first bought tool.

## 16. How the game teaches itself

1. **A separate lesson** in a black, empty room: every part turns in front of you with up to ten labels (017).
2. **The mail** brings each new kind of task once in a story, without hurry.
3. **Colours** show what can be clicked; "Fits this PC" hides what does not fit (off by default since 2018-10-18 "to help players learn why something doesn't fit").
4. **Status line** "Missing cable(s)", "CPU needs thermal paste" (012), "Ready to boot" (027).
5. **Pop-ups** at the first fault search (013).
6. **Real mistakes with cheap results**: a burnt processor costs play money. PC Gamer: better to learn about frying processors "in a cost-free simulation via friendly menu messages than it is by learning that smell".

**What it fails to teach** (27 of 995 negative texts): how 3DMark points add up, what parts are worth, why a customer gave four stars, where new cases go (N783: ten in-game days lost). Lesson and career are not linked; whoever skips the lesson is lost (N864).

## 17. What creates tension, laughter, satisfaction

| Feeling | Example |
|---|---|
| **Satisfaction** | "that overwhelming relief of everything booting up without a hitch" (P72). The fans start, the purple picture lights the room (036) |
| **Satisfaction** | A grey-brown PC becomes clean and black in twenty seconds of spraying (006) |
| **Satisfaction** | From one star and -15 $ to four stars: "happier than anyone" (P238, translated) |
| **Tension** | Mounting a 9900K at high voltage; it may die for good (P188) |
| **Tension** | 4,110 of 4,178 points, due tomorrow, 997 $ already spent (042) |
| **Tension** | New PC on credit at -882 $: a mistake now means a frozen account (022) |
| **Laughter** | You close the case, put in the last screw, and see the paste in the inventory: "FORGET THERMAL PASTE Flip Table" (P211) |
| **Laughter** | The scam-like prince really pays 4,000 $ (P26) |
| **Laughter** | "forget one cable, turn it on, and suddenly feel like I destroyed NASA" (P955) |
| **Guilt** | A player built a 2,000 $ PC from scrap; the customer wrote that he loves his new computer; the player threw all used parts away (P168) |
| **Boredom** | The same RAM job for the fiftieth time, each screw by hand, 90 seconds of film for the benchmark (N5, N112) |

## 18. Known tricks

- Story customers never mind the price: give them the dearest parts, and get these back when they order an upgrade (Namuwiki).
- Start 3DMark and go home: it is finished in the morning (at the price of power and time).
- Use your own office PC's place as an extra bench for tests (N55).
- Pull the USB stick out as soon as an installation runs and use it on the next PC (Namuwiki).
- Put a customer's parts into a second-hand case of your own and sell the PC (P239).
- Unanswered mails expire without a bad review (P239).
- A Radeon card's voltage setting of +50 % stays when a GeForce is put in (bug, Namuwiki).

## Not for ours

Bank interest on debt (see `03`), the card game in the first esports week (use an invented board-free skill game such as a puzzle race), the mystery sets of parts bought at Tim's bargain store (an unknown box for money is a loot box; show what is inside before the buy), and praise for cheating customers. A clean form of the crook play: *careful* choices between used and new parts with open labels, where honesty is the better business.
