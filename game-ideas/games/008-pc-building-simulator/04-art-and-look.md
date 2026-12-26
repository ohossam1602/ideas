# PC Building Simulator: art and look

Written on 2026-12-25 from the 100 pictures in `images/` (named by their number and file name) and from players' and testers' words. Colours are named by eye from the pictures, not measured. "Guess" marks our own conclusions.

## 1. The look in five sentences

A plain, friendly, realistic 3D style, made with Unity. The computer parts are exact copies of real goods and carry nearly all the detail; the rooms around them are simple boxes with good materials. Warm wood and orange light stand against cool blue walls, and against both glow the coloured lights of the PCs. There are no people in the rooms: not a hand, not a customer, only mails, mugs, coats and posters that show somebody was there. The interface is flat white paper on top of the 3D world.

## 2. Style rules an artist can read off

| Question | Answer | See |
|---|---|---|
| Realistic or drawn? | Realistic shapes, sizes and logos; slightly cleaned and smoothed surfaces; colours stronger than in life | `039-workshop-after-the-redesign.jpg` |
| Proportions | True to life. Nothing is enlarged for the hand, so a CPU lever or a drive screw is really tiny and the camera must move in | `018-closing-the-cpu-lever.jpg` |
| Where is the detail? | 1. boards, cards, coolers (every capacitor, slot and print); 2. cases; 3. bench things; 4. rooms | `012-status-line-needs-thermal-paste.jpg`, `019-placing-a-memory-stick.jpg` |
| Edges | Hard and exact on parts; rounded only where the real thing is | `020-graphics-card-slides-in.jpg` |
| Wear | Rooms and parts are new. The one kind of dirt is dust on customers' PCs | `006-dusty-case-blow-out-dust.jpg` |
| Text in the world | Real print on parts, invented brands on posters and cans | `056-irratech-desk-with-app-posters.jpg` |
| People | none in the 3D rooms. One drawn man on a screen in the EVGA room, one small face on a magazine poster, small photos of the players on the phone of the Esports Expansion | `077-the-only-drawn-person.jpg`, `015-wall-posters-close.jpg`, `071-likes-from-the-team.jpg` |

**Why it works:** a player who knows a real part recognises it at once. PC Gamer writes of parts "officially licensed and lovingly recreated" and even names the exact thumb screws on the side panels (2018). In our count about 80 of 993 positive reviews name the real, exact parts as a main reason.

## 3. The main room, before and after

The same room was rebuilt in update 1.2 (29 April 2019). It is the best lesson in the game about light and mood.

| | 2018 | since April 2019 |
|---|---|---|
| Pictures | `014-first-workshop-with-ghost-benches.jpg`, `016-old-workshop-bench-in-dusk.jpg`, `015-wall-posters-close.jpg` | `039-workshop-after-the-redesign.jpg`, `040-workshop-with-storage-cabinet.jpg`, `041-sunlit-bench-with-job-panel.jpg` |
| Walls | grey-blue, falling to near black in corners | light lilac-blue |
| Floor | brown planks, scratched | red-brown planks, wider, calmer |
| Bench | orange-brown board on grey steel | honey-yellow board on grey steel, **violet mat with white grid and game logo** |
| Seats | plain round stools | factory stools with spiral screw and black iron ring |
| Lamp | small wall bowls, green desk lamp | large round white ceiling lamp with glow |
| Window | heavy closed brown blinds | the same blinds, half open, with orange evening light |
| Mood | a cellar, a money worry | a hobby room on a bright evening |

The new look is brighter, more colourful and easier to work in. The mat does three things at once: it lifts dark cases off the bench, it shows where a PC stands, and it carries the brand.

**Shape of the room:** low ceiling with dark beams, one window, three benches along the walls, the player's desk, a tall cupboard, a plant in the corner, a bin. Then a door to a narrow corridor with a key hook, a calendar and the customers' PCs on the floor (`010-labelled-boxes-in-the-hall.jpg`, `043-corridor-full-of-parcels.jpg`). Posters fill the bare walls: real PC magazines and a real "mod" project (`015-wall-posters-close.jpg`); a poster for the coming expansion was hung up early as a tease (`049-brand-gear-and-esports-poster.jpg`).

**Not yet bought = ghost.** Benches and cupboard that you can buy later already stand in the room as see-through, pale blue shapes with a triangle pattern (`014`). The room shows its own future. Very cheap to make, very clear.

## 4. Light

| Source of light | Colour and use | See |
|---|---|---|
| Window | orange to pink stripes through the blinds; strong shine on wood | `041-sunlit-bench-with-job-panel.jpg` |
| Ceiling lamp | white with a soft halo; is switched by hand and costs power | `039` |
| Desk lamp | small cone of light under a dark blue-green shade | `014`, `006-dusty-case-blow-out-dust.jpg` |
| PC lights | saturated red, blue, purple, green; big glow (bloom); colour the room | `025-blue-lights-and-lighting-app.jpg`, `046-red-lit-inside-of-a-case.jpg` |
| Monitors | full-colour pictures, never tinted by the room | `036-omega-os-boot-in-wood-office.jpg` |

- With the lamp off the room is nearly black (P31), so each working day begins with a click on the switch: a small ritual that makes the shop "open".
- **Weak point, inside the case.** Little light and no clear shadows fall into the case, so black parts on black metal melt together. "You can't tell where one part ends and another begins" (N262, 80 helpful votes); a Chinese player must find parts by moving the pointer until something lights up (P713). See `019`: nearly everything inside is black.
- **Weak point, glow.** "RGB components lighting looking like a nuke went off" (N262).

**For us:** give the working area its own soft light that follows the camera, a rim light on dark parts, and a glow slider.

## 5. Materials

| Material | How it is shown |
|---|---|
| Wood | clear grain, half shine, warm; the main surface near the player |
| Painted steel (cases) | smooth, few scratches, soft reflections |
| Glass sides | see-through grey film with light speckles; "looks like it has this permanent layer of dust" (N262) |
| Circuit boards | dark with fine gold and silver print; detail mostly in the picture on the surface, connectors as real shapes |
| Fans | blades as shapes; with light on they become a flat bright colour (`045-red-loop-on-open-frame.jpg`) |
| Water in tubes | an even, glowing colour with a slight cloud pattern in the tank; no moving bubbles visible in pictures (`044-purple-water-loop-in-white-case.jpg`, `045`); "a solid colored line" (N262) |
| Cables | smooth curves that hang between fixed points; woven sleeves on dear sets |
| Dust | a brown-grey film with speckles over every surface, even the glass (`006`, `007-dusty-side-window-with-latches.jpg`); seen from the open side, a whole case turns flat grey (`096-dust-blown-out-with-air-spray.jpg`) |

## 6. Colour as a language

This is the part most worth learning, because the whole game is read through it.

| Colour | Meaning | Where |
|---|---|---|
| **Green line** round an object | you can use this now | `010`, `011-green-outline-and-mouse-hints.jpg`, `018` |
| **Orange line** | this is the place for the part in your hand; small orange rings mark screws | `019`, `007` |
| **Red line** | blocked: something is in the way | `019` |
| Red / green square | goal open / done | `006`, `012`, `041` |
| Orange ring with a number | 3DMark score of this PC | `041`, `033-benchmark-result-4110.jpg` |
| Sky blue | mail, buttons of the shop PC | `027-job-mail-with-hidden-wishes.jpg` |
| Navy | money field, part cards | `037-free-build-price-list.jpg` |
| Yellow paper note | a job on this PC, with task and name | `036`, `043` |
| Calendar: green / red / orange | deliveries / bills / jobs | `024-calendar-with-rent-and-deliveries.jpg` |
| Inventory: one colour per group | tools grey, graphics red, processors yellow, boards purple, memory green, storage orange, power pink, cooling blue, other parts navy | `023-inventory-with-incompatible-stamp.jpg` |

**Trouble:** red and green do the same work in three systems and differ only in colour. For colour-blind players there is no second sign (none seen in the settings pictures or the patch notes). Ours should add a shape: tick, cross, arrow.

## 7. The interface as graphic design

- White cards with round corners, thin grey lines, a pale pattern of grey triangles; large plain letters; one coloured button per window (`003-uncle-tims-first-mail.jpg`, `004-early-job-mail-one-payment.jpg`).
- The black triangle pattern comes back in the menu, the ghosts and the later expansions: one sign for the whole family (`001-main-menu-early-access.jpg`).
- The invented system **Omega OS** has its own look: purple, orange-red omega sign, black bar (`036`, `008-virus-scanner-running.jpg`). It is a parody close enough to be understood without a lesson.
- The real programs look like the real programs: 3DMark film and result page (`026-benchmark-film-on-the-monitor.jpg`, `033`), red OCCT window (`032-gpu-tuner-and-stress-test.jpg`).
- Esports has a second, younger interface: dark plates, pink timer, a phone at the lower right (`059-esports-first-room.jpg`, `068-arena-soccar-with-turquoise-floor-lights.jpg`).
- Critics: "the UI feels clunky ... so flat and emotionless, and the desktops in particular are really rough" (N262); windows with odd proportions (N386).

## 8. Camera and movement

- First person, eye height of a standing person, a white dot in the middle (`014`). The player has no body and no hands. A PC in the hands hangs in front of the camera.
- At the bench the camera leaves the head and circles the case: hold and turn, wheel to come nearer; it cannot look at everything from below (N262).
- The field of view on the pictures is wide: benches at the edge are stretched (`039`, `053-christmas-workshop.jpg`).
- Complaints: walking is jerky, even at a steady 60 pictures a second (ComputerBase); 12 late negative reviews describe the same fault, walking gets slow and choppy after a level or on the second day (N799, N975 and others). One player stopped because edges are not smoothed: "I cannot stand all the jaggies everywhere", with a warning about migraine (N295, October 2020). PCGamingWiki still marks edge smoothing as missing and names only a workaround.

## 9. Animation and effects

| Event | What is seen | See |
|---|---|---|
| Part goes in | after the click it slides into its place by itself; the picture shows a card half way | `020-graphics-card-slides-in.jpg` |
| Screw | button held down until it is in; small orange rings mark the screws | `007` |
| Lever | click on "Close", the lever goes down | `018` |
| Cable | hold on the plug, then click the marked socket; the cable follows in a curve | `021-plugging-the-rear-cables.jpg` |
| Thermal paste | one drop, put on by a click; no spreading, no wiping (N869) | |
| Air can | one can cleans the whole PC (N869); a French fan misses the "pshiiiit" and flying dust (P31) | `006` |
| Switching on | fans begin to turn, lights rise, purple screen | `036` |
| Failure | blue screen or no start; no picture or patch note shows smoke, sparks or a burnt part; two reviews speak of smoke, which may be a manner of speaking: "the magical blue smoke" after too much core voltage (N366), and a joke about smoke and sparks (P641) | |
| Match won | two fountains of sparks, a cup | `070-victory-with-sparks.jpg` |
| Cold fog | slow white mist at the gas tanks | `081-break-glass-hammer-and-cold-fog.jpg` |

Speed and easing of these movements could not be measured, since no videos were loaded.

**What is missing for the eye:** visible faults. A broken part gives no sign on its surface (guess from pictures and reviews; the inventory names it as broken once it is out, P68), so finding the fault is only trying out (see 09, points on simple diagnosis). Smoke, a bulged part or a burnt edge would turn it into looking.

## 10. The other rooms as mood boards

Each is one clear idea in light, colour and one large eye-catcher. This is a strong recipe for shops that the player can unlock.

| Room | Colours | Shapes and materials | Eye-catcher | See |
|---|---|---|---|---|
| Executive Suite (free) | red-brown wood, cream marble, yellow lamps | long smooth walls, thick slab | flower painting in spotlight | `050-executive-suite-bench.jpg`, `036` |
| Open-plan suite (free) | grey concrete, brick, black steel | pipes, large hall | table football, arcade machine; a black wall with flat shapes of PC parts in purple, pink, orange and yellow | `051-open-plan-office-wide.jpg`, `052-bean-bags-and-pinboard.jpg`, `099-open-plan-suite-part-shape-wall.jpg` |
| Overclockers UK | dark grey, copper light, steel | factory lamps with visible wire, tool wall | cold tanks, toy giraffe on the shelf | `080-brick-workshop-with-cold-tanks.jpg`, `082-shop-counter-in-blue.jpg` |
| Razer | black, poison green | smooth panels, light lines | neon sign, toast with the brand sign | `087-razer-room-black-and-green.jpg`, `088` |
| NZXT | white furniture, violet ceiling and beams | many round violet lamps, air ducts, plain tables | a man-high violet ring block, an enlarged small product of the maker (guess) | `083-white-and-purple-showroom.jpg` |
| ROG | grey-blue, red | cut triangles in ceiling and walls | room made of screens | `084-rog-room-with-triangle-ceiling.jpg`, `085-room-made-of-screens.jpg`, `086-neon-wardrobe.jpg` |
| AORUS | teal-black, turquoise, orange lines | round lab, hexagon floor plates | a robot with wings, several times as tall as a person, behind a rail | `078-robot-lab-wide.jpg`, `079-winged-robot-close.jpg` |
| EVGA | black, turquoise, magenta | hexagons, stage steps, coloured beams | glowing honeycomb floor, giant screen | `076-stage-workshop-with-hexagons.jpg`, `077` |
| Fractal | light oak, off-white, garden green | glass walls, black steel, roof beams | the garden with tree shade on the wall; fireplace | `073-garden-studio-inside.jpg`, `074-garden-studio-fireplace.jpg`, `075-garden-studio-from-outside.jpg` |
| IT offices | peach light, pale birch, brick; the loft: concrete, black steel | shelves, rugs, plants, high windows, fresh green trees outside | patterned bean bag, blue slide | `056`, `057-irratech-bright-workshop.jpg`, `058-irratech-loft-with-slide.jpg` |
| Esports garage | brown plasterboard with white filler, neon tube | unfinished walls | sponsor posters on a building site | `059` |
| Esports team room | dark blue, violet | triangle lamps | | `064-esports-second-room.jpg` |
| Arena | black, one light colour per match (red, turquoise) | steel trusses, rows of empty chairs | giant ball under the roof | `067-arena-with-red-beams.jpg`, `068` |
| Backstage | dark grey brick and curtain, a touch of red light | ladders on the wall, flight cases with stickers, red barrier band | screen with countdown, ON AIR lamp | `065-backstage-with-countdown.jpg`, `069-on-air-sign-during-the-match.jpg` |

The latest rooms (Fractal, IT offices) have true sunlight patches, soft shadows and far better plants than the base room; the engine could always do more than the main room showed (guess).

**A weakness of the arena:** hundreds of empty chairs. The player works there before the match and is sent behind the stage while it runs (`069`), so the great moment is a sign on a wall. Without people it feels like a rehearsal.

**Seasons:** at Christmas and Halloween the main room is decorated: tree, fairy lights, paper snowflakes, presents with circuit patterns, a wreath in the corridor, and the whole picture is turned warm and oversaturated (`053`, `054-christmas-shelf-and-presents.jpg`, `055-decorated-corridor-with-shop-sign.jpg`). One player who even returned the game still lists these decorations among the good things (N791). They can be switched on and off with toys on the toolbox (Steam news 2019-10-28).

## 11. The PCs themselves as beauty

The end picture of the game is not the room but a finished PC: colour-matched, lit, turned slowly.

- One colour through everything is the rule of the prettiest builds: `044` purple in white, `045` red on black, `047-orange-theme-build.jpg`, `048-white-light-build-near-the-window.jpg`.
- Strange cases give the screen variety: X shape, three arms, drawn monsters, a factory town (`039`, `038-strange-three-armed-case.jpg`, `089-dinosaur-case.jpg`, `090-split-monster-case.jpg`, `091-factory-town-case.jpg`, `092-mountain-plane-case.jpg`).
- Light programs set colour, breathing, rainbow and speed (`025`).
- What fans still wish: paint, stickers, a place to show builds, better glass. The second part added paint, stickers and photo prints (see `10-similar-games.md`).

## 12. Weather, time, life

- There is no weather. The main room has no view: blinds or plain white behind the window. Only the Fractal house (garden, sky) and the largest IT office (trees) look out.
- In the main career days change by the calendar; the light in the room does not tell the hour (pictures always show the same low sun or lamp light; guess).
- Nothing lives: no fly, no neighbour, no car outside. The IT Expansion adds a tablet and other rooms but still no faces.

## 13. Performance

| Fact | Source |
|---|---|
| Minimum: Intel Core i5-2500K or AMD Athlon X4 740, 4 GB memory, GeForce GTX 660 or Radeon R9 285 with 2 GB, DirectX 9.0c, 30 GB of disk; no recommended PC is named | Steam store, 2026-12-25 |
| Highest rate: 200 pictures a second | PCGamingWiki |
| 96 of 995 negative reviews name performance: heavy fan noise on strong cards, drops with some cases, choppy walking | our count |
| One player tried five cards from GTX 1650 to RTX 2080, 1080p, lowest settings: load stayed high "like a mad dog", hot spot above 90 degrees, loud fans | N386, translated from Chinese |
| "Some cases and components cause major frame stutters" | N217, 614 hours |
| Switch: slow and shaky in tests | critics, see `12-sources.md` |

A cap as high as 200 pictures a second lets a quiet room load a graphics card like a shooter; a patch of 19 April 2018 already tried to stop cards from being "pushed the max" (Steam news). This explains most fan complaints (guess). **For us: a cap of 60 by default, less when nothing moves.**

## 14. What looks dated in 2026

1. Dark, shadowless inside of the case.
2. Jagged thin edges: wires, grilles, screws.
3. One room for the whole main career, no view outside.
4. Film grain that is on by itself (N577).
5. Flat grey windows with small type.
6. No hands and no people in the rooms, no faces in the story mails of the shop.
7. Glow without limits.

Opinions stay split: "The visuals are great for the type of game it is" (P272) and "The graphics are functional and do their job effectively" (P637) against "bland and uninspired visuals" (N703). Only few reviews are about looks at all, on either side: for this game exactness counts more than beauty.

## 15. What an artist should take along

- Put 80 % of the work into the things under the hands. The room may be simple.
- One signature surface (the violet grid mat) ties every screenshot together.
- Ghosts for later purchases, paper notes for jobs, coloured outlines for actions: three cheap signs that explain the whole game without text.
- One room = one light idea + one eye-catcher.
- Show state on the object: dust, burnt marks, loose screws, a lamp.
- People cost much, but traces of people cost little. Use both: a counter with a customer's hands and voice, and mugs and notes elsewhere.
