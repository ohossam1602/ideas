# Two Point Hospital: gameplay

Short names of sources: LG = Ludo guide, GP = gamepressure, NS = Nerds & Scoundrels, TG = TheGamer, TVT = TV Tropes, N/P + number = a Steam review (negative/positive), "picture" = read off a screenshot. All pages were read on 2026-12-25; addresses are in `12-sources.md`.

## 1. What the player does

You never steer a person. You build, hire, set rules and answer events; the people act by themselves. PC Gamer puts it like this: "Identifying these problem areas and then trying to fix them makes up the bulk of the game."

| Verb | What you decide |
|---|---|
| Build rooms | kind, size, shape, door, place; then which machine and which extras |
| Place items | corridor benches, machines, radiators, bins, plants, posters |
| Hire and fire | who, at which wage; one card per person with skills and three traits |
| Train and promote | which skill fills the next free slot, who teaches, how much more pay |
| Assign | ticks in a table: who may work in which room |
| Upgrade and repair | send a janitor to a machine |
| Research and market | which project, which campaign |
| Set prices and policies | price per room and illness, how sure a diagnosis must be |
| Answer letters | take or refuse emergencies, staff wishes, guest visits |
| Buy land | the next building plot, when the first is full |
| Act by hand (rare) | shoot Monobeasts with the cursor, vaccinate during an epidemic, move one patient to the front of a queue, send patients home |

## 2. Goals, winning and losing

- Each hospital has **three stars**. A star is a list of 2 to 5 goals shown top right with bars, for example "Cure 100 Patients", "Cure Rate of 70%" and "Hospital Value of $1,000,000" (Tumble, second star, picture 016). All goals must be true at the same moment; some (cure rate, morale) can fall again.
- **One star is enough** to open the next town. Stars two and three give money, Kudosh and items.
- Before the first star there are small "licence" goals that open one new rule at a time, such as the card "Training Licence" with "Get Hospital Level to 4", "Hire 7 Staff" and "Get Staff Morale to 55%" (picture 010).
- The game counts the **cure rate over the last 20 patients** treated (picture 016 shows 14 of 20 as 70%).
- **Losing hardly exists.** With money below zero you can't build or hire, but the hospital runs on and income goes on coming. A bankrupt player starts the hospital again (TG). No goal has an end date in the base campaign. Players: "by design, you quite literally cannot fail" (N160).
- There is no general end. After one star in the last hospital a letter congratulates you and the credits run (P843).

## 3. The patient's journey (the heart of the game)

1. **Arrival.** Patients come on foot, by underground or bus and walk to a reception desk. An assistant checks them in. More reputation and a higher hospital level bring more of them.
2. **GP's Office.** A doctor adds a share of "diagnosis certainty". It depends on the doctor's skill, the illness and items in the room.
3. **Test rooms.** If the certainty is too low, the GP sends the patient to one of nine kinds of test room. Each illness has test rooms that suit it better (LG).
4. **Back to a GP** after every test, until the wanted certainty is reached. This loop makes the GP's Offices the bottleneck of every hospital (named by about 100 negative reviews, see 09).
5. **Treatment** in the one room that fits the illness.
6. **Result:** cured (a heart over the head, happy exit, full pay), not cured (leaves ill) or dead. In one late hospital the statistics page read: 814 visitors, 426 treatments, 345 cures, 51 without effect, 30 deaths by treatment, 272 deaths in all, 1 left in rage, 25 sent home (picture 086).

What may go wrong on the way:

| Reason | What the patient does |
|---|---|
| Health at zero (waited or walked too long) | dies on the spot; may become a ghost |
| Happiness at zero | storms out ("rage quit"), costs reputation |
| Price too high for the mood | refuses to pay and leaves |
| No test room left that helps | a letter asks: treat with low certainty, build another kind of room, or send home |
| Cure room missing | waits; the list "People waiting for a new room" grows |

**Fast track.** A rule on the hidden Policy page: when the certainty reaches the threshold, the patient goes from the test room straight to treatment and skips the last GP visit. It is off at the start (LG). Players count it among the two most important updates (P442).

**Rooms with two uses.** Ward, Psychiatry and DNA Lab both test and treat; since version 1.08 a switch decides which (Steam news).

## 4. The chance of a cure

The patient panel shows one percentage and its four causes as bars (picture 039):

| Cause | How the player changes it |
|---|---|
| Illness difficulty | not at all; from 0% (Grout) over 10% (Clamp) and 20% (Lightheadedness, Bed Face) to 50% (Monobrow) and at most 80% (TG) |
| Diagnosis certainty | better GPs, more tests, higher threshold |
| Staff skill | Treatment I to V, room skills, trait, items such as the Medicine Cabinet (+1%) |
| Upgrades | machine level II and III: +25% and +50% treatment power (TG) |

The last roll is chance. Press and players dislike that a patient with 75% or 90% may still die without a cause that can be seen (God is a Geek, Newsweek).

## 5. Queues and walking

- Every patient chooses one room and waits for that room. When a new room of the same kind opens, those already waiting don't change over (N262).
- A waiting patient may leave for a snack, a drink, the toilet or a magazine and keeps the place. In 2018 the room stood idle meanwhile, which caused the angriest reviews (N13, N38); later updates changed the queue order (N97).
- One room has one door, and people pass it one at a time; so a ward with ten beds can still have a queue outside (N25, N46).
- Staff who finish or rest go to any room that needs them, not back to "their" room, unless the assignment table forbids it. They walk slowly, tire while looking for work, and arrive "in the wrong room" (N865).
- Long walks cost patients health. Good layouts therefore keep GPs at the entrance, test rooms beside them (one test room per GP's Office), treatment further off, corridors at least two squares wide, and 5 to 6 free squares before each reception desk for ten waiting people (LG).
- There is no triage: the dying wait in line like everybody else. The player may push one single patient to the front by hand (PC Gamer tips).

## 6. Building rules

- Everything lies on a **square grid**. You drag a rectangle; more squares can be added or taken away, so L-shapes are possible.
- Each room has a smallest size and required pieces (all listed in 02). Ticks at the top show what is missing; green means finish, red means cancel (pictures 007, 009).
- An item shows its **footprint**: the squares it covers and the squares people need beside it (picture 008). Holding Ctrl switches the snapping off (PCGamingWiki).
- Finished rooms stand **at once**, no building time. A new plot needs about 16 days, roughly two minutes, until it can be used (LG, TVT).
- Rooms can be copied, moved as a whole, edited and sold; since July 2020 saved templates work in every hospital.
- Fixed by the level: the ground plan of the buildings, one floor only, outer doors. One door per room, no room inside a room.
- The only physics is people finding their way: they knock, open doors, bump into crowds, slip on puddles. There is no gravity, power or water to plan, except in some add-ons (section 14).

## 7. Needs

| Need | Patients | Staff | What helps | Side effect |
|---|---|---|---|---|
| Hunger | yes | yes | snack machines, sweets, Cafe | machines run empty, a janitor fills them; litter |
| Thirst | yes | yes | drinks machines, fountain, coffee, Cafe | more visits to the toilet |
| Toilet | yes | yes | Toilets room; can be limited by sex or to staff | cabins clog and lower hygiene; without toilets people use the floor |
| Hygiene | yes | yes | sinks, hand sanitisers, clean floor | sanitisers need refilling |
| Boredom | yes | no | magazine racks, bookcases, arcade machines | people leave the queue for it |
| Temperature | yes | yes | three sizes of radiators, two coolers | too much is as bad as too little; tedious to place |
| Attractive surroundings | yes | yes | plants, posters, prizes, clean corridors | plants need water |
| Health | yes | no | speed, short ways | falls all the time |
| Energy | no | yes | Staff Room, coffee | they leave the room for a break |
| Pay | no | yes | slider at promotion | wages eat the income |

**Three values for beauty** are easy to mix up: *attractiveness* (corridors and rooms, seen as green floor in the overlay, picture 025), *room prestige* (level 1 to 5 from room size and the sum of all items; levels 3, 4 and 5 give +10%, +20%, +30% happiness, LG) and *hospital value* (cash + profit factor + things owned - loans). Prestige only counts objects, so fifty copies of the cheapest award work as well as a beautiful room (picture 026).

## 8. Staff

| Job | Works in | Look |
|---|---|---|
| Doctor | GP, psychiatry, surgery, research, most machine rooms | white coat |
| Nurse | pharmacy, wards, injection, many test rooms | blue scrubs |
| Assistant | reception, cafe, kiosks, marketing | light vest |
| Janitor | litter, plants, clogged toilets, refilling, repair, upgrades, ghosts, fires | brown coat |

- **Hiring:** the list holds three candidates per job, a fourth opens at hospital level 5 (picture 006); new faces come with time. The card shows stars (level 1 to 5), five skill slots, wage, a hiring fee and an "Employment Reference" with three traits. Example: a janitor for $10,571 a year costs a fee of $1,322.
- **Level:** work gives experience. When the circle is full, the person first needs a free skill slot filled by training, then asks for promotion. One step gives +1 slot, +10% walking speed, +10% diagnosis, +10% treatment, and a wish for more pay (Student Doctor to Junior Doctor: $17,053 to $20,000; picture 092).
- **Training** happens in a classroom: a teacher from your own staff is free but must have the skill; a guest costs $10,000 plus $5,000 to $25,000 per pupil and teaches faster (LG). Everybody in the class is missing at work. A course needs 240 to 480 "training units"; one unit is one second at normal speed (TG). Skills can never be unlearned.
- **Traits** are fixed: some useful, some harmful, some only funny ("had lunch with a yeti"). List in 02.
- **Mood:** morale is the average happiness. At zero happiness a person threatens to leave: raise the mood to 20% within 90 days, or lose them (picture 017 and star panel).
- **Breaks:** they go on their own when energy falls below the line set on the Policy page.
- **Staff react to each other** in passing: looks, gestures, a dance, an argument. Traits such as Funny or Argumentative change the mood of people nearby.

## 9. Hospital level and reputation

- **Level 1 to 30**, purple bar. It grows with rooms, land, staff and their skill (GP, TG). A higher level brings more patients, better applicants and some Kudosh.
- **Reputation**, blue bar, is made of five parts: Medical (success with each illness), Patients (opinions), Prices, Staff, Publicity (picture 086).
- **The snowball:** around level 10 to 12 patients come faster than most players can build (LG). More rooms raise the level, which brings still more patients: "Building extra rooms just attracts more patients rather than reducing queues" (N86). Closing the reception or selling a desk is the brake.

## 10. Machines

Every use wears a machine. A janitor repairs it; players found that he only starts at about half condition (N200). At 15% it burns, at 0% it is a wreck (TVT), and an explosion hurts people. A fire extinguisher works once and is gone. Upgrades must be researched first, then a janitor with the skill Mechanics builds them in for $10,000 (level II) and $20,000 (level III); the room is closed meanwhile (TG, GP).

## 11. Events

| Event | Rule | Reward or damage |
|---|---|---|
| Emergency | letter with Yes/No: a group with one illness arrives by helicopter or bus, for example 7 patients with Shock Horror in 90 days; at least half must be cured (GP) | 10 reputation, 10 Kudosh, $10,000 in that example (picture 094); failure costs reputation |
| Epidemic | some patients carry one of only two diseases; nothing marks them, you must know them by their walk (Pudding Blood: shuffling like a mummy, Cross Bones: much too fast) and click to vaccinate; the number of doses is limited | reward for each dose left; a big loss of reputation |
| Important visitor | walks through the rooms with a crown over the head; can't be refused (NS) | reputation, money, Kudosh (table in 02) |
| Staff challenge | a worker asks for something: cure 10 in 90 days, no death in 90 days, train people | 10 Kudosh, +20% happiness |
| Threat to resign | see section 8 | loss of the person |
| Disaster | earthquake, lightning, lava bombs, frogs from the sky, tornado, hurricane, time storm, depending on the region | machines break, rubble, fire; players find them more a cleaning job than a danger |
| Sabotage by rivals | a visitor clogs toilets and litters, a hypnotist makes people dance and leave | mood and money |
| Year-end awards | 8 of 12 prizes per hospital, a ceremony that can't be switched off (N611) | for each prize $5,000 and 5 Kudosh (TG); a player saw a choice of $5,000, 3 Kudosh or 5 reputation (P817) |

Emergency and epidemic run beside daily work, so three or four counters may stand under each other (picture 016).

## 12. Ghosts, Monobeasts and other pests

- **Ghosts:** some of the dead haunt the corridors, frighten everybody and make them unhappy until a janitor with the skill Ghost Capture sucks them up (picture 063).
- **Monobeasts:** a cured Monobrow patient may sneeze off the hairy eyebrow, which then crawls like a caterpillar, hides under benches and dirties the floor. The cursor becomes a crosshair; one click shoots it, a janitor cleans the spot (picture 065). Hard to hit in a crowd (N403).
- **Clown patients and others vomit**; janitors may slip in the puddle (this was a bug that the studio kept, TheSixthAxis 2018).
- **Aliens** (Close Encounters only): spies in human disguise jump queues, block test rooms and must be found by their odd behaviour and sounds, then thrown out.

## 13. Research, marketing, money rules

- **Research** (from Mitton): doctors with the skill turn time into research points. A project costs $1,000 and up to several thousand points. It opens rooms (Pest Control, DNA Lab, ...), machine upgrades and items, for all hospitals at once. Projects without end give $20,000 or 20 Kudosh.
- **Marketing** (from Flemington): assistants with the skill run campaigns of about 3 months in three sizes: general reputation, one illness (brings patients who have it), or job applicants (NS). Reputation moves only at the end (GP).
- **Prices** can be raised or lowered per room and illness up to +100%; a face shows how people take it (picture 088). If mood and reputation are high, patients accept very high prices, and money is then no longer a problem (P967).
- **Loans** exist in three sizes with interest: not for ours, see 03.

## 14. Hospitals that bend the rules

This is what press and players call the best of the game. Details per level are in 02.

| Hospital | Changed rule | Verdict |
|---|---|---|
| Mitton University | only beginners without skills apply; money for every finished training | a favourite |
| Duckworth-upon-Bilge | public hospital: no fees at all, money only for the minister's small tasks | "most interesting" for some, luck for others |
| Underlook Hotel (Bigfoot) | a hotel pays by cure rate, not the patients | liked |
| Overgrowth (Pebberley) | open air, 32 plots, each opened by its own small task | "oddly liberating" (God is a Geek) |
| Topless Mountain, Camouflage Falls, Mudbury Festival, R.E.M.I.X. Hogsport | patients come in waves, with a needed cure rate per wave and time to build in between | "horde mode for hospitals" (Jump Dash Roll) |
| Wanderoff, Old Newpoint, Windsock (Off the Grid) | funding by a wellness index; growing food and collecting rain; power stations and an eco score | mixed |
| Plywood Studios (Culture Shock) | the producers of a TV drama ask for deaths or for an actor as surgeon | liked for the joke |
| Clockwise (A Stitch in Time) | patients from other ages come through holes in the floor and must be sent home by a portal | "extra step" without a decision (GameWatcher) |
| Ailing, Betts Shore, Pointy Pass (Speedy Recovery) | ambulances fetch patients from a map, in a race with rival hospitals | new idea, but thin |

## 15. Time and pace

One day lasts about 7 seconds at normal speed (TVT); there are pause and three speeds, and everything can be built in the pause. A patient often stays more than 100 "days". The first star takes 30 to 40 minutes (PCWorld), the third often several hours, a good part of it waiting for counters. Real time and calendar don't fit each other, which the game treats as a joke.

## 16. Difficulty

- No difficulty setting; players ask for one, and a popular mod adds easy, normal and hard (TG).
- The curve is upside down inside each hospital: hard in the first ten minutes (little money, no staff), hard again at the snowball, then easy for hours (N434, N559, TVT).
- New hospitals become harder through weather, poor applicants, epidemics and higher goal numbers, not through new thinking: maps "don't get harder, only more annoying" (N986, translated).

## 17. Online

No player ever meets another. Friends on the same service compare values, send timed challenges (who cures most patients of one kind) and work together on a tree of projects, the Superbug Initiative; its group tasks once needed four players and locked the rewards for people without friends (N197). Since February 2025 Steam and Epic players share these lists.

## 18. Modes

| Mode | Rule |
|---|---|
| Career | 15 hospitals on one map, add-ons are further groups |
| Sandbox | since 29 Oct 2018, opens after one star in Flottering; all hospitals, chosen start money and Kudosh, everything unlocked or not, epidemics and other events on or off |
| R.E.M.I.X. (PC) | six old hospitals with one hard new aim each: ten waves; challenges that open plots; profit from training; blue stars |
| Halloween and Christmas | the look, music and some items change for some weeks; at first players couldn't switch it off (N358) |

## 19. The first 15 minutes, step by step (Hogsport)

1. A short film advertises "your" hospital like a television spot (TVT). Then the harbour town appears; the adviser, an old man in a suit, talks you through the start in text bubbles.
2. You get one empty building with an automatic sliding door and $200,000 (LG). Place a **reception desk** near the door.
3. Open the Hire screen for the first time: choose an **assistant** out of three.
4. Build a **GP's Office**: drag 3x3, door, desk, filing cabinet, perhaps a window, plant, fire extinguisher; hire a doctor. Press the green play button. The first patients come up from the underground.
5. The first person is checked in and has nothing to sit on: time for **benches**, a bin, a drinks machine.
6. The GP finds "Grout". A letter shows picture, joke and the room needed: build the **Pharmacy** and hire a nurse. The first cure, the first $6,000, a heart over the head.
7. Letters bring **Toilets**, **General Diagnosis** and a janitor. Goal card: "Diagnose a patient".
8. The **Ward** for Bed Face, then a **Staff Room**, because people begin to yawn.
9. Goal card "Unlock De-lux Clinic" with "Earn $15,000" and "Get Hospital Level to 4" (picture 005, $128,361 left).
10. The **De-Lux Clinic** ($21,000) opens for the patients with light bulbs as heads. Cure three of them: first star, a rude and friendly letter from the health minister, money and Kudosh, and the camera flies over the map to Lower Bullocks.

Order after the developers' blog of 20 March 2018, the Ludo page and pictures 005, 007, 012; the exact order of steps 7 and 8 is a guess.

## 20. How it teaches

- One new rule per hospital: psychiatry and emergencies, training, broken bones and cold, research, marketing, surgery, no fees, epidemics. The first real decision about training comes only in the third hospital.
- New things are locked until a small goal is met; so the menu never shows more than the player can use.
- Letters with one picture and a few sentences instead of long texts; the adviser repeats tips in a bubble; locked entries say what opens them ("Increase Hospital Level to 5 to unlock").
- Weak points: strong tools are never taught (Policy page, job table, fast track, guest trainers): "The campaign focuses heavily on construction and never spends any time on the management tools available to you" (N268). Many feel that "the tutorial" lasts 10 hours (N695).

## 21. Where the feelings come from

| Feeling | Example |
|---|---|
| Laughter | A pan is pulled off a head by a huge magnet; the announcer asks patients not to die in the corridors while one does. A patient with Mechanical Metropolism stops to dance the robot "on 4% health on the way to the treatment room" (P698). |
| Tension | A queue at the GP grows from 6 to 11, a machine smokes, the only janitor with the right skill is on his break, and an inspector stands at the door. |
| Satisfaction | You open two GP's Offices and switch on fast track, and in a minute the red numbers are gone. "From being busy in chaos to being busy in chaos efficiently" (P540, translated). |
| Pride | The bird's-eye view of a full, tidy building; the third star; a student who became a consultant. |
| Curiosity | Which illness comes next, and what does its machine do? This pull ends once all machines are known, for many players after 10 to 30 hours (see 09). |
