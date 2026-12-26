# Electrician Simulator: how it plays, all rules and systems

How to read the sources: "N246" or "P94" is the number of a player's review in our own sample (N = negative, P = positive). "Post" is a developer's post on Steam with its date. Press reviews are named. Pictures are in `images/`.

## 1. Goal, winning, losing

- **Goal:** take over the father's business and become "the best electrician in the area". In practice: work through the mails until the father writes the last one.
- **Winning a job:** all tasks on the list are struck through, a green door sign and the word "Congratulations" appear, you walk to the door and get the result screen.
- **Losing:** almost impossible. You cannot die, a customer never throws you out, a badly done job only pays less. "In Electrician Simulator, the worst thing that can happen to you is not to execute the order correctly" (post, 30 Aug 2022).
- **The one real way to lose** is not planned as such: run out of money in the first hour (see `03-progression-and-economy.md`). The game has no loan, no sale of goods and no warning, so the player must load an old save or start again.
- **After the end:** all jobs can be repeated from the archive; Endless Mode makes new ones.

## 2. A job from mail to pay

1. **Laptop on the workbench.** Three programs: Mail, Electrify Shop, and later Advertisement Service. The mail shows the customer's photo, letter, tasks, pay, experience and photos of the place (`images/022-first-mail-bathroom.jpg`). An orange corner marks a repair job for the bench.
2. **Accept.** One job runs at a time. Several mails usually wait, and you choose the order.
3. **Shopping.** The button "Suggested items" opens a list with everything the job needs; buy it with one click. You may leave without it (there is even an achievement for that).
4. **Travel.** Walk to the pickup in the garage and click it. No driving, no map; the next picture is the house.
5. **Work.** Follow the task list at the top left. The line at the top of the picture shows where the next thing is and how far.
6. **Leave.** Go to the door. You can also leave early; then the missing tasks pay nothing.
7. **Result.** Every task is listed with its experience and money, the time is shown, two rings give the percentage of experience and money reached (`images/034-result-screen-with-money.jpg`).
8. **Back in the garage.** New mails come in. Goods you did not use stay in your bag.

**Leaving in the middle is dangerous.** When you go back to the garage before the end, everything you built is gone, material included (N246, N588, N344 and others). **Buying on the spot works only where the house has a computer:** "If the house has a PC then you can even order them on-site." (Gamecell). A laptop sign stands on the compass line in a customer's house, as it does at home (`images/029-vampire-house-coffin-bed.jpg`, `images/012-own-home-placing-a-lamp.jpg`), and one player could not buy more cable because there was no laptop (N533, translated). In a house without one nothing can be bought on the spot, and about 16 players complain that they lost their work (09-11). Repairs on the bench keep their state and can wait.

## 3. The two kinds of work

| | House job | Bench repair |
|---|---|---|
| Place | Customer's home, pub, building site, office | Green cutting mat in your garage |
| Question | How do I bring power to all these things? | Which parts are broken? |
| Tools | Screwdriver, voltage pen, cable detector, torch | Own screwdriver, tweezers, multimeter, soldering iron, rust spray |
| Material | Bought before you go | Bought part by part while you repair |
| Pay | High: 120 to 900 dollars in the jobs seen | Low: 50 to 137 dollars, often less than the parts cost |
| Mistakes | Shock, wasted cable | Replacing a whole board although one small part was broken |
| Pressure | A clock runs; a time bonus for speed is unproven (section 9) | None |

## 4. The rules of electricity in this game

The studio says it openly: "We simplified the game to be enjoyable for as many players as possible" (answer to a player, June 2023). The whole model fits in one table.

| Rule in the game | In real life | Effect on play |
|---|---|---|
| Power runs from the fuse box along a chain: box, switch, lamp, next lamp, next socket | Lines branch in junction boxes | Easy to understand; no branching puzzles |
| Each box has one way in and one way out; no junction box, no splitting (N345, N429) | Junction boxes are the heart of an installation | Professionals miss them most |
| One cable stands for all wires in it | Several wires per cable | You never think about the number of wires |
| Socket: three wires, brown or red = live, blue = neutral, green-yellow = earth, each to its fixed place. Live and neutral may be swapped since patch 1.2 | Same, mostly | The only wiring to learn; right after three tries |
| Switch: one wire from the power (lightning sign), one to the lamp (bulb sign). A double switch has two bulb signs | Same | Icons make it foolproof |
| A lamp has one switch; only the add-on's smart system lets a house have two places that switch one lamp (P943) | Very common in halls and stairs | Asked for by several electricians (N239, N300, P48, P72) |
| Any number of lamps hang on one breaker; nobody counts load (N120) | 16 A is the limit | No planning needed |
| No short circuit. A wrong wire gives a message, not a bang (P613, P664) | Breaker trips | No danger, so no care |
| Lamps and breakers need only a cable, no wires are joined by hand: "lights and RCD's/MCB's (Breakers/Fuses) magically wire themselves, you only need to run a cable to it/from it" (N253). The socket job has the task "Connect the wires inside the electrical box" (`images/036-ghost-places-for-computers.jpg`); the lamp job only places, connects and switches on (`images/043-bedroom-with-snow-indoors.jpg`) | A lamp has terminals too | Hand wiring is for sockets and switches only; a lamp is done as soon as the cable reaches it |
| Fuse box: one main switch, which the game calls a "Residual current circuit breaker (3-phase)" (`images/017-training-fuse-box.jpg`), and simple 16 A breakers, all marked B16 (P943). You can add breakers and write names on them (N257, N300, Gamecell) | Many kinds | Naming is loved, but has no use |
| Working on live wires gives a shock without damage; even the earth wire shocks (N224) | Deadly; the earth wire is normally dead | A joke, see section 9 |
| One job has a house without a fuse box: only the upper wire may be loosened, the lower one shocks (N863) | A supply always has a main switch | Nobody is told; one beginner felt cheated |
| Before you can take a broken socket out, the wall cable has to come off it first (N76, N120) | Not so | An extra step that nobody understands at first |
| Wires may cross a room in the air (N58, N129, N144) | Unthinkable | Fast players make spider webs; tidy players get nothing for it |

What works very well: it is a true simulation in the sense that the current is really calculated. "We don't just pretend that our electricity system works. It really works" (post, 3 May 2022). If one lamp in the chain is not connected, everything after it stays dark, and the detector view shows exactly where the blue dashes stop.

## 5. The close-up view, the basic action of the game

Hold the button on a socket, switch or lamp: a small ring opens with up to four choices, one of them is the close-up ("Advanced mode", also called "inspection mode"). The picture goes dark for a moment, then you see the part from close by; parts float in front of the wall like an exploded drawing (`images/016-training-double-switch-opened.jpg`).

**A switch or socket, step by step**

1. Switch off the breaker or the main switch at the fuse box.
2. Close-up view. Pull off the cover, then the frame.
3. Screwdriver in hand (it must be chosen by hand): click each screw. It turns by itself, about 3 seconds each with the first screwdriver, 1 second with the best one (GameGrin). The screw flies away.
4. The black block comes out. Click a wire, click its place, click the small screw that holds it. Two wires at a switch, three at a socket; double ones have two sets of places.
5. Block back in, screws in, frame, cover.
6. Power on. Test with the voltage pen or by plugging something in.

It is enough that the lamp lights: glass covers and screws need not go back (P942).

**A bulb:** close-up view, glass cover off, unscrew the old bulb, choose the new one, click the socket, leave the view. Bulbs have real names: E14 (small thread), E27 (normal thread), G13 (tube), white, coloured, UV and smart ones.

**A lamp:** there are no wires to join. Place the see-through copy where it belongs (section 7), run a cable to it from its switch (section 6), put in the bulb (see above) and switch on (N253).

**A fuse box:** open the door, take the front frame off, click a breaker onto the rail, run the cable to it (it wires itself, N253), name it.

## 6. Laying cables

- Take the cable coil in the hand, click the start point, click the end point. Between the two the cable is a straight line; at a corner you click and start the next piece.
- **One piece of cable is used up for each straight stretch, from 0 to about 3 metres, no matter how short it is** (N429, N618, N694). Tidy work with many corners costs more than a line across the room. This is a hidden punishment for tidy players.
- The suggested list only covers the shortest way. Players who lay cables nicely run out and, in a house without a computer, cannot buy more and lose the job (N246, N344, N588; section 2).
- **Signs around each box.** With the cable in the hand, small signs stand round every switch, socket and lamp: lightning = power (comes in, or goes on to the next box), bulb = the way to the lamp. Grey means used, yellow with an arrow means free (`images/013-own-home-fuse-box.jpg`). So a switch has one way in, one way on, and one way for each lamp.
- A place where the cable cannot go is shown in red. A key makes the cable go at right angles ("Place cables at a right angle", key R on PC).
- The detector view makes all cables visible as black lines; blue dashes run in the direction of the current. It can be switched on at any time from the tool wheel, and most people leave it on.
- Extension cords and power strips can be plugged into each other without end. One job needs 10 to 20 of them in a row.

## 7. Placing things

Lamps, boxes, sockets, switches, televisions, fans, radios and computers are placed as see-through copies (`images/012-own-home-placing-a-lamp.jpg`). In story jobs the right places are shown as white ghosts or grey discs with four arrows; in your own home you choose freely. A line-up mode with a grid helps to hang things straight (A-to-J). A placed thing can be moved again.

## 8. Searching the house

Many jobs hide something: bulbs, a UV bulb, a key, coloured bulbs, Christmas decorations. They lie in drawers, on shelves and on top of the fuse box, some the size of a coin. In "New old house" the cellar door shuts behind you and the key lies on a shelf. The studio said this was "intended to add a bit of humor to our production" (answer to N266, Nov 2023). For players it is one of the biggest annoyances (see 09, point 6). Of the first 30 player guides on Steam about 10 only tell where a key or a bulb lies (Steam guides, 2026-12-25).

Some searching is a bonus instead: a hand console in a drawer, a wardrobe that moves, a radio you can carry out of a thief's house.

## 9. Shocks, mistakes and points

- Touching a wire with the power on: a fizzing sound, the picture turns white and pink with double edges, the controller shakes, the tip "Turn off the fuse!" appears (`images/084-electric-shock-flash.jpg`). You stay unhurt and go on at once. Whether it costs anything is not clear: TV Tropes says it takes points off the job, the Knoef trophy guide says it has no consequence. There are achievements for the first shock and for ten shocks in one job.
- A wrong wire: the screw does not hold or a short message appears.
- Mails never expire and the pay cannot be bargained (N648).
- A forgotten task: less money and experience, no angry mail.
- **Time:** a clock runs in every house job, and the archive keeps your best time. One player writes of "The time bonus" that made him rush (N140). No other review or saved page names one, and the result screen of a job done in 01:02 pays exactly its three task rows, with no bonus line (`images/034-result-screen-with-money.jpg`): **unproven**. Players who want peace are stressed by the clock all the same (N240, N140).
- The most dangerous place for beginners is the shop, not the socket.

## 10. The repair bench

**The frame** is always the same: green mat, blue crate left for the parts, yellow box right for the screws, five tool places below, progress bars for "Assembly" and "Disassembly" at the top left, the button "Test device" at the top (`images/059-red-gamepad-opened.jpg`).

**A repair, step by step**

1. Accept the mail; the device lies on the mat at once.
2. "Test device" shows that it does not work.
3. Take it apart: screws with the screwdriver, plugs by hand, wires with the soldering iron, chips with the tweezers. Rusty screws and parts need spray first.
4. Look at each part. A click says "good" or "broken". Parts on a circuit board are measured with the multimeter: again only "good" or "broken", no number. Until then the list says "unknown" (`images/069-drone-unknown-parts.jpg`).
5. Replace what is broken: click it in the parts list and pay. Often you can choose between a new board (expensive, quick) and one new small part (cheap, slow).
6. Small parts: turn the board, melt every solder point one by one, take the part out, put the new one in, solder every point again. Outlines show good parts green, broken ones red (`images/068-soldering-side-outlines.jpg`). A chip in the toy robot has 24 points (N524).
7. Change to assembly and put everything back. The "Tip" button outlines the next part.
8. Test: lights, movement, sound; "Status: good". Send it back.

**Rules that surprise players**

- The device only works for a test when it is complete, with every screw and cover (N224, N259).
- One device often has five or six broken parts at once (P770).
- Damage is not visible. A broken part looks new, so you take everything apart every time (N205, N351, N520, N678).
- The customer's words ("cannot rewind", "blank screen") do not lead to the fault (N265, N446).
- The game lets you unsolder only parts that are broken (N838).
- Tool wear: the soldering iron loses about 1% per two solder points (N594), the spray a little per screw; at 0% you buy a new one.
- Bench screwdriver and house screwdriver are two different things and are bought separately (N253).

## 11. Customers and characters

No person is ever visible. A customer is a photo, a letter and a house. Nobody reacts to your work, comes home or calls; only the next mail shows that they remember (see `05-story-and-characters.md`).

## 12. Time, day, weather, seasons

- **The light follows the clock of your computer or console.** Who plays in the evening stands in a dark garage and works in dark houses (P282, P377, P942). The clock at the top right shows the real time in the garage and at home (P282, `images/098-own-home-as-light-playground.jpg`) and the time spent during a job. One player has to choose daytime to play (N565); another, playing at night, could see nothing (N467). Some jobs are always at night.
- In December the garage has a tree and presents, snow falls in all jobs, and special decorations are in the shop; The season looks came with the updates: pumpkins and candles for Halloween (Steam post, 26 October 2022), for the football update a garage turf with a ball you can kick (17 November 2022), hearts for Valentine's Day (14 February 2023). Of the football update the developer wrote: "The mission, store items, and repair table tasks stay with us permanently and are not a time-limited event." (post, 17 November 2022). Whether the garage looks come back by the calendar was not found.
- No rain, no wind, no other weather was found.

## 13. Your own home

One large room behind the garage, with a kitchen corner and a small blue side room; no bedroom. At the start it has no light at all (P364, P804). You may hang lamps, sockets, switches, televisions, fans, radios and alarm clocks, as many as you like. No walls, paint or furniture. Good for playing around: one player built an alarm system with the add-on, a window that makes the light blink red and a siren sound (P417).

## 14. Endless Mode (free since April 2023)

- Opens when all four certificates are done, as a third program on the laptop: "Advertisement Service" (post, 14 April 2023).
- Houses are put together from rooms "like Lego", with changing furniture; devices for the bench break in random places (posts, 28 Feb and 10 March 2023).
- Jobs get bigger and harder with time. Some have extra rules, for example a longest length for a single cable or a time limit (post, 17 March 2023).
- Each job gives points for the "Unlock Pass", a free ladder of rewards without a time limit: skins such as a golden car, golden workbench, golden screwdriver and golden garage (N448, P540), bigger houses and better pay (N694). Level 10 can be reached with seven repairs of the same drone (N618).
- Weakness: random faults are too many; one player found nine out of ten parts broken, even the outer shell (N658).
- Not part of Endless Mode: the **Playground**, an empty house where you build with the electrical goods only (N658, translated); it probably comes with the add-on (guess, see `02-content.md`, section 1).

## 15. The add-on "Smart Devices"

New rule: things can be linked without cable. You switch on "node placing mode"; every smart thing gets a point. Draw a link from a motion detector to a lamp, choose the direction, set how long it stays on and how far the detector sees. "Logic modifiers" (and, or, not and the like) can stand between two points (post, 12 May 2023). With an XOR modifier two places work the same lamps, the hardest idea of the add-on's last job (player guide; P404). Links show as light blue flying sparks (`images/087-smart-chandelier-outlined.jpg`). Several of the new tasks bring back customers you already know (P804). For some players this was the first thing to think about (P952), for others "programming nodes is just greek to me" (N386).

## 16. Things and physics

Boxes, loose covers, balls and some small goods can be picked up, carried and dropped; heavy cabinets can be pushed in a few places. Cables on extension cords hang with real weight. Doors and drawers open only in part of the furniture (Gamecell). Loose screws fall on the floor. Things you delete from your bag are gone; you cannot put them on a shelf or sell them (N337).

## 17. Difficulty and players

One difficulty for all, no setting. Help cannot be made stronger, only the tips can be switched off (patch 1.2). The hardest things are not electrical: small targets, hidden keys and unclear task texts. One player only; no shared play, no rankings.

The first big step comes early. Right after the cable lesson comes a job with 16 switches and sockets and 100 metres of cable (which job that was is not said; on the building site another player counts about 40, P402); more could not be bought there (no computer in that house, guess), and whoever drives home starts the job again, although experience and money are paid (N81). One player puts even the hardest jobs at 15 to 20 minutes (P804), but single jobs of 27 to 44 minutes are on record (`03-progression-and-economy.md`, section 7); one player needed almost 30 minutes for the last lesson (N275).

## 18. The first 15 minutes, step by step

The steps come from pictures and reviews; **the minutes are a guess**. The only measured time is 13:34 for the first lesson alone, one run on a Switch result screen (`images/020-certificate-1-result.jpg`), so a new player may well need longer than 15 minutes.

| Minute (guess) | What happens |
|---|---|
| 0 | Warning: everything here is for entertainment only, don't try it at home. Main menu over the garage |
| 0-1 | New game: choose a round logo, type the name of your firm |
| 1-3 | You stand in the garage with 200 dollars and reputation 1. First list: "Unpack the junk from your car": carry six boxes from the pickup |
| 3-4 | "Find VR goggles", then "Go to your laptop", then "Accept job". A mail from the "Electrical School" waits |
| 4-15 | Put on the goggles: a white training room with a green floor. Certificate 1, "Lights": collect two things, switch off the main fuse, change a bulb, repair a single switch, then a double switch, switch on four lamps. Short films explain each step. One reviewer needed 13:34 |
| 15 | Result screen with a paper certificate in the name of your firm, +140 experience, reputation 2. Now the first real mails: the dark bathroom of an old man (120 dollars) and a dead gamepad for the bench |

The first customer job, "Darkness in the bathroom", costs nothing: a first screwdriver for house work lies on your own bench and the bulb lies in a drawer in the house (P416, What's It Like). Few find that out, because the game warns that a "suggested item" is missing, and some buy a second screwdriver for 50 dollars (N253, P190). If a player takes the bench jobs first and buys all tools, the money is gone: the five bench tools cost 30 + 40 + 20 + 90 + 25 = 205 dollars, and you start with 200 (`images/005-workbench-tutorial-window.jpg`).

## 19. How the game teaches itself

- Four lessons in a training room without risk, spread over the first hours; each opens new jobs.
- Short looping films with one or two sentences and yellow key words. They can be missed: one reviewer did not notice that they were films (A-to-J).
- Outlines and yellow names on everything you look at; icons for lamp and power on every switch.
- A "Tip" button on the bench that outlines the next part.
- What is not taught: that a certain button changes to wiring mode (What's It Like needed 15 minutes for that), what the add-on nodes do, and that leaving means losing. A text once read cannot be opened again (N503, N565), only the book sign in the tool wheel shows the films.

## 20. What creates tension, laughter and satisfaction

- **Tension:** dark houses with a small torch circle, in which many expect a monster that never comes (GameGrin, A-to-J); the cellar door that locks behind you; the question whether the last piece of cable is enough.
- **Laughter:** coffins instead of beds; 10 to 20 power strips so that a snowman gets into the fridge; your own forgotten breaker: "I didn't die after getting electrocuted for 50 times in a row, this game is so unrealistic" (P593); a polite mail that lists "Electrician's sticky hands" as the problem after you took a console from a drawer (`images/081-mail-with-season-icons.jpg`).
- **Satisfaction:** the main switch goes up and a dark house lights up; blue dashes run through your own cables; a click for each screw; a clean device that suddenly glows and hums.

## Not found

Whether there is a time bonus at all (only N140), exact range of a cable piece in metres, list of all rules used in Endless Mode, price list of the better screwdrivers. Looked at: Steam news, about 90 web pages, 1,869 reviews and two of the 34 player guides on Steam.
