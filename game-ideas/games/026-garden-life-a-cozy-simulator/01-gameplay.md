# Garden Life: A Cozy Simulator: Rules and systems

Numbers in brackets such as N96 or P151 are Steam reviews in our own numbering. "Screenshot" means the number was read from a picture in `images/`. Prices are in florins, the money of the game.

## 1. Goal, winning, losing

| Question | Answer |
|---|---|
| What is the goal? | Bring Robin's community garden back to life and finish the eight points of Robin's paper list (see `02-content.md`) |
| How do you win? | You finish the list, get a last scene with Robin, and can go on as long as you like |
| Can you lose? | No. No game over, no energy, no debts, no deadline. "There is no quests you can fail" (P227) |
| What is the worst that can happen? | A plant dries out or is eaten and turns brown. Dig it up and you get its seed back (P106, N160; TheXboxHub) |
| Real danger | Technical: crashes and lost saves (see `09-what-players-disliked.md`, points 4 and 6) |
| Multiplayer | None: no online play, no shared screen, no visits to other gardens (official FAQ) |

## 2. The two modes

| | Story mode | Creative mode |
|---|---|---|
| Garden parts | Open one after another | All open from the start |
| Seeds | 20 kinds in the shop, colours by luck | All kinds and all colours in the hut and free in the shop |
| Shop | Costs florins | Free |
| Seasons | Change every 30 days | Chosen at once by clicking the pictures under the clock in the hut |
| Letters, orders, story, pavilion statues | Yes | No. Players missed letters there (P717) |
| Achievements | Yes | No (P132, N153, P1121) |
| Plants need care | Yes | Yes (official FAQ) |
| Plant limit | Yes | Yes, the same (P337, P969) |
| Crafting | Needs materials | Still needs materials (P46) |

## 3. The world: four small places

1. **The street and garden gate.** Bus stop across the street with a drinks machine, bicycle and signpost, notice board and mailbox left of the gate, red delivery cart right of the gate (P1020; `010-garden-entrance-board-mailbox-cart.jpg`, `012-signpost-and-bicycle.jpg`).
2. **The garden.** Three parts: the first lawn with the hut, a second plot behind the stream (needs the bridge), and the greenhouse area behind the rubble. All three share **one** plant limit (N60).
3. **The hut.** One small room: desk with cat, plant book, week calendar with weather cards, clock, Robin's list, crafting bench, drawers for seeds, tools and ornaments, and since update 1.5 buckets for cut flowers.
4. **The village.** One square with fountain, Leslie's shop, your stall, café tables and the pavilion to the right. Only shop and pavilion can be entered (P1097). You travel by bicycle, signpost or on foot along the road; each trip has a loading screen.

## 4. The day

| Time | What happens |
|---|---|
| About 8 in the morning | You arrive by bus. Stall money is ready, new letters may lie in the mailbox, seeds have formed |
| 8 to 18 | Working time (N106). Plants grow in waves, so a day gives two to four rounds of seeds (P1020; P167 names morning, noon and evening) |
| 16 | A note says "It's getting late! Take the bus to wrap up for today." (`066-getting-late-message.jpg`; the hour from P151) |
| About 18 | Church bells, music stops, evening sounds. Plants stop growing and the shop closes, but you may go on tidying and building as long as you like (P250, P340, P427) |
| Bus | You choose when the day ends. The game saves. Next morning is one day later |

- One season has 30 days, one year 120 days (FAQ; achievement guide). One player counted 31 days (P1206).
- Days were too short at release. Update 1.3 made them longer and stops the clock in menus; the Switch notes speak of 30 % more time.
- Real length of a day in minutes: not found (searched guides, reviews, patch notes). "15 mins to do a few game days" (P695) means a few minutes per day if you hurry.
- Sitting on the Squirrel Bench lets time run fast (P113, P132, P550). It is the only way to skip.

## 5. Life of a plant

| State | What you see and hear | What to do |
|---|---|---|
| Seed set | Small soil mound; its size shows the space needed (three sizes, P151) | Water it |
| Growing | Stem pushes up piece by piece while you watch; at release a plant needed "barely three minutes" (TheXboxHub) | Keep it damp |
| Happy | Text "Your plant is happy!" when you point at it | Nothing |
| Thirsty | Plant hangs its head, soil is lighter | Water; it stands up again (P340) |
| Infected | Small cloud of black flies, buzzing, text "Infected plant. Treat with pest spray!" | Spray, usually more than one push |
| Crowded or shaded | Growth stops without any message (P9, P806) | Move it with the trowel |
| Glowing green | Seed of the same colour is ready | Press the key to take it |
| Glowing pink or purple | Seed of a **new** colour is ready | Take it: this is the main reward |
| In bloom | Flower open | Cut it. The bush grows new shoots, never the same shape again |
| Tired | After many cuts a bush stops blooming (P1097, N371) | Cut to the ground, or dig up and plant again; the game never says so |
| Dead | Brown stalk, text "Dead plant. Remove with shovel." | Dig up, seed comes back |

Rules behind it:

- **Water:** once a day is normally enough. Rain waters everything outdoors, the greenhouse waters itself, sprinklers and planters help. Too much water does no harm (P1097).
- **Dying:** forget plants "for more than a couple of days" and they "can quickly die" (GameSpew).
- **Seasons do not stop plants.** Sunflowers bloom in snow. The plant book shows season cards for each kind; they do not change growth (official FAQ; N121; P1097). **Guess:** they decide in which season a flower sells dearer.
- **Weeds** drink water from neighbours, but a few weeds near flowers keep pests away (store page; P340, P1202). This is one of the few real choices: tidy or protected.
- **Height matters.** Tall plants shade small ones, so tall ones belong at the back (P9, P806).
- **Own needs of each kind: sources disagree.** Some players speak of kinds that like shade, company or a certain way of cutting (N241, P278, P316, P1202); others see no difference after long play (N121, N371, P1097). The plant book gives only small signs without words, so nobody could settle it.
- **Climbers** are ivy, clematis, morning glory and jasmine. They need a trellis, fence or tree close by and a cut at the top now and then (FAQ). They also climb posts, bird cages and rakes (P1056).

### How a plant is built (for programmers)

1. The first stem piece grows out of the ground.
2. When it is finished, a new piece starts, turned a little in a random direction.
3. Each new piece may carry a leaf or split into two, by chance and depending on the kind.
4. The more pieces, the greater the chance that the flower appears and growth ends.
5. The top gets one last random turn.

Per kind the makers set length and thickness of pieces, straightness, and the greatest number of pieces. Sunflower: one tall stem. Hellebore: low bunches. Rose: a tangled bush (Steam devblog 2, 11 March 2024; Xbox Wire). Every flower is own live 3D geometry, which is why the number of plants is limited.

## 6. Seeds and new colours

- A plant that has stood for at least one full day can form seeds; wisps show when they are ready (seed guide, 25 July 2025).
- Seeds always come from chance. More plants of one kind mean more tries. Pink fertiliser ("Quick Seed Fertilizer") makes seeds come faster. Compost and blue fertiliser make growth faster.
- Only chance decides the colour; neighbours, soil, season and care play no part as far as the official FAQ and the guides say. Players wish for a rule they can learn (N110, P836, P1233).
- The first seed of each colour opens a ring of leaves with "Congratulations! You discovered a new plant variant!". Buying a new kind gives the same moment (**guess** from one picture).
- The shop also sells some coloured seeds during a season (seed guide; one player says sold-off colours are hard to get back, P753). So keep one seed of every colour.
- Full bag: seeds go to the store in the hut by themselves (P86, Xboxygen).

## 7. The plant limit

- One thin bar with a sprout sign shows how full the garden is, without a number.
- First limit about 400 units for all three garden parts together; since June 2024 PC players may choose "high", about 1,000 (N96, N356). The notes name only PC; the Switch notes leave the change out; for PlayStation and Xbox we found nothing.
- Roses, peonies and hydrangeas take most, tulips and sunflowers least (P151, P434).
- When it is reached: "No more space for plants!", also on empty lawn.
- If you go back to the lower setting, the game takes plants out of your garden and puts them into store (patch 1.5 notes; P758).
- Reason given by the makers: speed on weaker computers (patch notes 1.5).
- Ornaments fill a second bar that players hardly ever reach (GameSpew, N408).

## 8. Tools: what each one does

| Tool | Action | Rule worth knowing |
|---|---|---|
| Hands | Pull weeds, take seeds, pet cats, pick up things | Free |
| Shovel | Digs up living or dead plants | Gives the seed back |
| Watering can | Waters a small spot | Free. Fill at the stone water post (`027-watering-pink-roses-with-the-can.jpg`) |
| Hose | Waters a wide area; the filling limit of the can falls away (P521) | 1,500 florins; buying it is one of the eight list points |
| Secateurs | Cut one stem; a white line shows where (P1137) | Since 1.2 hold the button to keep cutting |
| Snips (new in 1.5) | One cut takes all flowers of a plant and keeps its shape | Gives no leaves (N216); not good for roses and lilacs (P970) |
| Pest spray | Kills flies | Two to three uses per charge. Refilled at the stone water post (`052-filling-the-spray-watch-open.jpg`) or pumped up by tapping the use key away from a plant (N377, N387) |
| Hand trowel | Moves a plant with no loss | Best friend of decorators |
| Sickle | Weed tool, 750 florins. Exact effect not found (searched guides, reviews, patch notes); **guess**: cuts weeds in a wider circle | Comfort |
| Weed cart (**guess** from the picture: the wooden box on wheels for 1,000 florins) | Removes weeds by itself. That such a helper exists is told by N283, P1127, P1209 ("that weird charriot for weeds") and PlayStation Country ("weed patrolling robots") | The game never explains it |
| Seed bag | Sucks up all seeds near you | 1,500 florins. "Best upgrade" for many (N160) |
| Decoration brush | Changes colour or pattern of an ornament, also the picture on a plant sign | 1,000 florins. Works on all ornaments that can be placed (official FAQ) |
| Sprinkler | Waters a circle by itself (N384); one player speaks of turning it on (N22) | Small circle, so you need many and they spoil the view (P1206); dry corners (N323); cannot stand at the entrance (P210) |
| Bug hotel | Keeps pests away in a circle | Size of the circle is never shown (N345); even a garden full of them does not stop all pests (N323, N377) |
| Bag of potting soil (S, M, L) | Makes a ready bed of earth in three sizes, one shape (N96) | Whether it helps growth is not explained; one player found no use in it (P386) |

Tools can also be laid down in the garden like ornaments (right mouse button, "Place tool"; `083-themed-tools-on-the-snow.jpg`).

Watering, cutting and spraying are "hold and aim" actions with no skill test. The only skill is aim: in thick beds the game often picks the wrong plant (TheXboxHub, GGRecon, N96).

## 9. Weeds, compost, fertiliser

Weeds, leaves and cut stems go into the wooden compost box beside the hut and turn into fertiliser. It works well in the first days. Later everybody has "10-15 pages FULL of fertilizer" (P98), stacks of 300 that fill the store. That makes the recycling loop feel like rubbish duty in the end.

## 10. Placing ornaments

- Hold, then release the button to enter Object Placement Mode; the object becomes a green see-through shape; E and Q turn it; click to place (`007-tutorial-placing-the-frogs.jpg`, `038-placing-a-stone-lantern.jpg`).
- No grid, very free: objects may overlap, be stacked and used as stairs. "very, VERY lenient placement is SUCH a breath of fresh air" (P954). One achievement asks you to build a stair of about 14 pallets to the highest point.
- No falling: take away the lower stone and the upper one floats (Tech-Gaming).
- Missing: tilt to other sides (P678), ruler or grid for paths (N391, N398), moving several plants at once (N377), a view from above (N383).

## 11. Requests: three kinds

| Kind | How you get it | Rule |
|---|---|---|
| Story requests | A neighbour's portrait speaks to you, or the letter appears after a step of the list | One after another; reward opens tools or places |
| Daily letters | Mailbox at the gate, one or more each morning | Up to 5 open. You may leave a letter unaccepted; next day another one can stand in its place (P446). Players disagree whether an accepted one can be dropped: "cannot" says N131, one player cancelled an order (P1205), others report that unwanted ones vanish after some days (N365). No deadline |
| Pavilion statues | Paper plan at each empty frame | Give cuttings bit by bit; the pavilion also takes them out of your store (N377) |

- You pack cuttings, bouquets, garlands or crafted things into the **red cart** and hold the button to deliver.
- Things must be in your bag. The cart does not look into the store (N131, N155).
- Some requests count plants in the ground (a count such as "0 / 30 black roses", translated from P445); you may dig them up again at once.
- Work done before the request is not counted: a bench placed too early must be placed again (LadiesGamers, N182, N366).
- Rewards: from about 100 florins (N19) to 580 florins for 200 cuttings in a late letter (`100-late-letter-hundred-cuttings.jpg`); 4 red rose bouquets for Laurie bring 380 (`051-letter-from-laurie.jpg`); sometimes a themed tool (P564).
- After the story "the same 3 orders cycle through daily" (N140).

## 12. Selling

Put cut flowers, bouquets, seeds or old tools on the stall. Next morning everything is sold and the money lies there. The price of some bouquets changes with the season; which way is not stated (official FAQ; P918 writes of more or less money). Story letters are far worse paid than the stall: about 100 florins against 2,000 to 3,000 a day (N19). See `03-progression-and-economy.md`.

## 13. Crafting

The bench in the hut has two folders, bouquets and ornaments. A bouquet needs 5 to 50 cuttings of one colour (sunflower 5, daffodil 6, poppy 9, rose 50). No mixed bouquets. Ornaments need stones, sticks, wrapping paper made from leaves, bricks or other ornaments. Since update 1.3 and 1.4 the bench takes materials out of all stores.

## 14. Notice board, bridge, rubble, greenhouse

The board at the gate stays empty until Marcus' jasmine request is done. Then it sells the bridge (5,000) and the clearing of the rubble (7,000), and lets you change the looks of garden parts such as fence, wall and greenhouse (FAQ; P511, P1157; `010-garden-entrance-board-mailbox-cart.jpg`, `011-entrance-with-brick-wall.jpg`). What a new look costs: not found. Building work is finished on the next day. The greenhouse door itself needs Frank's order: 10 pink tulip bouquets, 8 purple iris bouquets, 6 purple hydrangea bouquets, 3 large garlands and 5 flower ladders (achievement guide; P1020).

The greenhouse waters itself and has no pests. Plants need planters there, which must be bought (N391). New colours may come more often inside (P806), but few players noticed it (P896).

## 15. Weather and seasons

Weather is fixed for a whole day: sun or rain (P1137). The calendar in the hut shows the week. Rain means no watering. Summer is drier and brings more pests (SECTOR.sk, Xboxygen). Winter and autumn put a strong colour filter over the picture, and autumn drops leaf heaps to pick up (N208). No source speaks of storms or frost damage, although "varying weather events" were promised in 2022.

## 16. How the figures behave

- Neighbours never walk through the world. They are painted half figures with speech bubble and voice, or letters. The village square is empty.
- Three cats keep to fixed places: one on the desk in the hut, one more in the garden and one in the shop (FAQ). The second is described as sitting on a tree (P564, P570; an orange cat lies on a branch in `098-hut-stream-and-tree-cat.jpg`) or to the right beyond the bridge (P232, P1020). Petting gives two hearts (`037-petting-the-hut-cat.jpg`).
- Birds sit still, sheep are only heard, fish swim in the stream, flies buzz round sick plants.
- Robin appears in the hut as a painted ghost in blue light (`084-robins-ghost-speaks.jpg`) and speaks at steps of the story.

## 17. Difficulty and time pressure

There is no difficulty setting. The hard part is not skill but patience and memory: which flower is which (no names in the garden), what the statues need (only shown in the pavilion), when the right colour comes. Steam lists the game as "Playable without Timed Input". Some players still felt hurried by the clock, the reminder at 16 and letters that pile up: "Somehow the game manages to be both chill and mildly stressful in the funniest way." (P1016)

## 18. Physics

Almost none. Water is a spray with drawn drops, cut flowers go straight into the bag, objects stand where you put them. A big hydrangea can push a lily beside it down (P1056). You can walk up on ornaments, but there is no jump and no sprint (LadiesGamers, N377).

## 19. The first 15 minutes, step by step

Order rebuilt from quest names in screenshots, the achievement guide and reviews. The exact place of the first night is a guess.

| Step | Quest name on screen | What you do | What you learn |
|---|---|---|---|
| 1 | (film of photographs) | Listen to Jasmine's letter; see Robin's photo | Who you are, why the garden is empty |
| 2 | Welcome to the garden | Cross the road, walk, look round | Movement |
| 3 | Weeds | Pull 29 weeds | Hands, first compost material |
| 4 | Making Room for Something New | Dig up 8 dead plants; a yellow daffodil seed is found | Shovel, first "new variant" ring |
| 5 | New Life | Plant 5 roses and 5 daffodils and water them | Free planting; first bloom after a short time |
| 6 | Keeping Stock | Change the tool in the bar, open the bag | Bag and tool bar |
| 7 | That Time of Day | Press T, a pocket watch slides in | Day and night |
| 8 | (go home for the day) | Take the bus | Saving, day counter |
| 9 | Pruning | Fetch secateurs in Leslie's shop (free), cut 8 daffodils | Village, shop, cutting |
| 10 | (first letter from Jasmine) | Put the 8 daffodils into the red cart | Mailbox, orders, cart |
| 11 | Decorations | Place 2 gift frogs, turn them with Q and E | Placing |
| 12 | Ghost in the Garden | Read the list in the hut, meet Robin | The eight long goals. End of tutorial |

Next come "Crafty Squirrels" (craft a bench from 3 boulders, 3 rocks and 5 stones) and "Set up a Garden Stall" (Leslie wants 5 bouquets each of red rose, yellow daffodil, yellow sunflower and red poppy: 350 cuttings in all).

64 % of Steam players finish this tutorial, 80 % finish the first day (Steam, 2026-12-25).

## 20. How the game teaches

- One short task at a time in the upper left corner, each with a counter.
- The needed key stands beside every action.
- Tools appear exactly when a task needs them; basic tools are free.
- White outline marks everything that can be used.
- After the tutorial teaching stops. Not explained anywhere: the plant limit, sizes, shade, cutting back tired bushes, range of the bug hotel, the small signs in the plant book, the weed cart, the way to change the picture on a plant sign (P1209). Players collected this knowledge in Steam threads.

## 21. Where tension, laughter and satisfaction come from

| Feeling | Source | Example |
|---|---|---|
| Curiosity | The purple glow | "seeing the purple glow of a new seed found" (P71) |
| Quiet pride | The garden before and after | Compare `004-overgrown-plot-with-rubble.jpg` with `076-paved-garden-with-white-greenhouse.jpg` |
| Relief | Nothing is urgent | "There are tasks, but no dead lines." (P1144) |
| One more day | Money, letters and new seeds all come "tomorrow morning" | "it really makes you want to keep making things better, prettier, sell more, get more, do more!" (P222) |
| Laughter | Item texts, gnomes with names like Gina Gnoomer, frogs with hats, snail on snail | "How many sunflowers does one man need? Apparently 12 red ones every day." (P77) |
| Tenderness | Robin's calm words, Laurie's letters | "the story of Robin in the game brough tears to my eyes, but in a cathartic way" (P1111) |
| Bad tension | Waiting for one colour | "bored waiting for the RNG gods" (N156) |
