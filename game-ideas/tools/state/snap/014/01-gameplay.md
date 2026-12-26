# Firefighting Simulator – The Squad: gameplay

How to read the sources: "P…" and "N…" are numbers of positive and negative Steam reviews in our sample of 1,948 (read 2026-12-25); "guide" is the Steam guide "Squad Commands" from November 2020, which the publisher recommends as "our descriptions" (answer to N84, from French); "FAQ" is the publisher's own help document (state 5 December 2022); "Steam news" are the official patch notes; press reviews are named. Picture names point into `images/`. A summary of the three loops stands in `00-overview.md`, keys in `07-controls-and-interface.md`, lists of calls, trucks and tools in `02-content.md`.

## 1. The rules in one table

| Question | Answer |
|---|---|
| Who am I? | The crew leader ("Captain", "boss") of four firefighters, seen from behind. Alone, the other three are computer mates named Jack, Tom and Bill |
| What is the goal of a call? | Get every victim out, make the scene safe, put out every single flame |
| How do I win? | All victims delivered to the ambulance and the last flame out. A countdown "Debriefing in …" starts at once and the call is over (`065-burnt-restaurant-debriefing-countdown.jpg`) |
| How do I lose? | Three ways, in the makers' own words: "not being able to save the victims in time", "falling from a height", "being in the fire for a too long time" (answer to N206, 2 December 2020). Then the call starts again at the scene. Players tell mostly of the first way (N622, N631, P636, P643) |
| What is *not* a loss? | A burnt house, late arrival, crashes, wasted water, wrong tools, empty extinguishers. They cost time, and time only costs points |
| What do I earn? | Experience points (XP) for the call plus bonuses for speed (section 9) |
| What can I decide? | The call, the truck, the order of tasks, which door or window to open, who does what, where to stand with the hose |
| What can I not decide? | Where the truck parks, where the hydrant is, where ladders stand, how the water jet is shaped, when the call ends |
| Difficulty levels | None. A call is harder when it has more flames and victims (FAQ); four voluntary challenge settings and hidden signs make it harder still (section 10) |

One reviewer says it openly: "There aren't really any conditions for losing a mission" (N206). The press agrees: in the PlayStation Universe test no victim ever died and fires did not get worse when left alone. Others say that victims die over time (P935), and some lost calls that way (N622, N631; P327 in a casino-like call). Both are true: small calls cannot be lost in practice, a few big ones can.

## 2. A call from start to end

| Phase | What happens | What the player decides | Usual time |
|---|---|---|---|
| 1. City map | Pins show open calls; a card tells name, picture and reward (`002-city-map-mission-card.jpg`) | Which call; own round or public round | seconds |
| 2. Lobby | Four figures in front of the truck; choice of truck, players, challenge settings (`003-lobby-home-crafting-four-firefighters.jpg`) | Truck, single or multiplayer, extra challenges | under 1 minute |
| 3. Drive | The gate opens, a second, computer-driven truck goes ahead, radio messages describe the scene | How fast to drive: a crash costs no points, but it stops the truck dead | up to 9 minutes (P258) and 11.5 km (N344) |
| 4. Arrival | White corner marks show the only parking place. A short camera film of the scene plays, from above or from the street (`086-arrival-film-skip-button-diner.jpg`, `087-arrival-film-from-above-four-trucks.jpg`, `088-arrival-film-good-food-place.jpg`); the Enter key skips it. One firefighter walks around the house (the "360") and reports | Watch or skip; the film can feel like a brake: a 20-second scene that "completely shatters the sense of urgency" (P836) | about 20 seconds (P836) |
| 5. Setting up | Mate 1 does the 360, mate 2 lays the yellow supply hose from hydrant to truck, mate 3 prepares a red attack hose or a breaching tool; then they wait (P313) | Whether to help, or go straight to the doors | 1 to 2 minutes |
| 6. Search and rescue | Goals such as "incapacitated victim in bedroom" with direction and distance | Which way in: door, window, weak wall, ladder; who carries | 1 to 5 minutes |
| 7. Make safe | When everybody is out, the game shows the fuse box ("Turn off electricity"). Let smoke out (it can be a goal of its own, with marks: `085-goal-air-the-building-shark-wall.jpg`), look for backdraft signs, find chemicals and grease | Which door stays shut, which window is broken first. Experienced players look for the fuse box before the game shows it | 1 to 3 minutes |
| 8. Fight the fire | "Quench all fires", split into rooms: bathroom, living room, roof (`036-driveway-quench-list-three-rooms.jpg`) | Position, target, order of rooms, who holds which hose | 2 to 40 minutes |
| 9. End | Last flame, countdown, result screen with three bonuses | Next call | 1 minute |

Length of a whole call: 2 to 5 minutes for a bin, 10 to 20 for a house, 20 to 60 for the warehouses and offices (P29, P234, P335, N293). With four humans a big call took 10 minutes instead of 20 to 30 with computer mates (N654). One result screen shows what a slow house call held: 22:53 of work, 3 people saved, 7 doors opened, 11 windows broken, 3 rooms aired and 1.7 km walked (`084-results-screen-slow-player-unlocks.jpg`, Lakeview Park).

**The order that players recommend** (guide on gameplay.tips; N3; P313; P969): look around → water supply → open all truck compartments and lay one or two attack hoses → search every room → open windows against smoke → never open a blackened door with smoke pressing out, vent that room from outside → power off → put out the fire. Short form: *rescue, power off, extinguish.*

## 3. How the fire behaves

The fire is the real opponent. It is a simulation of small volumes in the rooms (the developers spoke of "voxel" volumes in 2017, GameGrin preview), tied to burnable things.

| Rule | What the player sees | What to do | Source |
|---|---|---|---|
| Every burning spot has a sign | A grey round sign with a flame; newer pictures show white flame signs without a circle, one or two flames (`093-new-fire-signs-dark-dining-room.jpg`). It shrinks while water hits the right place and disappears when the spot is out | Hold the jet at the root of the flames until the sign is gone | `050-shelves-fire-aim-signs.jpg`; P524, N72; PSU |
| Fire spreads | From thing to thing, room to room and floor to floor; since August 2022 also along walls through doors, not only over burnable floors | Close or leave closed the doors, cut off its way first | Steam news; P574 |
| Closed doors slow it | A shut kitchen keeps the hall safe; one forgotten door and "now the whole house is up in flames" (P574) | Shut doors behind you | P61, P574 |
| It comes back | A spot next to a flame or a live wire lights up again, sometimes within seconds | Work from bottom to top and finish one room before the next | PSU; N69; P11; P255 |
| Burnt things stay burnt | Walls change colour, furniture chars, roof beams stand black | Nothing; it shows what is already done | P358, N363; `051-collapsing-warehouse-roof.jpg` |
| Smoke rises and fills rooms from the top | A flat dark ceiling of smoke sinks to about half of the room height; below it one can see | Crouch, open or break a window | P28, N313; `048-smoke-silhouettes-three-firefighters.jpg` |
| Open windows let smoke out | Sight becomes better after a while; several players say too little happens | Axe on the glass, from inside or outside | P61; against it N222, P579 |

### Kinds of fire

| Kind | Where it appears | Right answer | Wrong answer |
|---|---|---|---|
| Ordinary: wood, paper, furniture, plants | everywhere | water | – |
| Grease and oil | kitchens, diners, food stalls | CO2 extinguisher | water: a small explosion, the area around lights up again (FAQ; P188, N266) |
| Chemicals | sheds, garages, warehouses | CO2 extinguisher; a mate calls "Captain, that chemical fire needs a CO2 extinguisher" (translated from Japanese, `043-chemical-fire-needs-co2.jpg`) | water: explosion |
| Electricity | fuse box, cables, lamps, machines | first cut the power at the fuse box, then water | water alone: a small explosion; sparks from lamps light it again and again (FAQ) |
| Explosive things: gas bottles, containers | sheds, warehouses, hot dog stand | keep distance, cool early | going near: "went to the shed and it exploded and i died" (P756) |

### Sudden events

- **Backdraft.** A closed, smouldering room without air. Signs: a surging, sucking noise, smoke that presses out under and around the door, a darkened door. After opening, the jet of fire comes with a delay, long enough to step aside (TheXboxHub); a firefighter finds it far too long and wants an explosion at once (P66). Three known ways out: stand beside the door and let it blow, break a window of that room from outside first (P249), or hit the window with the water jet from a distance (TV Tropes). Shutting the door again does not help. The best-loved surprise of the game (P23, P568, P955).
- **Flashover.** A hot room lights up all at once; players name it as a highlight (N396, P237).
- **Roof and floor collapse.** Fixed to certain places and moments, "mainly just for show" (P94), but felt as exciting (N672, P671).
- **Darkness.** Night calls and smoke-filled rooms are so dark that the flashlight on the own key matters (`032-dark-room-two-hoses-electricity.jpg`).

What the fire does *not* do, by players' reports: standing near a blaze in a room that was never aired does no harm (P42), although walking into the flames does (P79); air bottles never run empty (P42); water makes no steam (a fire instructor, N38).

## 4. Water, hoses, truck

1. The truck has a small tank. Without a hydrant it runs dry during larger fires; the blue bar at the bottom right shows it, red when almost empty (`053-burning-post-low-water.jpg`). A mate who forgets the supply hose is a well-known cause of an empty nozzle (N16).
2. **Supply hose** (yellow): open the compartment marked "hoses inside", take the hose, take off the cap at the truck, connect, carry the other end to the hydrant, take off its cap, connect (FAQ). One connection is enough.
3. **Attack hose** (red): take it from the same compartment, connect it beside the supply hose, fetch a nozzle from the compartment marked "nozzles inside" at the back, connect it, take up the hose (FAQ). The order is fixed: with the hose in hand no nozzle can be taken (N302).
4. The hose is as good as endless (P25 and N321; only N851 speaks of a limit). A connected hose cannot be taken off again (P25). Used hoses stay on the ground as a "plate of red spaghetti" (P975; `066-hose-spaghetti-subway-entrance.jpg`).
5. **One jet only**: straight, no fog, no change of strength. Among the wishes for equipment it comes most often: about 30 reviews ask for other jets or foam.
6. Moving with a pulled hose is slow and running is impossible, so choosing the position before pulling is a small plan of its own.
7. **Truck nozzles**: the ladder truck "Viper" has a nozzle with a wide effect, the platform truck "T-Rex" a basket that reaches farther and more freely. Both put out fires faster than hand hoses (Steam news, 16 August 2022). In most calls neither is needed (P94, P253).

## 5. Tools and doors

- One thing in the hands at a time. Taking a second lays the first on the ground.
- Every action is a button held for about three seconds while a circle fills (P718).
- **Locked door:** pry bar (fast) or axe (several blows, real splinters; with the axe "breaking the door is an exercise in patience", N428).
- **Window:** axe. Some players could not break glass with an extinguisher or bar (P323).
- **Wall:** marked weak spots with small cracks can be cut open with the axe, a second way to a victim behind the fire (gameplay.tips).
- **Padlock, gate, roof hatch:** circular saw; needed in one to three calls of the whole game (P976, N344).
- **Fuse box:** hold the key, power is off for the house.
- **Extinguisher:** CO2, small content. An empty one goes back to the truck and is refilled (message in `037-roof-fire-from-street-refill-note.jpg`).
- **Ladders** already stand where they are needed; the player only climbs. Firefighters among the players miss the job of placing them (N626).

The wrong tool never breaks anything. The puzzle is not *which key fits* but *which opening is safe*.

## 6. Victims and the own body

| Topic | Rule |
|---|---|
| Victims | Lie on the floor, stand trapped and wave (`028-trapped-victim-in-kitchen.jpg`), or sit behind fire. Goals name the room and the state, such as "incapacitated victim in bedroom" (`017-arrival-squad-and-hydrant-line.jpg`) or "unconcious victim in bathroom" (`027-rescue-past-ladder-victim-is-safe.jpg`, the game's own spelling) |
| Rescue | Hold the key, the person lies over the shoulder, walk slowly to the stretcher at the ambulance (`025-carrying-victim-to-paramedic.jpg`); corner marks frame the stretcher (`087-arrival-film-from-above-four-trucks.jpg`). No running. People who can still walk need not be carried: they obey the orders "follow" and "stop" (Prima Games; player guide 3326303441) |
| After delivery | The mate says "The victim is safe, boss." (`027-rescue-past-ladder-victim-is-safe.jpg`). Soon the person disappears; paramedics do nothing (P187), which many find cold |
| Death | Hidden time per victim, no health bar. It is rare (PSU and Prima Games saw it seldom or never), but some positions in random calls leave almost no chance alone (N672, P327) |
| Special rescue | One victim can be taken with the platform basket (achievement, only 6.6 % have it). PlayStation Universe jokes about a cat in a shrub; a player who looked says there are none (N108) |
| Player's health | No bar on the screen. Walking into flames or dropping from a height hurts, and health comes back by itself after a step to a safe place (P79, in Chinese). A hurt figure yells ("eyyyyyy!", N117); staying in the fire too long makes the figure black out (a patch note speaks of "blacking out due to a fire") and the call is lost (publisher's answer to N206). The same player jumps from the second or third floor because the ladder is too slow (P79) |
| Falling | Alone: start again outside or at the scene without penalty (N82); the drive need not be repeated (PSU). In multiplayer a mate can bring a fallen player back (P643) |
| In trainings | Nobody can fall since August 2022 (Steam news) |

## 7. The computer mates

They are the biggest topic of the reviews: praised as an idea, mocked in practice.

**What they do alone:** the 360, supply hose, first attack hose or tool; one of them may start to fight a fire (N622). After that they wait beside the truck. The publisher says it openly: they "won't do anything" without an order (answer to N867, 2025).

**What they do on order:** go to a point, follow, stop, open a door or window (fetching the tool themselves), pick up and swap a tool, carry a victim, switch off the power, pull the next hose and follow, spray at the shown fire. Since August 2022 also the supply hose, and they can no longer set off a chemical explosion: they try to keep their water off such fires (patch note of August 2022).

**What they cannot do:** put out a fire with an extinguisher (planned so from the start, publisher's answer to N742), use ladders, platform or truck nozzle, drive, take the initiative.

**What the makers advise** (FAQ): place a mate at a staircase to stop the fire there, or send all three to one spot for very fast quenching; reach victims through other rooms or from outside through windows; let mates carry them, they take the shortest safe way. Before each call ask: *Where are the victims? Where does the fire start? Do I need a certain tool? Must the power go off? Where is the easier way in?*

**How they behave**

| Behaviour | Effect | Source |
|---|---|---|
| Quench only the exact point shown, then stand until it burns again | The leader must order every few seconds; "more like babysitting than firefighting" (N919) | N88, N919 |
| Work without hurry | The player has to push; one calls it fire-fighting at a leisurely pace, another says the computer mates are a bit slow | P79, P425 |
| Cannot burn or die | Players send them through flames for victims (P94) | N622, P94 |
| Get caught on beds, door frames, warehouse shelves | With a victim on the shoulder the call can become unwinnable. Known help: order "stop", then he lays the person down (P44, P731); or send him to the ambulance and cancel the order (N672) | N672, P376, P526 |
| Say the same lines | "360 check" many times in one call (TheXboxHub) | press |
| Slower than people | A third-floor office took a player 7:31 minutes, the mates 39 minutes (N293); five times slower (N941) | N293, N941 |
| After the update of May 2025 | Some freeze with the hose in the flames, the fire order is missing for some | N924, N933 |

**What works well with them:** a clear division. One popular way (P313): the player does axe, power and air; the mates carry victims; at the end the player takes a mate's hose and lets him fetch the next.

## 8. Everybody else

- **The second crew.** A computer truck drives ahead and parks beside the scene. By most accounts its people only stand and look, and nobody can give them orders (P69, N289, N622, N849; a German player calls them first-class gawkers, N155); one player writes that they sometimes help to put out the fire (N296). When it parks badly it blocks the way (N171).
- **Dispatcher.** A voice on the radio during the drive (one player nicknames her Priscilla, P608): what burns, people inside, danger of a backdraft (P689), later "park in front of the building and begin line establishment" (`010-cockpit-dispatcher-subtitle-smoke.jpg`). Real firefighters find it wrong that the radio room gives orders for the scene (N626, N631, P28).
- **Paramedics, police, onlookers.** Stand at fixed places beside ambulance, police car and stretcher; they have no job in the play. The same few faces return (Prima Games).
- **Traffic.** Cars drive on fixed lines; many pull over for siren and horn, the horn works better (P188), others brake in front of the truck. Touching a car, lamp post, bush or person stops the truck dead (TheXboxHub).

## 9. Timing and score

Two clocks run: the drive and the work on the scene. Each has the steps **fast, medium, slow**. A red band tells when the fast time is over (`035-fast-time-expired-man-inside-car.jpg`); nothing else happens.

| Part | Fast | Medium | Slow |
|---|---|---|---|
| Drive bonus | 500 XP | 250 XP | 50 XP |
| Mission bonus | 500 XP | 250 XP | 50 XP |
| Challenge bonus | 500 XP on one result screen (`067-results-screen-bonus-and-statistics.jpg`), 750 XP on another (`084-results-screen-slow-player-unlocks.jpg`) | | |
| Fixed reward | 250 to 750 XP or more, shown on the map card | | |

Sources: P314 (a player who measured it in October 2022); result screens; map card. P314 found the same drive and mission bonuses in every call, long or short. One screen, in Portuguese, pays other amounts: 350 XP for a medium drive (4:29) and 200 XP for a slow mission (22:53); whether that depends on the call or on the game version is not known. Where P314's values hold, the bonuses do not grow with the size of a call, so bins are the best way to gain points, a mistake many saw (P84, P314, N81). "Medium" is reached on the second or third try of nearly every call; "fast" on big calls only with humans (P376). A real firefighter calls the score the worst part of the game: it counts only time and sometimes expects unrealistically short times (N309).

## 10. Replay: random calls, seeds, challenges

- **Random calls** carry a dice mark on the picture (*dice: not for ours, use a shuffle arrow*). After the first success the position and cause of the fire, open windows and doors and the places of victims change (developer answer to N15). The building stays the same, and many feel no difference (N198, P697).
- **Two kinds of pins** (FAQ): calls with a truck sign "have a bigger driving part" and put the licensed trucks forward; the others carry a fire sign.
- **Seeds.** Since August 2022 the number of a random arrangement is visible, can be written down, shared and played again (Steam news; P326).
- **Challenge settings** since August 2022, set in the lobby:

| Setting | Effect |
|---|---|
| Hide objective indicators | Marks appear only within reach. One player switched off marks and fire signs in the settings: "it makes it so much more immersive" (N259) |
| Hide victim indicators | No marks and no number of victims; every room must be searched |
| Establish supply line by yourself (the FAQ writes "Player Establish Attack Line") | Mates no longer connect the hydrant on their own |
| Refill empty extinguisher | Empty ones must go back to the truck; new ones after 3 minutes |

## 11. Playing together

- 2 to 4 people. The host chooses the call, always drives and can remove players (PSU, N163). The other three sit and watch: "extremely boring for the 3 non-drivers" (N659).
- Free places are filled by computer mates, so there are always four (FAQ). When somebody leaves during a call nobody takes the place, and coming back is impossible (N163).
- **Starting tasks.** In the lobby the host may give each player one of five: *open all compartments, open all caps, do a 360 check, establish supply line, establish attack line* (FAQ). It is only a hint for a good start, nobody is forced.
- A guest may join calls he has not unlocked at home (FAQ).
- Ways to find others: a list of public rounds, "Steam Invite Only" for friends, session codes (P773). Consoles play together inside one family: PS4 with PS5, Xbox One with Series X and S (FAQ); PC and Xbox play together since 6 May 2025 (Steam news).
- No voice and no text chat in the game (about 20 reviews of our sample complain). One player likes it: silent teamwork with strangers works because everybody sees what is missing (P63).
- Typical division: one supplies water, one opens doors, two search; then all take hoses. It "really comes into its own once you start playing co-op, even with one other person" (P237).
- Practical trick: keep one computer mate, he lays new hoses without end and the player takes them (P675).
- Public rounds are almost empty today: 13 players on Steam at the time of reading.

## 12. Driving

Big arcade rules: high top speed (60 mph in a city is normal), slow to gather speed, quick turning around the middle ("Imagine the way a weathervane rotates", P976), no damage, no fuel. The makers' own advice: brake before bends, because every bump costs all the speed (FAQ). Chase camera or cockpit with working dials. Siren, horn, emergency lights, headlights and indicators can be switched. Traffic, people, tunnels, day and night; no changing weather (players ask for rain and snow: N437, P68). A key sets a stuck truck back on the road. The long trucks can tip over or fly off right at the start (P44; `099-station-at-christmas-truck-tipped.jpg`), and the platform truck is also seen lying on its side before a burning house (`100-t-rex-truck-lying-on-its-side.jpg`). After one success the drive can be left out (multiplayer since December 2020, alone since August 2022).

Players split: "70% driving time 30% fun time" (N347, and P258 counts the same) against "the buzz and the rush of knowing you need to get your apparatus to the scene whilst dispatch gives you updates is incredible!" (P319).

## 13. The first 15 minutes

| Minute | What happens |
|---|---|
| 0 | Main menu with a fire station behind it, level 0, 1 of 151 points. "New Game" (`001-main-menu-new-game.jpg`, `006-fire-station-hall-all-trucks.jpg`) |
| 0 to 1 | The call "Baptism of Fire" starts at once, without map or menu: arrival at a burning bungalow with a garage (PSU; Pure Nintendo; Steam news) |
| 1 to 8 | People first: find the occupants, open the way, carry them to the waiting ambulance; then water on the fire. The mates do much by themselves, goals and marks show the next step. A "low-stakes start" that shows most features (PSU), "a little teaser" (Pure Nintendo) |
| 8 | "First Steps", the first achievement (93.4 % of owners on Steam have it). No points for this call (Steam news, 19 November 2020) |
| 8 to 9 | The city map opens: training ground and the first normal calls |
| 9 to 15 | Free choice. Training in short lessons: orders to a mate, building a hose line piece by piece, doors, windows and walls (`004-training-order-mate-to-open-door.jpg`, `005-training-tower-ladder-climb.jpg`); or straight to the first call, "TP3 Driver" after the first drive |

The minutes are pieced together from the press reviews, achievements and pictures, not timed by us. 83.6 % of owners finished a first real call: hardly anybody is lost at the start. But only 24.6 % finished every training, and 10.3 % reached 50 calls (Steam achievements, 2026-12-25).

## 14. How the game teaches

1. **Show the whole job once** (opening call), then explain the parts. Players feel like firefighters after two minutes.
2. **Eleven short lessons with one subject each** (list in `02-content.md`, section 4), in any order and as often as one likes, 20 to 60 minutes together. Calls name the trainings they expect (P246); doing them is voluntary.
3. **Lessons that are real knowledge**: door colour and smoke before opening, oil and water, power first. Players repeat that they learned something for life (P121, P327, P773).
4. **Reminders during the work** by voice, subtitle, goal list and key list.
5. **What it fails to teach:** switching between three mates (the lesson uses one, N13), driving (N778), the platform (keys not shown for some, N893).

## 15. Physics and destruction

- Fire and smoke are computed and react to doors, windows and water.
- Doors, windows and marked walls break where the axe hits; it is the only tool with freely visible damage (N252).
- Water: a jet with drops, a round burst of spray where it hits a wall or a fence (`089-kiosk-fire-spray-cloud-on-wall.jpg`, `090-quench-room-training-jet-and-spray.jpg`) and wet shining floors (N313). It is mostly a picture, not a liquid: it does not run down or collect behind furniture (N428), and splashing or falling water puts nothing out (N3).
- Hoses are laid as a trail behind the player, they do not kink.
- Buildings do not collapse by themselves over time (P731); collapses are fixed scenes.
- Dead weight of victims is an animation, not physics.

## 16. What creates tension, laughter, satisfaction

| Feeling | Made by | Example |
|---|---|---|
| Tension | Sound before sight, unknown rooms, falling smoke | A Korean player on the second floor of a warehouse could not see through black smoke and suddenly understood the fear of real firefighters (P44) |
| Tension | A choice with a bill | Leave the door shut and lose time, or open and risk the blast |
| Surprise | New fire kinds in the middle of a call | Suddenly it is a grease fire or chemicals are inside: the favourite moments of P955 |
| Laughter | Friends plus clumsy bodies and explosions | A daughter had to rescue her father from the second floor (P354); "i opened a door and died from an unexpected explosion i wasnt even mad" (P222) |
| Laughter | Mates who stand in the fire and say "Copy that" | P603, P608 |
| Satisfaction | Visible progress: sign shrinks, glow dies, wall is black, list turns green | "pushing the hose line until the glow dies, that loop feels great and surprisingly tactile" (P854) |
| Satisfaction | A plan that works | "really satisfying when a plan comes together" (P975) |
| Calm | Steady work with a clear end | "relax while still being alert" (P740); PlayStation Universe compares it with vacuuming a dirty carpet |
| Boredom | One held button for many minutes without a new choice | "Left mouse button simulator" (N712) |

## 17. What nobody has measured

Not found, although we looked in the guides, patch notes, press reviews and all 1,948 reviews: how many seconds a room needs until it burns fully, how long a victim lasts, the health of the player in points, litres per second, size of the truck tank, exact limits for "fast" and "medium" in each call. Players describe these only by feeling. Known single values: 43 seconds of driving and 54 seconds of work were "fast" in the call that the German screen names "Ziegel brennen nicht" (translated: bricks don't burn; `067-results-screen-bonus-and-statistics.jpg`); 4:29 of driving was "medium" and 22:53 of work "slow" in a Lakeview Park call (`084-results-screen-slow-player-unlocks.jpg`); in one house call the fast time was over at 08:01 (`035-fast-time-expired-man-inside-car.jpg`); refilled extinguishers come back after 3 minutes; one player had used about 70,000 litres after the main calls (player guide 3326303441).

## 18. What a designer should take from this

- The best minute has **three small questions**: *Which door? Which fire? Who goes?* When only "hold the button" remains, boredom starts.
- **Spread and signs** make a good opponent without any violence.
- **Mates that finish a task** are worth more than mates that take many orders.
- **Score what the job is about** (people, house, safety), not only the clock.
- **Let calls differ by problem, not by address.**
