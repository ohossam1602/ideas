# Octodad: Dadliest Catch: Gameplay

How the game works, rule by rule. "Post-mortem" means the makers' own articles of February 2015; "walkthrough", "trophy guide" and so on are listed in `12-sources.md`. The game as it is today is described (version after the rework of 12 March 2014); older rules are named where they matter. Numbers such as N22 or P438 are single Steam reviews (N = not recommended, P = recommended).

## 1. What the player does, sees and decides

- **Does:** lifts, swings and drops single limbs; grabs, carries, drags, pours, wears and throws loose things; climbs with stretched legs; hides.
- **Sees:** one room at a time from a camera set by the makers; a short order at the bottom of the screen; white balls that run from a watching person to Octodad; a purple bar that fills with suspicion; a green rim on the thing that can be grabbed (`036-vending-machine-half-suspicion.jpg`, `007-pink-cake-toppled.jpg`).
- **Decides:** which way through the furniture, how fast (fast means more breakage), whether to do it properly or to cheat, whether to stop for toys and ties, and in the late levels when to leave cover.

There is no health number, no money, no levelling, no weapon and no jump button. The makers wrote down as rules: "No Jumping, No Fighting, No RPGs, No Elves, No Space Marines, No Zombies" (Art of the Title).

## 2. The body

Octodad has eight tentacles: two are the arms, two sit in each trouser leg (one as toes, one as heel) and two form the moustache (interview with a designer, June 2012). Alone, the player works only **three limbs: both legs and ONE arm**. The second arm moves by itself; two-arm control was considered and rejected: mouse solutions were convoluted and nothing needed a second arm (makers' blog, "Six ideas rejected"). In co-op the second arm does get a player: several Steam reviews tell of four people with one limb each.

| Part | How it behaves | Why (makers' words, shortened) |
|---|---|---|
| Foot | Follows the player quickly and fairly exactly | "relatively tight control of Octodad's foot", so that failing feels like the player's own doing |
| Rest of the body | Hangs behind like a wet towel, swings on, hits everything | the body is the "physics destruction engine" |
| Leg stretch | A leg or arm that holds something fixed can be pulled to about twice its length (player report) | used for climbing |
| Arm | Comes up at shoulder height, because door knobs are there; can be raised, lowered, pushed forward and back | players of the first game often never found out that the arm could be raised |
| Suckers | One press sticks a thing to the tip, a second press lets go. The thing jumps to the tentacle so it looks truly held | in the first game things floated a foot away |
| Standing up | The body rises by itself after a fall, but stays low when something is above it | prevents being stuck under tables |

Under the skin there are 75 bones and about 60 physics bodies tied together with joints (programmer on the Irrlicht forum, 6 Mar 2012). The body is made of ropes, not of a soft jelly mesh as in the first game (makers' blog, 17 Oct 2012).

**Invisible help.** This is the craft secret of the game. Without telling the player, the game pushes him: forces lift the foot over stairs, make throws fly farther and pull him over gaps; designers could place "force volumes" anywhere in a level (post-mortem, part 3). In January 2015 more helper forces and flashing lights were added to the climbing hall of the World of Kelp (patch 1.2.13414). The patch note gives no reason; that too many players got stuck there is our guess. One App Store review fits it: it blames "the kelp grow and the jungle gym" for a first run of six hours.

### Body states

| State | Where | What changes |
|---|---|---|
| Suit or tuxedo | most levels | normal rules |
| Naked | start of Sea Legs, Shark Naked, Silent but Dadly, Hot Concessions | he is seen as an octopus at once; being seen by strangers costs suspicion |
| Swimming | Shark Naked | simple on purpose: the makers wanted his controls in the water "as simple as possible" (post-mortem, part 3). Pressing one button again and again pushes him forward (Stevivor, players). One can lose here: a player who knew the level still "couldn't find the pattern to flee from it on my first try" (P781). Whether the stick steers him was not found (pages and reviews searched) |
| Disguised as sailor, captain, scientist, shark | Sea Legs, Silent but Dadly | people leave him in peace as long as he behaves; the captain may even throw things about |
| Hats, glasses, ties | everywhere | only looks; they stay on in the cut-scenes (`031-octodad-with-shopping-bags.jpg`) |

## 3. The basic actions

| Action | How it goes | Typical use | Typical accident |
|---|---|---|---|
| Walk | hold one leg up, swing it, set it down, change legs; short quick strides are safest | everywhere | knocking over chairs, stepping on children |
| Run | long, fast strides one after the other; the body flies along behind | chases, speed runs, the wrong-way escalators | sweeping a whole shelf |
| Climb | one leg up on the next edge, pull, second leg after it | shelves, crates, playground | losing sight of the foot |
| Ladder | legs on the rungs or legs beside the ladder | ticket booth, ship | "climbing up ladders is horrible" (Steam) |
| Grab | move the arm near a thing until its rim is green, press once | everything | the wrong thing sticks, a cloth or paper comes along |
| Throw | swing the arm and let go; the thing flies in the direction of the swing | presents at the window, rings, basketballs | hitting your wife |
| Place | bring it close to its place; it snaps in. Things thrown roughly to the right place also stick (148Apps tip) | plugs, burgers, birdhouse | dropping it into the flower bed |
| Pour | tilt the thing in the hand | milk, coffee beans | milk over the daughter |
| Wear | bring the thing to the right part of the body: bow tie to the chest, hat to the head | wedding, disguises | one player asked how anyone should guess that the bow tie must be held at the neck |
| Slip | banana peels, puddles, jam make the feet slide away | chases, ship, shop | the running joke of the game |

**How the game picks what you grab** (makers' blog, 17 Oct 2012): it looks at the size of the thing, not only at its middle, and prefers things that lie on the line between the tentacle and the camera, because players aim with their eyes. Once a thing is chosen it stays chosen until it is grabbed. The reach was made shorter than in the first game, so that a green rim nearly always means "you can".

**Lost things come back.** If an important thing is thrown away it appears again where it belongs after a few seconds (trophy guide on the wedding ring; TV Tropes).

## 4. Suspicion: the only "health"

### What fills the bar

| Cause | Seen by | Effect |
|---|---|---|
| Nobody looks at you | – | nothing at all, however bad the mess is |
| Breaking things | anybody with a line of sight | some suspicion |
| Hitting or bumping people | anybody | some suspicion, plus a cross remark |
| Enduring what a human cannot, such as fire | anybody | suspicion |
| Being in sight at all | marine biologists | rises all the time |
| Touching a biologist | the biologist | about half the bar (TV Tropes) |
| Contact with Chef Fujimoto or his knife | – | full at once in the chases. The same happens in two other places: when the crew on the bridge of the ship sees him undisguised, and when he leaves the break room without an alarm and the biologist in the men's room sees him (TV Tropes); in the last fight a push and some suspicion since the rework of March 2014 |

The rules were simplified on purpose. In the first game they were "essentially arbitrary"; now suspicion is tied to living watchers, and only three kinds of behaviour are suspicious (post-mortem, part 3).

### How it is shown

1. White balls run like a dotted line in an old cartoon from the watcher's eyes to Octodad.
2. The eye sign at the left of the order ribbon is open when somebody watches and closed when nobody does.
3. When something bad is seen, a purple splash flies from the broken thing into the bar.
4. The bar lies above the order and grows taller to the right; it fills with purple ink. Near the end the music goes out of tune (TV Tropes).

### What it does not tell

The line appears only when you ARE already seen. There is no sign that warns one step ahead. The makers call this the major drawback of the system: harmless at home, unfair in the sneaking levels (post-mortem, part 3). A blocked line of sight always works: behind a crate you are invisible (148Apps tip).

### Losing

- Bar full, caught by the cook, bitten by the shark or fallen into the fire: back to the last save point. The bar seldom goes down again by itself (post-mortem).
- Nothing is tidied up: the mess stays in the level "so that you can always see the consequences" (Steam, translated from Russian; 29 people found the review helpful).
- Since 7 Feb 2014 suspicion waits two seconds after loading, because people had been caught again and again in the same second (patch 1.0.9738).
- There are no lives and no "game over". Dying more than 100 times is even an achievement ("Number 100 Dad").

### Difficulty

It is set in the options and decides how fast people become suspicious (Wikipedia). There are at least three steps. One player names Easy, Medium and Hard (P438, 46 hours played); the middle one is called "normal" by Kotaku and by another player (P674). How the menu itself words them was not found.

| Step | What it does | Source |
|---|---|---|
| Easy | The bar does not fill at all, apart from the cases that end the try at once (such as the chef and his knives). A shop can be wrecked and a naked octopus can walk among sailors without anybody minding. Biologists can be passed at a walk or a run | TV Tropes ("lowest difficulty level"); two trophy guides; Cheat Code Central |
| Medium, also called normal | The bar fills as described above; for one player "a good amount of challenge that won't get you ripping your hair out" | P438 |
| Hard | People catch on faster, so that a mess can end the try. For the same player "tedious and boring"; an Italian player on the contrary advises the highest step, because it gives some challenge | Wikipedia; P438, N188 |

How many seconds or points lie between the steps was not found. Our sources describe them only through suspicion; one Chinese player found even the climb in the World of Kelp really easy on Easy (P464), another still lost the last fight easily there (P389).

**What players think of Easy:** it is a way out when patience ends, but it takes the game's tension away: "Removing all challenge feels like overkill." (Kotaku). The player who names the three steps says much the same (P438). A third one learned of it only afterwards and was glad, because the challenge made it "much more interesting" (P585).

## 5. How the characters behave

| Who | What they notice | How they react | Use in play |
|---|---|---|---|
| Family at home | mess, being hit, being fed wrongly | comment kindly, forgive much; the FAQ says that the family is used to his follies | a safe place to learn |
| Wedding guests, shoppers, visitors | breaking, bumping | funny remarks ("Ow! Stop it!"), some suspicion, no chase | witnesses you can avoid by sight lines |
| Lady with the trolley | looks away for moments | takes the cereal if you come down the middle aisle | steal it behind her back: stealth as comedy |
| People in the ticket queue | pushing in, tipped ropes | complain | only pride and an achievement are at stake |
| Matt at the air hockey table | – | plays against you | the only rival in a small game |
| Sailors | a naked octopus; a clean or dirty deck | look out over the sea most of the time, talk of mutiny | slow sneaking with many crates |
| Marine biologists | YOU | suspicion rises as long as they see you; one with a torch can be led away by Stacy | the true enemy type |
| Stacy in the dark hall | light | follows the light, stops when it is dark; may block your feet (player complaints) | light keeps the pair moving |
| Tommy | – | runs ahead, presses switches, calls from above | shows the next goal |
| Scarlet | – | gives the ticket coupon, collects prizes, later lifts you up and throws lanterns | from judge to partner |
| Chef Fujimoto | knows the truth from the start | chases, shouts, throws knives | boss in four chapters |
| Hammerhead shark | the swimmer | patrols and bites | must be out-swum |

People have small talk for nearly everything: they comment on how late you are, on cheating at the arcade games, on moving crates and on what you wear. Players name these lines again and again as a reward for messing about.

## 6. Orders, goals and win conditions

Each level is a list of short orders. One order is shown at a time; some places have several open at once (shopping list, arcade prizes). A done order turns red, is struck through and gets a tick (`066-finished-task-struck-through.jpg`). The level ends with the last order. There is no score; the hidden measures are the time against the makers' time, ties found (0 to 3) and achievements.

Three kinds of order carry the whole game:

1. **Bring and use:** find a thing, carry it, put it in its place (coffee pot, burgers, plugs, prizes). Game Rant wrote that the work boils down to moving an object from one point to another.
2. **Get there:** climb, balance, walk up an escalator that runs down, cross a beam.
3. **Get through unseen or in time:** cereal, sailors, biologists, mower, fire.

The first kind carries the loved half, the third kind the disliked half (see `08` and `09`).

## 7. Physics, tools and toys

- Nearly every small thing can be picked up. Furniture is made of whole boards that fall apart cleanly (`015-living-room-shelf-smashed.jpg`, `029-broken-watermelons.jpg`).
- **Slippery ground:** banana peels, blue puddles, jam behind the shop. A mop removes jam and puddles.
- **Tools that matter:** axe, mop, milk bottle, shopping scanner, basketball, toy fish as plugs, shake light, torch lamp, cables with shaped plugs, plunger, crowbar ("crate-opening tool"), ship's wheel, crane, lifebuoys, folding screens, cardboard cut-outs, fish lanterns.
- **Toys without purpose:** party button, slide, seesaw, water slide, treadmill, coin rocket, robot, vending machines, swivelling poster lamps, toilet flush. In the first game the "Octocopter" sometimes made him fly; the makers called that a bug and axed it, "at least in story mode" (makers' blog, 17 Oct 2012).
- **Help for the view:** when the arm is used or when Octodad stands in front of his target, his body turns into a glass outline (`020-chopping-wood-see-through-body.jpg`). This can be switched off (148Apps).

## 8. Time and tempo

No clock runs in the story except in small games (30 seconds at the arcade machines); only the leaking tank, which fills with water, and the chases press for time. The early chapters let you stand still for ever; the last ones do not. Players say why this matters: "The game is at its best when you're not under any pressure" (Steam). Timers for speed runs can be switched on; each level shows a time by the makers to beat.

## 9. Playing together

- 2 to 4 people on one machine work ONE Octodad. By default one player has the arm and the other the legs; any limb can be given to anybody (Kotaku). With four players each has one of the four limbs, the left arm included (P299). Two players can also split the body down the middle: one works the left arm and left leg, the other the right arm and right leg (P471, P514).
- **Roulette:** after each new order or save point the limbs are dealt out again at random. One player calls four people in this mode the best way to play (Steam review).
- Any mix of pads, keyboard and (since Oct 2014) several mice works. On Vita two people hold the two halves of one device (PlayStation Blog).
- There is no play over the internet, but players report that Steam's Remote Play Together works well with two to four (Steam reviews, 2020 to 2024).
- Weak point: in the usual split for two, one walks and the other has only the arm and waits. One player asks for a split into both arms and both legs (P674); three others report that one can choose who works which limb (P66, P622, P698), so that player may have missed the setting (our reading).
- The makers dropped a mode with several Octodads against each other because of cost and speed. Side effect of co-op: it showed them whether a level has enough work for arms AND legs (post-mortem, part 3).

## 10. The first 15 minutes, step by step

(The order is from the walkthrough and pictures; the minutes are our guess.)

| Minute | What happens | What is learned |
|---|---|---|
| 0 | Menu. "New Game". Church, wedding day, Octodad is late and stands in the dressing room in shirt and trousers. Voices outside wonder where he is | tone |
| 0 to 2 | A bench with bottles, boxes and cushions in front of a mirror with a keyhole (`004-dressing-room-first-place.jpg`). Sweep it all down, find the key under a cushion, raise it to the lock. The whole wall falls over (`005-dressing-room-wall-falls-down.jpg`) | arm left and right, grab, raise; breaking things is right |
| 2 to 4 | Now the legs. Over the fallen wall, first hidden tie on the door handle | one leg after the other |
| 4 to 6 | Reception hall: round tables, chairs, a red button that starts a dance party (`107-party-button-light-show.jpg`), a pink cake with a tie under it. Nobody is there (`006-wedding-reception-hall.jpg`) | free walking and wrecking without any risk |
| 6 to 8 | "Find and wear your tux." (`007-pink-cake-toppled.jpg`). The tux waits behind a side door, and behind it lies a key that opens the next door (walkthrough) | carrying while walking |
| 8 to 10 | A table of presents under a stained-glass window; the bow tie hangs up there. Throw presents until the glass breaks and the bow tie drops; hold it to the chest (`009-presents-against-stained-glass.jpg`, `104-church-window-with-bow-tie.jpg`) | throwing, wearing |
| 10 to 11 | A gate that must be lifted, then the top hat | reminder: raise the arm |
| 11 to 13 | Church doors open, a card slides in: "People are watching!" The aisle is full of vases and banana peels, the guests whisper (`010-aisle-with-tutorial-card.jpg`, `011-church-aisle-stained-glass.jpg`) | suspicion |
| 13 to 14 | The best man is missing. The ring lies in a box of toys beside the altar. Touch the bride's hand with it | the ring is forgiving: her hand is enough |
| 14 to 15 | The wedding was a memory in a dream: after the kiss Octodad falls through a blue sky past the makers' names while the title song plays. The legs can still be moved and the names kicked; the arms are switched off because they would slow the fall. Nobody tells the player that he can play here (`002-playable-title-sequence.jpg`, Art of the Title) | reward and surprise |

Then he lies in his bed at home, the alarm rings, and the first normal day begins.

## 11. How the game teaches

- **One limb at a time.** Dressing room = arm, hall = legs, church = suspicion. That plan is from the first box version of July 2011 (`087-church-blockout-july-2011.jpg`).
- **The room is the text.** A gate exists only to remind people that the arm goes up; a window exists only to teach throwing.
- **Everything else was thrown out.** Small games, a bouquet to toss and secret rooms were cut from the tutorial because new players were confused (makers' blog, 16 Apr 2013; post-mortem).
- **New testers every second week**, from pizza evenings, universities and a gaming café, because "you can't know if a tutorial is working if you don't have people new to the game".
- **Later levels were built in play order** so that they could be tested at the right skill. This went wrong: after two years the makers were experts, tested the last third only a few months before release, and hid the bad result from themselves (post-mortem).
- Lesson the makers draw: a segment may be **difficult without punishment** (climbing hall: you fall and try again), but not difficult WITH punishment.

## 12. What makes tension, laughter and satisfaction

**Laughter**
- The gap between a tiny order and a huge mess: "I couldn't find the milk, so I destroyed the whole fridge" (Steam).
- The world's calm: after a full flying kick a shopper says one dry sentence.
- Subtitles for his noises: "*Blub of getting his Game Face on*".
- Cheating is the clever way: reach into the claw machine, push the basketball through the hoop by hand, climb over the barrier of the fish toss and knock the targets down with the body.
- Others: in co-op "everyone in the room screams at eachother" (Steam, 515 people found it helpful).

**Tension**
- Good: a pane of glass behind a sentence like "I sure hope nothing happens to this giant pane of glass"; the lady's trolley; sliding across the wet deck with a purple bar half full.
- Bad: running from the cook on a narrow path while you must also grab things; losing minutes of balancing by one slip.

**Satisfaction**
- The body truly can be learned. After 20 minutes to an hour many players walk almost elegantly: "After a while everything clicks and you begin speeding through the game" (Steam).
- Small steps are rewarded at once with a tick, a joke and a new room.
- Finding your own way: over the frozen shelf to the cereal, across the ticket booth roof to a tie.
- The end turns the shame around: "Nobody suspects a thing" is over, and he is still loved.

## 13. What the rework of 12 March 2014 changed

Six weeks after release the makers rebuilt the last third. This table is the shortest lesson of the whole manual.

| Level | Before | After |
|---|---|---|
| Sea Legs | begins with sneaking; hiding from the cook; end fight | begins with an order and an intro; mop the deck, hoist the anchor; dance a jig for the cook and try to tie a knot; new end |
| Silent but Dadly | sneak through the gift shop; past the biologists under a box | search the gift shop for a key; gather parts of a disguise (coat, glasses, mermaid hair); more ways through the hall; make a mess in a shark costume. The old path still exists |
| Hot Concessions | falling and single hits meant instant loss | short scene that puts you back on the beams; hits push you and add suspicion; better cameras |
| Wedding, Grocery, Shark | – | one more save point; new layout of Soda City; new cameras in the freezers; new music for the shark |

Reason given in the patch notes: many players found these levels "a significant departure from the earlier levels" because they relied too much on stealth.
