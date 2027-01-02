# Little Nightmares II: art and look

What is written here comes from looking at the 100 kept pictures, from the makers' interviews (Unreal Engine, May 2021; Xbox Wire, March 2021) and from technical tests. All measurements (colours, brightness, sizes) are my own, taken from the pictures with Python; they are good to a few per cent, not exact production values.

## 1. The look in one paragraph

A grown-up world built like a doll's house and seen by something small. Rooms are cut open on the side of the viewer, too high, a little crooked and full of ordinary old things: stoves, lockers, sewing machines, tin beds. One weak lamp makes a pool of light, everything else sinks into blue-black mist. Figures look like hand-made puppets: big heads, thin limbs, leathery skin, real cloth. Horror comes from proportion and posture, not from blood. The makers call the view the "dollhouse perspective" and the aim of the light "rich simplicity".

## 2. Shapes and proportions

**Figures are measured in heads** (counted on the official pictures):

| Figure | Heads tall | What the outline says | Picture |
|---|---|---|---|
| Mono | 2.8 (the bag is a third of him) | square on a stick; coat widens at the bottom | `002-mono-paper-bag-coat-and-torch.jpg` |
| Six | sits in the picture; the hood alone is half of her | a pointed triangle | `003-six-yellow-raincoat-and-music-box.jpg` |
| Bullies | 3.8 | round shiny head, matchstick limbs | `006-porcelain-bullies-boy-and-girl.jpg` |
| Viewers | 3 to 4 | normal clothes, head too heavy, no face | `009-viewers-with-smoothed-faces.jpg` |
| Teacher | 3.7, until the neck grows | neat bell shape: hair, blouse, long skirt | `005-teacher-smile-and-stretched-neck.jpg` |
| Hunter | 3.1 | a sack with a cap and a gun, short legs, broad coat | `004-hunter-sack-mask-shotgun-lamp.jpg` |
| Patients | 5.4 | stiff like shop dummies, parts of three materials | `007-patients-bandaged-body-and-wheelchair.jpg` |
| Doctor | no neck, no waist | a hanging bag with a face in front | `008-doctor-seen-upside-down.jpg` |
| Thin Man | about 7, hat counted with the head | one long vertical line with a bent top | `010-thin-man-suit-hat-long-limbs.jpg` |

Most adults have child-like head sizes too. That makes them puppets and not people, and it lets faces be read from far away. Only the Patients and the Thin Man come near to human proportions, and they look the more dead for it.

**Size against each other in the game:** beside the Teacher the hero is about a fifth of her height (`048-teacher-at-the-cupboards-in-the-lab.jpg`), the same beside the Thin Man (`085-thin-man-flickers-into-the-room.jpg`), about a third of a Patient (`062-patients-frozen-around-mono.jpg`), equal to a Bully (`045-kitchen-fight-with-the-ladle.jpg`).

**Size in the picture:** the hero normally takes 9 to 17 % of the picture height (`073-rooftops-in-the-rain-hand-in-hand.jpg` 9 %, `054-hospital-corridor-fuse-box.jpg` 17 %). He grows only in narrow or quiet scenes: 27 % in the air shaft (`057-crawling-in-a-vent-with-torch.jpg`), 28 % on his knees before the girl (`018-first-meeting-hand-to-six.jpg`). Everything above and beside him is room for the danger.

**Rooms** are taller than they need to be: the free height above the furniture is often half of the picture. Straight lines are avoided. Lockers lean up to about 5 degrees (measured), floor boards differ in width, plates are stacked in curves, picture frames hang crooked, houses bend towards the street (`034-school-locker-corridor.jpg`, `001-key-art-two-children-and-signal-tower.jpg`). One object per room is really wrong: a tower of tied books (`042-clinging-to-the-book-stack.jpg`), a mountain of desks (`036-hammer-against-a-bully.jpg`), beds on ropes (`052-hospital-beds-over-the-chasm.jpg`).

## 3. Colour

The whole game lives between black and grey-blue. Each chapter has its own tint, and one warm colour is saved for what matters.

Brightness was measured once more in January 2027, so that it can be repeated: each picture made 320 x 180 grey points, pure black borders left out, then averaged over the pictures of a place. "Almost black" = below 12 % of full brightness (grey value under 31 of 255). Pictures used: forest 013 to 015, 023, 024, 027, 028; house 016, 017, 019 to 022, 029; school 034 to 046, 048 to 050; hospital 052 to 057, 059 to 070; city 072 to 083, 086, 087; tower 088 to 091. Some press pictures have lifted blacks, so the true shares are rather a little higher.

| Place | Black to light (measured) | Average brightness | Share of almost black area | Warm or strong colour | One picture of it |
|---|---|---|---|---|---|
| Forest, swamp | `#010613` `#011931` `#06364a` `#295667` `#43829a` | 20 % | 30 % | yellowed grass `#677469`, lamp, warm hut light `#60554a` | `013-forest-mono-on-television.jpg` |
| Hunter's house | `#060c14` `#162a3f` `#2b4159` `#5c7389` | 16 % | 45 % | lamp over table and sewing machine | `019-stuffed-family-at-dinner.jpg` |
| School | `#070c13` `#0f1f31` `#24303d` `#5b6168` | 16 % | 48 % | brown wood, cream tiles, a red toy | `034-school-locker-corridor.jpg` |
| Hospital | `#040c1a` `#0b2033` `#203243` `#4e5c69` | 13 % | 60 % | red control lamps `#864a42`, torch | `054-hospital-corridor-fuse-box.jpg` |
| Pale City | `#0b1018` `#182431` `#46627d` `#7b9baf` | 22 % | 38 % | white screens, yellow coat | `072-pale-city-and-signal-tower.jpg` |
| Tower | `#0e153a` `#1c2665` `#443488` `#8860ad` | 21 % | 21 % | violet light `#9232ca`, skin pink | `088-tower-stairs-in-violet-light.jpg` |

- **The coat of Six is about `#c0af41` in light**, a tired mustard yellow. It is the strongest colour in every room where she stands. Before chapter 3 she wears grey, so the yellow is a gift that the player waits for (`051-six-finds-the-yellow-raincoat.jpg`).
- **Mono is dull on purpose:** grey-brown bag, olive coat. Six in yellow draws the eye first, and that has a price. In dark rooms one player saw the yellow coat, steered it in thought and noticed too late that the shadow behind was the hero (N331). Another, used to Six from the first game, often mixed up which of the two was being steered (P962, translated from Portuguese).
- **The jump to violet** in the last chapter tells without words that other laws rule now (`088-tower-stairs-in-violet-light.jpg`). It is the only place with full, clean colour.
- **Price of this discipline:** a few players complain that everything is only blue and black; PC Gamer finds it "hard to find a screenshot that doesn't have a greyish-blue hue", but says that this never gets old because the game is short.

## 4. Light

Order of work in the studio: first decide what must be seen, light that, then build mood around it (art director Per Bergman). The tools named are a balance of fixed and moving lights, fog that catches light, colour grading and blur by distance.

| Kind of light | What it does | Pictures |
|---|---|---|
| **One hanging lamp** | Makes a stage. Cone in the mist, hard pool on the floor, dark walls | `019-stuffed-family-at-dinner.jpg`, `055-toy-room-with-childrens-drawings.jpg` |
| **Window behind the enemy** | Turns him into a black shape with beams around him | `022-hunter-at-work-children-creep-past.jpg` |
| **Moonbeam on the goal** | Leads the eye to a key, a crank, a handle | `021-attic-woman-with-the-crank.jpg` |
| **Lamp of the enemy** | Is his field of view | `023-hunter-searching-with-lamp.jpg`, `024-hiding-in-the-pit.jpg` |
| **Torch of the hero** | Narrow, warm, cold edges; long moving shadows; the only light in whole rooms | `061-headless-patient-and-torch.jpg`, `063-corridor-of-grabbing-arms.jpg` |
| **Television** | Flat white-blue, flickers, makes figures into paper cuts | `032-mono-tunes-the-television.jpg`, `077-viewers-before-a-bright-screen.jpg` |
| **Lit cloth** | Shows a body only as a shadow | `067-doctor-behind-the-curtain.jpg`, `075-viewer-in-the-bath.jpg` |
| **Fog as a back wall** | Pale mist behind black shapes in the open air | `074-beam-over-the-street.jpg`, `072-pale-city-and-signal-tower.jpg` |

Rules one can copy as craft (not as pictures): the hero always has a thin light edge; the floor in front of him is a little brighter than the wall; the exit is lit, but less than the thing one needs; bright areas (more than half of full brightness) together cover only 2 to 4 % of the picture in the forest, the house, the school, the hospital and the tower, and about 8 % in the city (same measurement as in part 3).

## 5. Materials and detail

- **Everything is old and touched by hands:** peeling paint on a door (`019-stuffed-family-at-dinner.jpg`), dented lockers and scratched floor boards (`034-school-locker-corridor.jpg`), sacks and loose cloth (`017-dragging-the-axe.jpg`), fine cracks in porcelain heads (`006-porcelain-bullies-boy-and-girl.jpg`). No clean plastic, no glass towers.
- **Surfaces are painted a bit too large,** as on a model: wood grain, seams and stitches are 2 to 3 times wider than in reality (guess from the pictures). This makes the world feel like a miniature in front of a camera. One player: "I can't think of many video game worlds that feel this tactile." (P386)
- **Things tell who lives here:** spools and sacks of stuffing beside the sewing machine (`017-dragging-the-axe.jpg`), tally marks near the girl's rug (`018-first-meeting-hand-to-six.jpg`), jars of specimens in the laboratory (`048-teacher-at-the-cupboards-in-the-lab.jpg`), body parts sorted in boxes like spare parts (`060-mannequin-workshop-after-the-fight.jpg`).
- **Hero props are bigger than logic:** torch as long as the hero's arm (`002-mono-paper-bag-coat-and-torch.jpg`), axe as long as his body (`017-dragging-the-axe.jpg`).
- **Detail sits where the light is.** Dark areas hold only large simple shapes (`017-dragging-the-axe.jpg`). This saves work and keeps the picture calm (guess).

## 6. Camera

- From the side, slightly above the hero's head, like looking into a shelf. Wide rooms are shown whole, as on a stage (`048-teacher-at-the-cupboards-in-the-lab.jpg`).
- **Depth in three to five layers:** a dark object close to the lens at the edge, the playing strip, furniture, back wall or mist. Near and far layers are blurred like in a close-up photo (`038-sneaking-behind-the-desks.jpg`, `045-kitchen-fight-with-the-ladle.jpg`).
- **Walls, floors and earth are cut** so that the player sees two rooms or a pit at once (`016-cellar-cutaway-six-behind-wall.jpg`, `049-six-plays-piano-as-distraction.jpg`). Outdoors one player minds the pools of water that are cut open for the viewer "in an aquarium sort of way" (P82).
- **The camera acts very quietly:** it comes closer in tight places and moves far back for loneliness; it leans when something is wrong ("tilting and leaning drunkenly in sections, almost imperceptibly at times", GamesRadar+); one enemy is first shown from the height of the floor; in some chases and corridors it turns so that the way runs into depth or towards the viewer (`063-corridor-of-grabbing-arms.jpg`).
- **What it costs:** the player cannot judge depth. See `09-what-players-disliked.md`, point 1.

## 7. Movement and animation

- **Weight first.** Mono pulls an axe with bent back, both hands and small steps; he swings it with his whole body and stumbles after it (`017-dragging-the-axe.jpg`).
- **Hands are the actors.** He grabs, hangs, drags with both hands, holds out a hand to Six (`018-first-meeting-hand-to-six.jpg`, `093-six-holds-mono-at-the-bridge.jpg`).
- **Every enemy has one way to move,** taken from its idea: the Teacher's body stands still while the neck flows (`040-neck-reaches-through-the-door.jpg`); Patients jerk in small broken steps and freeze in twisted poses (`062-patients-frozen-around-mono.jpg`); the Doctor slides over the ceiling like a fat spider (`008-doctor-seen-upside-down.jpg`); Viewers sway, then rush to the next lit screen (`077-viewers-before-a-bright-screen.jpg`); the Thin Man walks slowly while the picture around him jumps (`085-thin-man-flickers-into-the-room.jpg`).
- **Slightly uneven timing** reminds critics of stop-motion film (NME: "stop-motion style animation").
- **Technique:** a new kind of movement is one "Animation Override Slot" (a small set of pictures of motion) plus one "Ability Set" (what is allowed at the moment). Designers can set up both without a programmer. The wading move from the swamp was used again for water and for deep ash (Unreal Engine interview). Cheap way to have special movement in many places.

## 8. Effects and weather

| Effect | Where and how | Picture |
|---|---|---|
| Mist that catches light | everywhere, thin inside, thick outside | `013-forest-mono-on-television.jpg` |
| Dust in the beam, moved by the hero | corridors, carpets; stronger in the Enhanced Edition | `063-corridor-of-grabbing-arms.jpg` |
| Falling leaves, flies | chapter 1 | `013-forest-mono-on-television.jpg` |
| Rain with wet, shining stone | all of chapter 4 | `079-fire-escape-in-the-rain.jpg`, `102-duel-starts-thin-man-in-the-rain.jpg` |
| Water rings, the lamp mirrored in the dark water | swamp | `027-swamp-jetty-hunter-above-water.jpg` |
| Splinters and flying boards | arms, doors, falling house | `063-corridor-of-grabbing-arms.jpg` |
| Picture noise, red-green-blue edges, warped lines | near televisions and the Thin Man | `032-mono-tunes-the-television.jpg`, `087-duel-in-the-crooked-street.jpg` |
| Houses that lean over the street, rings in the ground around the hero | duel | `087-duel-in-the-crooked-street.jpg` |
| Floating furniture and toy bricks | tower | `088-tower-stairs-in-violet-light.jpg` |
| Living flesh with wet eyes | last chase | `092-flesh-with-eyes-chase.jpg` |

**Time of day:** always night or a day without sun. The feeling of time comes from weather, chapter by chapter: mist and drifting leaves, inside, inside, rain, no weather at all.

## 9. How a figure is built (method, not copy)

The art director describes the way: take **one exaggerated function** ("the doctor should walk on the ceiling, the teacher should have a long neck"), let it rule the body, then look for a personality and for everyday clothes. As I read the finished enemies (`004-hunter-sack-mask-shotgun-lamp.jpg`, `005-teacher-smile-and-stretched-neck.jpg`, `008-doctor-seen-upside-down.jpg`, `009-viewers-with-smoothed-faces.jpg`, `010-thin-man-suit-hat-long-limbs.jpg`), each has:

1. a job every child knows (teacher, doctor, hunter, viewer);
2. one body rule that breaks nature;
3. one missing thing: eyes, face, head, neck joint;
4. one friendly or sad detail: the Teacher plays the piano (`050-teacher-at-the-piano.jpg`), the Hunter has set a table for a family (`019-stuffed-family-at-dinner.jpg`), the Doctor hurries to a patient whose machine stops (`02-content.md`, 3.15);
5. one sound of its own.

## 10. How a place is built

A recipe read from the pictures, for example `034-school-locker-corridor.jpg`, `052-hospital-beds-over-the-chasm.jpg` and `040-neck-reaches-through-the-door.jpg`.

1. A known room (class room, morgue, kitchen) with 10 to 20 typical things.
2. One thing too many or too much: lockers down both sides of a corridor, dozens of plates, beds hanging in the air.
3. One stage light and one dark corner that is really dark.
4. One path of big steps for small legs: drawer, chair, shelf, pipe.
5. One trace of the owner before he is seen: scratches, drawings, a chair pulled back.
6. One way for the enemy to break the frame: a door the neck comes through, a ceiling to crawl on.

## 11. Mood through picture

- **Lonely:** hero small, light far away, empty upper half (`013-forest-mono-on-television.jpg`, `073-rooftops-in-the-rain-hand-in-hand.jpg`).
- **Watched:** eyes in chalk, on the music box, on the door, at last in the wall itself (`039-tethered-pupil-and-chalk-eyes.jpg`, `092-flesh-with-eyes-chase.jpg`).
- **Hunted:** one pale shape pushes across the empty half of the picture towards the hero (`041-teacher-head-at-the-shelf.jpg`; without him in `040-neck-reaches-through-the-door.jpg`), or hands from both sides point at him (`063-corridor-of-grabbing-arms.jpg`); he himself is the one bright small thing in the middle.
- **Safe:** warm light from below, both children close together (`071-six-warms-her-hands.jpg`).
- **Betrayed:** the same pose as the early catch, but from far away and in violet (`093-six-holds-mono-at-the-bridge.jpg` against `025-the-catch-over-the-gap.jpg`).

## 12. Interface look

Thin, uneven, hand-drawn letters in white on a blurred blue picture; no boxes, no icons except a pale eye when saving. Beautiful and hard to read on small screens (`095-message-hats-in-the-pause-menu.jpg`, `096-hats-menu-twelve-places.jpg`, `097-settings-main-page.jpg`).

## 13. Technical quality

| Version | Picture |
|---|---|
| PC, base | Unreal Engine 4.24, DirectX 11; 1080p at 60 frames with a GTX 570 on low, GTX 760 on high (Steam). Runs well on Steam Deck (P476, P502, P699, P709), about four hours of battery (P502) |
| PC, Enhanced | Unreal Engine 4.26, DirectX 12, ray-traced reflections; asks for RTX 2080 / RX 6800. Single players report: stops of 2 to 3 seconds when a new area loads (Steam Deck, P736), a picture that is too dim and cannot be changed (N755), about 30 frames with a GTX 1080 and little more than 10 in the rain (P425). Stutter with ray tracing on RX 6800 cards is known |
| PS5, Xbox Series X | 4K at 30 frames with ray tracing, or up to 4K at 60 frames (lowest measured 1684p and 1890p). The quality mode had uneven frame times (Digital Foundry, told by dtf.ru, 2021) |
| Xbox Series S | 1440p at 30 or 60 frames, lowest 972p (same source) |
| Switch | 30 frames, soft picture that makes things hard to see, docked and in the hand (Nintendo Everything; Twisted Voxel) |
| Switch 2 | 60 frames, sharper, a bit soft; some animations still at 30 (Vandal, June 2026) |

The hospital got the most work in the Enhanced Edition: floors that mirror lamps in real time, finer shadows in mist (PlayStation Blog, August 2021).

## 14. What is dated or weak

1. One colour family for four of five chapters (table in point 3).
2. Useful things and decoration look alike in the dark. A board that can be pushed was taken for background by a critic (Inverse).
3. Depth is hard to judge in jumps (`09-what-players-disliked.md`, point 1).
4. The view is sometimes blocked by something in front, for example a table cloth (P836).
5. Very dark for some; things that can be used get lost in it (Inverse; Nintendo Everything).
6. No built-in ultra-wide support and no built-in HDR switch on PC (PCGamingWiki).

## 15. Short list for our own artists

- Choose the one thing that must be seen, light it, and stop there.
- Give the hero one outline and one colour that survive at 5 % of the picture height.
- Bend every straight line a little, never all by the same angle.
- Exaggerate one function per monster, take its clothes from daily life.
- Save the strongest colour for the last act, but give each chapter a second colour of its own.
- Put a soft round shadow under everything that jumps, falls or swings.
