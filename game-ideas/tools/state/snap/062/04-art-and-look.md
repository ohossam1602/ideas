# Donut County: Art and look

Picture names refer to the folder `images/`. Statements without a source are our own look at these 100 pictures. Colour codes are read by eye from the pictures and are only approximate.

## 1. The style in one paragraph

A toy landscape made of folded paper: low, faceted 3D shapes, filled with flat, slightly dusty colours, without outlines and almost without textures. Everything looks as if a child could lift it with two fingers, which is exactly what the game needs, because everything has to tip into a hole. The model is Southern California: long shadows, pale sky, red rock, palms, motorway bends, a roadside shop in the shape of its goods (`007-donut-shop-overview.jpg`, `050-beach-lot-c-wide.jpg`). Impulse Gamer called it a "Saturday morning cartoon"; a Chinese player describes the palette as many colours, low saturation, no outlines (P532).

## 2. The developer's rules (Game Developer, 14 Sep 2018)

1. **No textures.** Colour areas are cut into the model itself: the stripe on a pot is a ring of polygons (`029-potters-rock-pot-breaks.jpg`).
2. **At most four colours per object,** except for really large ones.
3. **Four roles:** light, middle, dark, accent. Models were built in black and white with these four materials, then coloured inside the engine, scene by scene, so that the same crate fits the desert, the forest and the laboratory.

Exception: dusty scenes get a dry-brush haze over the whole picture (`039-ranger-station-searchlight-and-snakes.jpg`).

**The price of it** (a drawback, not a rule): four separate materials let him tune each colour by hand in the engine, but "each material is a draw call so it's not that efficient". He could have baked the colours into textures or vertex colours afterwards; the shaders are simple and he liked the convenience, so he left it, though "it could be optimized further". The no-texture rule was also how one person could model almost everything in the game: "I needed a process that scales".

## 3. Shapes and proportions

| Rule | Example |
|---|---|
| Round things are visibly many-sided: 8 to 16 corners | tennis ball, tyre, water wheel in `073-raccoon-lagoon-flume-and-balloon-machine.jpg` |
| Silhouette first: each thing is readable at the size of a thumbnail | tokens of the Trashopedia are pure black shapes and still clear (`034-trashopedia-bucket.jpg`) |
| Everyday things are exact, buildings are jokes | milk crate, folding chair and scooter are true to life; houses are a carrot, a cooking pot, a dustbin, a coffee mug, an owl (`045`, `066`, `053`, `008`, `040`) |
| Scale is bent for play | a donut sign bigger than a house, a giant hen beside the barn (`060-chicken-barn-big-hole-and-statue.jpg`), mugs as large as a stool (`073`) |
| Slight crookedness | roofs, planks and doors are never quite straight |
| Few props, used often | grass blades in pairs, round cactus with a yellow star, black milk crate, brick with three holes, mug with "DC", traffic cone: they return in nearly every level and tell the player at once how heavy a thing is |

## 4. Colour

Each place has one ground colour, one main colour and one loud accent. The accent sits on what matters for play.

| Place | Ground | Main | Accent | Sky | Picture |
|---|---|---|---|---|---|
| Mira's House | yellow-green #CFCD5E with sand patches | white, tile red | pure yellow letters #FFF931, blue scooter | cream | `014-first-hole-swallows-title-letters.jpg` |
| Potter's Rock | sand #E3B888 and #D9AC6E | brick rock #B06757, grey hut | pots #D66A4A with yellow and green band | (ground fills the picture) | `029-potters-rock-pot-breaks.jpg` |
| Ranger Station | dry straw #BDAA75 | orange rock, wood | lamp light, green snake | turquoise to pink, violet hills | `039-ranger-station-searchlight-and-snakes.jpg` |
| Joshua Tree | dull brick red #A04A4C | grey-green caravan | flames in orange and yellow | dark blue #2E3C66 | `049-joshua-tree-pillar-of-fire.jpg` |
| Beach Lot C | asphalt brown #A7967F | red cliff #B15948 | orange rocket, green bombs | sea blue #62B0C9 | `051-beach-lot-c-firework-shot.jpg` |
| Gecko Park | mustard lawn | pale grey house | pink flamingos, red lounger | orange | `055-gecko-park-fan-falls-coco-sleeps.jpg` |
| Honey Nut Forest | moss #4C4E33 | brown-violet dark #3F2A2B | glowing honey #F7BE1A | none | `063-honey-nut-forest-start.jpg` |
| Raccoon Lagoon | mauve paving, two greens | blue and white castle | pink trees #FF93F2 | violet to pink | `072-raccoon-lagoon-wide.jpg` |
| Headquarters | white tiles | pale grey, violet stripes | red and blue doors, mint green tube | none | `076-raccoon-headquarters-corridor.jpg` |
| Underground | blue-black | dark plum | fire yellow | black | `020-campfire-with-all-residents.jpg` |

Two habits worth copying as a method: pink belongs to the donut, so the sign is found in every picture; and enemies of the peace (raccoons, machines) wear violet.

## 5. Light and shadow

- **One soft contact shadow** under each thing, blurred, a bit bigger than the object. It says "stands here" and, below gulls and frogs, "aim here" (`051-beach-lot-c-firework-shot.jpg`).
- **Shading by facet,** not by gradient: every face has one tone.
- **Time of day changes from level to level:** morning, noon, dusk, night. Skies are a gradient or three to four flat bands (`042-riverbed-start.jpg`).
- **Light as an event:** searchlight cone with flare (`039`), half circle of the flashlight that cuts the room in two (`070-abandoned-house-flashlight.jpg`), light shafts that fall through the hole onto the campfire (`019-999-feet-below-overview.jpg`).
- **Out-of-focus** foreground and far background in many views give the feeling of a model railway.
- **Two light colours in a black room:** orange through the blinds behind, turquoise from screens beside, a tiny king between them (`099-trash-kings-office-in-full.jpg`).

## 6. The hole

An ellipse with a lighter rim; inside, the ground colour runs down into darkness (`014`, `029`, `060`). No teeth, no glow, no outline. What sticks out of it carries all the comedy: a snake's tail (`041-ranger-station-snake-tail-tool.jpg`), a carrot (`046-hopper-springs-rabbit-and-carrot.jpg`), a pot that does not fit (`030-potters-rock-big-pot-stuck-in-hole.jpg`). Full of water or soup it becomes a flat bright disc (`044-riverbed-hole-full-of-water.jpg`, `068-cat-soup-kitchen-soup-in-the-hole.jpg`).

## 7. How people and animals are built

- **Heads are big, bodies pear-shaped, legs thin.** Eyes are simple slits, dots or white wedges with a dark line; mouths are often only a small line. Mood comes from the tilt of the head and the pose.
- **One clear sign per person:** Helen's yellow ranger hat, Coco's blue shirt and glasses, Morsel's helmet of brown hair, Possum's black hood and rucksack, the yellow scarves of Salt and Pepper, Mira's ribbon and pink shirt (`020`, `022-helen-the-ranger-at-the-campfire.jpg`, `051`), the police chief's black cap (`093-police-chief-on-the-castle-balcony.jpg`), round sunglasses and black ears in the barn (`091-jellybean-in-the-barn.jpg`), the beekeeper's veil (`095-bearclaw-with-frog-and-hive.jpg`), a tiny crooked crown on the Trash King (`100-trash-king-on-his-heap.jpg`).
- **Mira is drawn in the same simple way as the animals** but taller, with torn trousers and white shoes; she never looks like a visitor from another game (`005-main-menu-after-progress-french.jpg`).
- **BK is close to a real raccoon** in shape, with a violet scarf; the joke is what he does with it: on his back with a tablet, feet in the air, or on the toilet (`017-bk-on-the-toilet-with-tablet.jpg`).
- **Weak side:** people hold one pose and keep it while falling (`059-gecko-park-coco-falls-with-lounger.jpg`). Players call them wooden (N215, 40 helpful votes; N307), and Game Informer writes that they "don't move much".

## 8. How places are built

A place is a small round stage, cut off by rock, fence, road or forest, with the house at the back and small things in front. Behind it two or three flat layers (hills, towers, sky) show the next places of the county, so everything seems to lie side by side. The owner is always in view, usually in a window (`045-hopper-springs-start.jpg`, `051`). What lies in the yard is a portrait: clay and crates for Potter, books, radio and washing line for Coco, police photos and strings for Possum. Esposito: "the stuff someone keeps around tends to say a lot" about them (PSU, 30 Nov 2018).

**Seen from far, the county is one model.** From the balloon and from high above it is a flat plate with a grid of orange streets, dots of light and round dark holes, behind it the hill with the word RACCOON (`096-above-donut-county-balloon-ride.jpg`, `097-county-with-all-its-holes-from-the-air.jpg`). The holes show in one view how much has been taken (guess: they stand for the deliveries). The headquarters is a real kind of building, an observatory, turned into a dustbin by one handle on each dome (`098-headquarters-outside-at-sunset.jpg`).

## 9. Camera and framing

Fixed, slanted from above, about 40 to 50 degrees (estimate), near enough that one chair fills a hand's breadth. The game itself moves on to the next stage or pulls back when the hole has become big: compare `051` with `050`. At the end of a level the last big thing falls in a wide shot (`061-chicken-barn-is-swallowed.jpg`). Story scenes use film bars, close-ups and even manga speed lines (`026-coyote-with-speed-lines.jpg`). Because the eye stays above and still, a player with motion sickness could play it (P170).

## 10. Animation and effects

| What | How it is drawn |
|---|---|
| Falling | tilt, slip, short bounce at the rim, quick drop; big things are speeded up (see `01-gameplay.md`, section 7) |
| Smoke and dust | groups of cream circles (`014`, `029`) |
| Fire | stacked triangles in three oranges that rise and shrink (`049`) |
| Water, honey | flat ellipses; splashes as round drops |
| Bees, dust in the air | white or grey dots (`063`) |
| Explosion, tornado | see-through strips with a dot pattern, triangle splinters, speed lines (`083-headquarters-destroyed-by-tornado.jpg`) |
| Heat | a darker, see-through column over the hole (`031-potters-rock-kiln-heats-the-balloon.jpg`) |
| Reward screen | the last thing swallowed falls endlessly behind the text (`032-great-delivery-xp-and-rank.jpg`) |
| Weather | hardly any; dust haze at the Ranger Station, petals in Raccoon Lagoon |

The best single animation named by a critic: BK on his back in the shop, feet waggling, tapping on his screen (PC Gamer).

## 11. Lettering and interface

Fat, soft, old-fashioned serif letters for titles and for the mock greeting card with its drooping flower (`103-have-a-garbage-day-card.jpg`), a rounded hand for speech with letters that dance slightly, black boxes with cut corners, one colour per speaker (`021-campfire-dialogue-box-bk.jpg`, `024-mira-close-up-in-capitals.jpg`). Level cards look like postcards with a wavy sunset band and a small donut (`010-title-card-miras-house.jpg`). Everything that belongs to the raccoon app is louder: pure red, blue, yellow on white (`038-level-select-french.jpg`).

## 12. How the look carries mood

| Mood | Means | Picture |
|---|---|---|
| Innocent | pale yellow, round letters, a goose | `014` |
| Small worry | dusk, one lamp, many slim snakes | `039` |
| Beauty just before the end | violet sky, blossoms, castle | `072` |
| Guilt, closeness | darkness, one fire, everybody in a circle | `020` |
| Cold | white tiles, straight lines, numbers on doors | `076` |
| Triumph | salmon sky, giant sign, everything flies up | `083` |
| After the storm | warm evening, plasters on the donut, people carrying planks | `084-aftermath-drone-flight-with-credits.jpg` |
| Greed, the boss at home | black hall, striped orange windows, a heap of junk as throne | `099-trash-kings-office-in-full.jpg` |

An empty yard at the end of each level is itself a picture: the calmer it looks, the worse you have been.

## 13. Technical quality

- Runs on very weak machines (Steam asks for a Core2 Duo and 2 GB); "Perfect performance" (Windows Central); good on Steam Deck (P725, P807).
- Looks the same on Mac and iPhone (App Store story). 4K on Xbox (shop page).
- No switches for dark corners, sync or background blur (P357).
- Bugs you see: things hanging in the air (N373), things stuck in each other (N540), a level title that stays on the picture in the Chinese version (P850).

## 14. What looks dated or weak

1. Flat colours make depth hard to judge: where exactly is the rim, does this fit? (PlayStation LifeStyle; also `09`, point 12.)
2. Stiff people in a world where every crate is alive.
3. Low-poly without texture was fresh in 2014, common in 2018 and is a free asset style today; what still stands out is the choice of things, not the shading (own opinion).
4. Interiors of the headquarters are emptier and colder than the yards; one player found the last level stunning to look at and "incredibly boring" to play (P516).

## 15. Checklist for our artists

- One ground, one main, one accent colour per place; the accent marks what you can use.
- Four tones per object, silhouette readable in black.
- A house that is a joke, things around it that are true.
- Shadow as aiming aid. A clear rim on the hole.
- Give each living thing three states: calm, notices, falls. This is the cheapest visible step beyond Donut County.
- Our own world, shapes and signs: no raccoons, donuts, mugs or Los Angeles.
