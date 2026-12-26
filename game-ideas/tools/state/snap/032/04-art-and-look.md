# Kebab Chefs! Restaurant Simulator: art and look

All file names stand in `images/`. Colours were measured on the pictures of this folder (main colours after leaving out the edges with the display), so they are right for the picture, not taken from the game's files. "Guess" marks what I could not prove.

## 1. The look in five sentences

1. Friendly cartoon people with big heads live in an almost realistic, slightly worn Istanbul neighbourhood.
2. Shapes are simple and round, materials are soft and a little glossy, outlines are not drawn.
3. Inside everything glows in orange, brown and red; outside the walls are grey, ochre and dull red under a pale blue sky; at night the town turns deep blue with warm islands of light.
4. The food is the hero: bigger, cleaner and more colourful than anything around it.
5. The rooms are filled by the player, so the same house can look like a poor grill room, a palace, a jungle or a toy shop.

## 2. Shapes and proportions

| Thing | How it is built | Picture |
|---|---|---|
| People | Four and a half to five heads tall (measured). Large round head, thin neck, narrow shoulders, big hands, big shoes | `001-day-1-street-family-heirloom-quest.jpg`, `077-three-cooks-render.jpg` |
| Faces | Large eyes with coloured iris, thick simple eyebrows, small mouth, smooth skin without pores; hair and beards are single solid shapes with a few carved lines | `041-waiter-selfie-with-guest-and-kebab.jpg`, `037-waiter-with-task-icons-and-plates.jpg` |
| Houses | Realistic height, three to four floors, simple boxes with real details: bay windows, iron balconies, air-conditioning boxes, crumbling plaster at the foot | `001-day-1-street-family-heirloom-quest.jpg`, `008-main-street-by-day-bank-and-greengrocer.jpg` |
| Cars | Real-looking saloon and hatchback of the 1970s and 1980s with a Turkish number plate that begins with 34, the number of Istanbul | `001-day-1-street-family-heirloom-quest.jpg`, `011-parking-lot-at-night-old-cars.jpg` |
| Kitchen things | True shape, but thicker: fat handles, rounded edges, few screws | `055-large-kitchen-from-above-blue-tiles.jpg`, `072-bakery-new-items-board.jpg` |
| Food | About one fifth larger than real beside the plate (guess), three to five large parts per dish, clear silhouette | `029-finished-dishes-on-a-table.jpg` |

**Mix to note:** cars, walls and tools are nearly real, people are toys. That is cheap to build and funny, but it is also the reason why some players call the look uneven ("the graphics looks terrible for its artstyle, the animation is scuffed", N1036).

## 3. Colours

| Place | Main colours (measured) | Feeling | Picture |
|---|---|---|---|
| Street, day | asphalt `#A88A6B`, plaster `#BB9B74`, shade `#3F322C`, sky and white `#E4DECA` | dusty, sunny, southern | `001-day-1-street-family-heirloom-quest.jpg` |
| Square, day, 1.0 | `#A38678`, `#9C8073`, tree green `#3B5044`, dark red `#69514B` | calmer and a little pink | `007-plaza-by-day-market-and-house-for-sale.jpg` |
| Main street, day | sky `#C0DAFC`, clouds `#F7EAF9`, brick `#904F4C` | wide, clean | `008-main-street-by-day-bank-and-greengrocer.jpg` |
| Street, night | `#1B293E`, `#2C2027`, `#1F2231` with lamp cones in yellow | quiet, safe, lonely | `009-street-corner-at-night-greengrocer-graffiti.jpg`, `010-butcher-shop-at-night.jpg` |
| First restaurant | brick `#A55D2F`, `#863B15`, wood `#934E25`, table top `#B18558` | warm, poor, honest | `003-first-restaurant-guests-with-green-smileys.jpg` |
| Grill close view | coal `#4F2B18`, ember `#933B1D`, wood `#D5996B`, `#E2B68E` | hot, tasty | `016-charcoal-grill-with-skewers-and-smoke.jpg` |
| Late dark restaurant | `#38261C`, `#4A3224`, `#211812` | rich, evening | `053-late-restaurant-carpets-and-iron-stove.jpg` |
| The Studio | wood `#D2815E`, brick `#843428`, dark `#301A23`, violet skylight | television show | `062-the-studio-competition-hall.jpg` |
| Paris, day | stone `#BFA8A9`, paving `#9D959D`, slate `#617276`, shop green | cool, fine | `065-paris-cafe-terrace-by-day.jpg` |
| Paris, night | `#162422`, `#2D354B`, `#4E4857` and one golden tower | postcard | `066-paris-cafe-at-night.jpg` |
| Bakery inside | `#BF956D`, `#A3835B`, `#644A2B`, green stripes | cream and coffee | `067-bakery-interior-counters.jpg` |

Numbers that help: rooms are strongly coloured (saturation 0.7 to 0.8 in the pictures of the first restaurant and of the döner cutting), streets are pale (0.3 to 0.4). So the player walks from a grey outside world into an orange inside world. That contrast sells the restaurant.

**Signal colours**, always the same: green = good, fits, satisfied; yellow = impatient, chosen, star; red = angry, closed, remove; cyan = this thing is under your hand.

## 4. Light

- **Day:** one soft sun from the side, long soft shadows on the paving, light mist that turns the skyline pale blue (`001-day-1-street-family-heirloom-quest.jpg`).
- **Night:** dark blue sky with stars; every street lamp has a visible yellow cone; windows are plain bright rectangles; each shop has its own light: violet in the butcher's (`010-butcher-shop-at-night.jpg`), warm white at the greengrocer's.
- **Inside:** neon tubes in the first room, flat and even (`003-first-restaurant-guests-with-green-smileys.jpg`). Later the player buys lamps, candles, fairy lights and fires. The best rooms use many small lamps and little ceiling light (`053-late-restaurant-carpets-and-iron-stove.jpg`, `056-fireplace-corner-with-paintings.jpg`).
- **Garden:** warm string lamps against dark green, the prettiest night picture of the game (`059-garden-at-night-with-warm-lamps.jpg`, `060-garden-from-above-at-night.jpg`).
- A soft shine lies over bright things (bloom). Together with the orange filter white plates look cream (`029-finished-dishes-on-a-table.jpg`). One player could not switch the motion blur off (N526).

## 5. Materials and detail

- Wood with large grain, brick with light joints, hexagon and square tiles, patterned carpets, brushed steel, white marble. Surfaces are photographs or paintings made simple, not flat colour.
- Detail sits where the player looks for a long time: grill rim with a pressed honeycomb pattern, wooden skewer handles with two rivets, plate cabinet with standing plates (`016-charcoal-grill-with-skewers-and-smoke.jpg`, `023-industrial-kitchen-fryer-and-plate-cabinets.jpg`).
- Detail is saved where he only walks: far houses are pale boxes, trees are rounded green clouds, many windows are painted black.
- Signs of a real life: cracked asphalt, cardboard on the ground, striped posts, power lines, graffiti, whitewashed tree trunks (`009-street-corner-at-night-greengrocer-graffiti.jpg`, `011-parking-lot-at-night-old-cars.jpg`).

## 6. Food, the strongest part

| Trick | Example |
|---|---|
| Few, large, clearly cut parts | Lamb chops: two chops, three potatoes, one green pepper (`029-finished-dishes-on-a-table.jpg`) |
| One strong colour against white | Red minced meat, green parsley on white china (`030-plates-with-kebab-and-chicken-legs.jpg`) |
| Raw and done differ in colour AND shine | Raw is pink, wet, marbled; done is brown with darker grill lines or a golden crust (`021-microwave-fryer-and-fried-chicken.jpg`) |
| Own plate for each kind | White oval, bowl with green ring, wooden pizza board, small loaf tray (`029-finished-dishes-on-a-table.jpg`) |
| Mass | Glass cases with dozens of cakes, a fridge full of skewers (`031-glass-cases-full-of-desserts.jpg`, `025-glass-fridge-with-skewers-and-meat.jpg`) |
| Rot | Grey-green lumps, no shape, black flies (`026-rotten-food-with-flies.jpg`) |

Players: "Food and dishes graphics are good, the dishes you cook look beautiful" (N460). A Turkish player writes that the meat makes him hungry; he went out and ate a real kebab (P929). Weak: soups. Onion and lamb soup look like water (P317), a thick mushroom soup on the card is a violet liquid in the bowl (P467).

## 7. Camera

- First person at eye height, only the forearm and the held thing are visible. In build mode the hand holds a hammer, for wallpaper a brush (`048-build-mode-table-with-green-outline.jpg`, `049-wallpaper-brush-on-one-wall-piece.jpg`): the tool tells the mode.
- Other players are seen as whole figures with their funny clothes (`019-cook-from-behind-at-electric-grill.jpg`).
- Photo mode lets the camera fly, also above the roof (`050-photo-mode-over-a-busy-restaurant.jpg`, `061-big-restaurant-and-garden-from-above-by-day.jpg`).
- Building works only in first person; which makes ceiling and wall decorating annoying (P97).

## 8. Movement

- Walking guests look stiff and robotic (N460), spin on the spot (N1054) and walk through counters and walls (N295).
- Eating: cut, fork to the mouth, "Mmh!". In close view the fork goes to the eye (N295).
- Spit: meat falls in thin slices while a ring fills (`017-doner-cutting-with-progress-ring.jpg`).
- Hands: the cutting animation is short and rhythmic; it is shown as progress because a perk makes it faster.
- Emotes since 1.0: from a thumb up to acrobatics (Steam news, 2026-04-17).
- Physics can go wrong: something held in the hand could fling the player across the map (N1004; one cause, a bowl of flour in the left hand, was fixed on 2026-06-24, news).

## 9. Effects

| Effect | Looks like | Tells |
|---|---|---|
| Smoke | Thick white columns above each piece (`016-charcoal-grill-with-skewers-and-smoke.jpg`) | This piece is on the fire |
| Embers | Red, orange and yellow glow between black coal, small sparks (`084-promo-three-friends-behind-the-grill.jpg`) | The grill is lit |
| Frying | Bubbles, steam, red and green lamp (`022-industrial-fryer-three-baskets.jpg`) | Working |
| Steam over a dish | Thin, white, rising (`032-serving-counters-with-rating-cards.jpg`) | Still hot |
| Cold mist | In front of open fridges since 2024-02-02 (Steam news) | Cold |
| Dirt | Dark stains, bags and boxes on the floor (`038-two-waiters-mopping-a-dirty-room.jpg`) | Work to do |
| Money | "+24.0" floats up from the table (`058-garden-with-holiday-decoration-day-321.jpg`) | Paid |
| Outline | Cyan on the touched thing, orange on the aimed counter, green on furniture that fits | You can act here |
| Ghost | Green see-through copy of the held thing (`071-to-go-shelf-with-green-ghost-box.jpg`) | It will stand exactly here |
| Flame pin | An orange pin with a flame stays visible through a dark, far room over a cooking station (`090-dark-dining-room-with-flame-pin.jpg`) | Food is ready there (lawod) |
| Wish to pay | A raised hand, a bubble with a raised finger and a group icon (`094-two-guests-with-raised-hands-want-to-pay.jpg`) | Come and collect |
| Spicy | A special effect on whoever eats something hot (N339) | Joke and feedback in one |
| Drunk | Blurred, swaying picture | **Not for ours** |

## 10. Weather and seasons

- Early access: always the same clear day and clear night. Snow came only for Christmas 2024 (Steam news, 2024-12-24).
- Since 1.0 four seasons change trees, ground and light: green summer, yellow and orange tree crowns in autumn (visible in `007-plaza-by-day-market-and-house-for-sale.jpg` behind the square). Snow in winter, with a giant lit tree, a snowman and lanterns on the square at Christmas (`086-winter-square-with-giant-tree-and-snowman.jpg`). No rain was found in any source.

## 11. People

**Animals and costumes** add much life for little work: a cat asleep under a table (`096-cat-under-a-table-at-closing-time.jpg`), one guest with a pumpkin for a head in autumn (`097-guest-with-pumpkin-head-in-autumn.jpg`).

**Guests** are the same few bodies in many clothes: basketball shirts with numbers, jeans with braces, suits, a fez, straw hats, flat caps, sunglasses with heart shape, dyed hair (`036-garden-guests-with-order-bubbles.jpg`, `013-big-restaurant-front-with-queue.jpg`). Ages: only adults were seen in the pictures. They differ by clothes and hair, not by face; one player wishes for more choice when building a figure and finds the clothes odd (P229).

**Not for ours:** some women wear skin-tight or bikini-like tops and very short trousers (`065-paris-cafe-terrace-by-day.jpg`, `003-first-restaurant-guests-with-green-smileys.jpg`). Clean replacement: loose summer dresses, tunics, headscarves, dungarees, wide trousers, sun hats; they also give better silhouettes.

**Staff:** waiters have a white shirt or a red waistcoat, a name in white letters above the head and round blue job pictures (`037-waiter-with-task-icons-and-plates.jpg`).

**Gourmets** follow a strict recipe: one theme, one main colour, one object, one pose (`078-gourmet-juan-render.jpg`, `079-gourmet-elena-render.jpg`, `080-gourmet-anton-render.jpg`, `081-gourmet-abby-render.jpg`). Juan is fire, sombrero and orange; Elena is candy, pink glasses and a phone; Anton is brown wool, a moustache and a painted sky; Abby is leaves, red hair and a robin; Tony is a bald man with grey beard and a vest in front of a brick oven. Everybody can be drawn from memory. The price is that they are national and social clichés.

## 12. Places and their mood

| Place | Mood | Picture |
|---|---|---|
| Parking lot and square | Small, known by heart after one day, a bit shabby, friendly | `007-plaza-by-day-market-and-house-for-sale.jpg` |
| Shops | One strong colour and one big sign each: red butcher, blue market, green greengrocer; in 1.0 a yellow-green GROCERY STORE and a red wooden ASIAN MARKET | `010-butcher-shop-at-night.jpg`, `085-new-square-with-asian-market-from-a-roof.jpg` |
| Square since 1.0 | Long blue pools, lawns, benches and pink trees: a calm middle between the busy fronts | `085-new-square-with-asian-market-from-a-roof.jpg` |
| First restaurant | Bare brick, wooden windows, too much empty space | `003-first-restaurant-guests-with-green-smileys.jpg` |
| Large restaurant | White stone, red roof, tall windows, garden; an empty stage for ideas | `061-big-restaurant-and-garden-from-above-by-day.jpg` |
| Own flat | Small, private, silly presents | `015-player-flat-decorated.jpg` |
| Pub | Warm red room full of tin signs, drum kit, dartboard, beer taps. **Not for ours**, except as a tea house | `088-pub-inside-drums-and-dartboard.jpg`, its giant mug on the street in `087-street-with-wooden-houses-and-pub-sign.jpg` |
| The Studio | Symmetry, high roof, one huge clock in the middle | `062-the-studio-competition-hall.jpg` |
| Paris | Grey stone, flower boxes, river, tower | `065-paris-cafe-terrace-by-day.jpg` |
| Rivals quarter | Equal toy boxes in blue and red | `075-rivals-red-restaurant.jpg`, `074-rivals-mode-title-picture.jpg` |

## 13. What players build

- **Theme rooms:** golden palace, jungle with plant screens, heart room, medieval hall (`054-large-restaurant-from-above-orange.jpg`, `037-waiter-with-task-icons-and-plates.jpg`).
- **Work islands:** kitchen in the middle, counters around it, guests outside (`055-large-kitchen-from-above-blue-tiles.jpg`).
- **Zones** by carpet, floor tile and lamp, because no walls can be built.
- **Gardens** with pond, trellis, tree trunk tables and a giant leaf as a roof (`057-garden-with-pond-and-giant-leaf-roof.jpg`).
- Problem: patterns fight each other. Strong wallpaper, strong carpet and strong tiles together give a restless picture. The game offers no colour help.

## 14. Title pictures

- First years: a flying yellow van, a huge tomato, cooks in the air: speed and nonsense (`082-key-art-yellow-van.jpg`).
- 1.0: a drawn picture with thick lines, a burning stove, two shocked cooks and a tired guest (`083-key-art-burning-stove.jpg`). It sells laughing together, not cooking. It is drawn in another style than the game.
- Logo: a döner cone in flames with crossed knives, drawn in thick black lines; it hangs large in The Studio (`062-the-studio-competition-hall.jpg`).

## 15. Speed of the picture

- Developer's minimum is modest: GTX 680 and 4 GB memory, better GTX 770 and 8 GB (Steam). In small rooms that fits: "Not harsh on my PC" (P161).
- Large crowds of guests cost most (P271, N289). Stutter and frame drops are still reported after 1.0 (N1021).
- The game keeps full load when it is in the background (P97).

## 16. What looks weak or old

| Weak | Why | Source |
|---|---|---|
| Guests' faces and movement | Look like an old life simulation ("die sims 1 grafik", N432), stiff animation | N432, N1036, P206 |
| Clothes | Belly, nose and beard cut through them when the body is changed | N6, N120 |
| Soups and sauces | Flat coloured water | P317, P467 |
| Things in things | Food in walls, plates in the air, hands through cups | N295, N1004 |
| Town | Thin town life before 1.0: "La ville manque d'ambiance" (translated: the town lacks atmosphere) | N43 |
| Two interface styles | Old brown and gold boxes were replaced by blue ones, but cards and signs still mix | `032-serving-counters-with-rating-cards.jpg`, `043-menu-tablet-with-food-tag-bonuses.jpg` |

Good words are more frequent than bad ones: "cute", "charming", "knuffig" (cuddly, P71), "The simple graphics do the job well, giving the game a clean and cartoony style that fits the goofy tone perfectly" (P241).

## 17. Rules an artist can take from it

1. Spend the money on the food and the fire, then on hands and tools, last on the street.
2. Pale world outside, strong warm colours inside.
3. One colour and one light per shop.
4. Give every dish its own silhouette on its own plate.
5. Let raw, cooked, burnt and spoiled differ in colour, shine AND shape.
6. Build each main character from one idea, one colour, one object, but take the idea from the person, not from a nation.
7. Use one language of outlines and faces everywhere: green, yellow, red.
8. Put the forecast of success on the way to work: the big house for sale on the square.
