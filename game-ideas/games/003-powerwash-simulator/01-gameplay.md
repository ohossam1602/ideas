# PowerWash Simulator: how it plays

Sources in brackets are short; full addresses are in `12-sources.md`. "Dev Log" means FuturLab's weekly posts on Steam. "FAQ" is the studio's help page of 2025-09-23.

## 1. The rules on one page

1. A **job** is one place or one vehicle, covered in dirt. It is cut into named **parts** ("Left Front Door", "Fence Panel", "Smokebox"). The whole game has about 15,000 parts in 100 jobs (Steam news, 2025-05-29), so 150 on average; Santa's Workshop has "over 500" (the studio; the wiki lists 492). In the career a job has from 9 parts (Penny Farthing) to 287 (Tree House), 3,968 in all 38 jobs (my sums over the wiki's part lists, table in `02-content.md`, section 14); the largest of the pack jobs with a part list, Duloc, has 438. Equal parts are grouped: Fence Tops is five pieces, four done, two dollars each in picture `014-job-details-list-with-values.jpg`.
2. Every part has layers of dirt painted on it. Each kind of dirt needs a certain water strength. Strength comes from four things: the washer, the nozzle, the distance, and soap.
3. When almost all dirt of a part is gone, the game cleans the last faint rest by itself, the part flashes white, a bell rings ("ding") and its pay is booked at once. The limit is different for each part and was tuned again and again (Dev Log 50, 51, update 0.4 and 0.9); one player measured about 90 to 95 percent of a surface (review N68).
4. Each fifth of the job gives one star and a new set of text messages from the client (TechRaptor, 2022-08-20). At 100 percent there are five stars, a final bonus and a time-lapse film.
5. Money buys tools and clothes. Stars open jobs and the right to buy better washers.
6. There is no time limit, no wear, no damage, no water bill, no angry client. You can leave at any moment and go on later at the same speck.
7. You lose only in the separate challenge mode, when the clock or the water runs out before 100 percent.

## 2. What the player does, sees and decides

| Step | What the player sees | What the player decides |
|---|---|---|
| Arrive | The whole object, dark and dull, in a clean and quiet neighbourhood | Where do I start: with a big flat face for quick success, or with the fiddly corner? |
| Aim | A dot with two small brackets that turn with the nozzle; top left the name of the part, its dirt bar and the soap that would fit | Which nozzle is the widest that still works here? |
| Spray | A steady jet, a hissing sound that changes with angle and material, a clean stripe with a torn edge, wet shine | Speed of the sweep, distance, flat or upright jet |
| Reach | Dirt behind pipes, under seats, on roofs | Longer lance? Crouch, lie down, ladder, scaffold, jump? |
| Finish | White flash, bell, plus dollars | Next neighbour part or the whole row of the same kind? |
| Search | "Show dirt" makes the rest glow; from the last three kinds of parts on a small list appears | Walk round the object, open the part list, click a part to make it blink |
| End | Banner "Job complete", film of the work, bonus | New tool or save the money? Next job? |

## 3. The jet: nozzles, lances, distance

| Nozzle | Angle and colour | Use |
|---|---|---|
| 0 degrees | red line | strongest, one finger wide; rust on metal, bird droppings, far shots |
| 15 degrees | yellow | the all-rounder; players use it more than three times as often as green (Dev Log 70) |
| 25 degrees | green | fast on common dirt |
| 40 degrees | white | widest, for mud and dust, with a strong washer for nearly everything soft |
| Turbo | spinning 0 degrees | a round pencil that covers more while keeping full pressure (shop text) |
| Soap | 65 degrees | only spreads cleaning liquid |
| Triple tip | three 0 degree jets | only for the last washer, very late |

- **The jet is strongest in the middle and near the surface.** Getting closer with yellow often replaces the red nozzle (TheGamer; review P174).
- **Lances** (short, long, extra-long) carry the strength further away, but a long lance cannot be used close to a surface. So the player changes lances all the time: long for the roof, none for the corner.
- **The nozzle turns** in steps between flat and upright (key R). A flat fan follows a rail, an upright fan paints a wall. The game remembers the position for each nozzle (Dev Log 8). The turbo and soap nozzles do not turn.
- **Range** grows by about 15 percent from each standard nozzle to the next narrower one. A short lance adds about 20 percent of range, a long one 40, the extra-long one 110 to 145 percent, depending on the washer (independent wiki, one source). The turbo nozzle spins faster with a stronger washer or a longer lance.
- **One tool level per dirt level.** Each new washer class was made together with a new, tougher dirt: medium for graffiti, heavy for rust, professional for oily dirt (Dev Log 35). "Our intention" is that every job can be done with the very first washer, only slowly (hotfix 0.4.1).

Which nozzle still works on which dirt, for each washer, is tabled in `02-content.md`.

## 4. Dirt

- Dirt is a painted layer on the object, not a loose thing. Softer dirt lies on top of tougher dirt, so one sweep can take the mud away and show rust below (Dev Log 10).
- Seven levels of toughness: surface, encrusted, embedded, tough, stubborn, ingrained, oily.
- With too weak a jet the dirt gets a little thinner or does nothing at all: this tells the player to change the tool.
- **Dirt goes away for good.** It does not run down, does not splash other parts, makes no puddles; water vanishes at once. Players notice this: "water instantly evaporates" (P681). Some wish for more: dirty water that soils what is below (P335, N528).
- **Dirt tells stories.** Bird droppings lie under trees and on perches; egg stains on the mayor's house; pink "bubble gum" spots at the cottage of two "retired" people who are clearly bank robbers; paw prints of the lost cat.
- **Moving dirt.** The carousel, the big wheel and the drill can be switched on and off with a button; some spots can only be reached in a certain position (carousel poles only while the ride moves).
- **Light as reward.** Bulbs and neon signs start to glow when washed (since the carousel, Dev Log 27).

## 5. Soap

| Rule | Detail |
|---|---|
| Kinds | six: multi-purpose, wood, stone, metal, glass, plastic |
| Price | 10 dollars for a bottle of one litre |
| Match | The display names the kind that fits the aimed surface. The wrong kind works much less (Dev Log 16) |
| Stock | In career each job lets you buy only a set amount, for example one glass and one metal cleaner for the van; what is not bought stays in store for later jobs. Finished jobs open more. Over the whole career at most 25 glass, 41 metal, 27 plastic, 27 stone, 43 multi-purpose and 36 wood bottles can be bought (wiki shop page) |
| Refill | only when the bottle is empty |
| Free play | unlimited |
| Why so | In the first version players spent everything on soap and could not afford tools: "soap debt" |

**Result: the weakest system of the game.** Many players finish everything without soap. It costs money, lasts about 25 seconds (TV Tropes) and hits only from near (its nozzle reaches a little further than green, less far than yellow; wiki). With the right liquid it can lift almost any dirt quickly (wiki), but most players feel it gives little more than a better nozzle. Part 2 made soap free, self-filling and visible as clinging foam; players and press praise exactly that.

## 6. Moving, reaching, physics

| System | How it works |
|---|---|
| Walking, jumping | Normal first-person movement. No fall damage, a high jump, steering in the air, steep faces can be walked. Sloping roofs were made "more sticky" on purpose (Dev Log 52) |
| Stance | Stand, crouch, lie flat (one key); needed for car floors, benches, roof edges from above |
| Step stool, ladder, long ladder | Picked up from any distance, then placed where you point; no need to walk there and fetch them (P191). Ladders snap to prepared places on roofs; you leave them by turning sideways, jumping or pushing off (Dev Log 7 and 40) |
| Scaffold | Blocks that you place and climb, and "mega scaffolds" beside tall buildings (picture `030-shoe-house-with-scaffolding.jpg`) |
| Which aids a job gives | Fixed per job: most small jobs one step stool; tall ones add one ladder and one scaffold; Tree House 1 stool, 1 ladder, 3 scaffolds; Temple 2 ladders; Washroom, Mansion, Fishing Boat and Ancient Monument none (wiki; table in `02-content.md`, section 14) |
| Built-in paths | Boats, trucks, trees and rides are built so that you can walk on them; the mayor's boat was made wider than real for this (Dev Log 30) |
| Forbidden ground | At the Mayor's Mansion the lawn may not be entered; the extra-long lance is given for this job |
| Loose things | Garden gnomes, a football and some small objects can be picked up, carried and put down (key F), or pushed with the jet; each career job hides at least one gnome |
| Other players | The jet pushes other players, also off a roof (Kotaku) |
| Cats | One runs away when you come near; you can spray after it but not stroke it |

**Jank to know about:** the body is wide, so there are gaps of a hand's width that can be seen but not reached (N411); the jet hits the ladder you stand on; scaffolds in some add-on jobs got stuck until reload (patch notes 2023 to 2024).

## 7. Finding the last dirt

This is the game's real difficulty, and its biggest complaint (see 09-1). The tools for it:

| Help | What it does | Weakness |
|---|---|---|
| Show dirt (Tab) | Everything dirty glows for 0.9 to 5 seconds in one of seven colours (colours since September 2024) | Hard to see on surfaces of the same colour; glows only when you already look at it; small dots stay small |
| Part list on the tablet | Each kind of part with count, percent and pay; click one and it blinks | Hardly any player finds the click (Kotaku); names such as "Fairlead" mean nothing to many |
| Short list on screen | Appears when three kinds of parts are left | Gives no direction |
| Automatic rest cleaning | Takes away the last faint dirt of a part | Sometimes too early: "stealing your dopamine" (P486), sometimes too late |
| Reset dirt (since 1.1) | Makes half-done parts dirty again, a way out when stuck | Costs work |

FuturLab left it a little hard on purpose: "in some ways enjoy the thrill of hunting the last piece of dirt" (Dev Log 18). The studio's help page "Stuck on 99%" (changed 19 March 2026) says that some tasks are built with tight corners on purpose, and advises: red nozzle on the strongest washer along every edge, another stance (jump, crouch, lie), show the dirt, open the task list, leave and reload the job, or reset the unfinished parts. The Apple version later got an arrow with direction, distance and height to the last dirt, and part 2 marks the last dirt by itself.

## 8. Modes

| Mode | Players | Rules | Pay |
|---|---|---|---|
| Career | 1 to 2 online | 38 jobs with story, own tools, limited soap | full pay plus bonus |
| Free play | 1 to 6 online | Any finished career job from the start, all tools you own, unlimited soap | 25 percent of the part pay, no bonus |
| Specials (bonus, seasonal, packs) | 1 to 6 online | 62 jobs outside the story, most with a given set of tools | 100 percent of the part pay, no bonus |
| Challenge | 1 | Nine jobs with a fixed washer, lances and soaps, each against water and against time; bronze, silver, gold: Van, Dirt Bike, Golf Cart, Motorbike and Sidecar, Vintage Car, Fire Truck, Stunt Plane, Back Garden, Bungalow | none, only medals |

Gold limits run from 4.00 litres or 1:10 minutes (Dirt Bike) to 95 litres (Bungalow) and 25 minutes (Back Garden, Bungalow). All limits for bronze, silver and gold and the given washers are in `02-content.md`, section 1. In a water challenge you let go of the trigger whenever you move and go close, so that a short burst lifts the dirt (nerdburglars.net, 2026-11-11). `022-challenge-time-limit-back-garden.jpg` shows the clock on screen.

## 9. Playing together

- **The host owns everything**: save, money, stars, tools. The helper may use only the host's washers, no soap in career, and earns a quarter of the part pay in their own save (since update 0.9). In six-player free play everybody sprays with own clothes.
- **Joining** by friend list or room code; a friend can come in the middle of a job, but then the state of the dirt has to be sent first, which can take minutes: "5 full mins" for 2.8 megabytes (N418), 12 percent after five minutes of a 45-megabyte load (N360). Once inside, the two pictures can lag behind each other, in the worst cases told by up to 30 minutes (N684, N685; N530 names 20).
- **Limits**: online only; PC and Xbox can meet, PlayStation and Switch only their own kind; each player needs the paid pack; a career job must be finished alone or by two before three or more may play it. Specials stand in the main menu for 1 to 6 (`002-main-menu-four-modes.jpg`); one player says that pack jobs, too, must first be beaten before more than two may play (N846).
- **Safety by design**: nobody can hinder anybody. "Players can only ever contribute to but never hinder progress" (Dan Chequer, 2025). That makes it a game for a parent with a child, or for somebody who has never played.
- **What people do in it**: divide a place without words, talk about something else, draw in the dirt, push each other off roofs.

## 10. Characters and what they notice

There are no people to meet. The world is empty except for cats; cars, dogs and birds are only heard far away (review P174).

| Who | Behaviour |
|---|---|
| Client | Writes when the job starts, at each star, and at the end. The text slides in at the right edge of the screen; no answer is possible; old messages can be read again on the tablet |
| Other clients | Old and future clients write in between, so that the stories cross |
| Ulysses, the mayor's cat | Visible in an early job, runs away when approached; later only paw prints |
| Garden gnomes | Stand where nobody would put them; never move |
| Volcano | Seen from many jobs; its smoke grows from job to job |
| Player figure | A closed suit, blue by default (eight other colours can be bought), with hood, breathing mask and mirror visor; no voice, no face; seen in the end film and by friends (`001-key-art-washer-van-half-clean-house.jpg`) |

Nobody comments on slow or bad work. A few critics missed that: "always tell and never show" (TechRaptor).

Clients each give you another name: "the Extraordinary Doctor Power Wash" (the two women of Acacia Avenue), "Dirtfinder" (the mayor, the Park Warden and others), "Wishy" (Harper and the archaeologist), "F.A." (the fire chief) (job messages, independent wiki).

## 11. Difficulty

There is no setting on PC and consoles (the Apple version has two levels). The game gets harder in four ways:

1. **Size.** Van, then a garden, then a whole bungalow. Players count this as the only real change (N206).
2. **Tougher dirt** from about the fifth job on: moss, mould, graffiti, rust, oil. Better washers undo it.
3. **Hidden corners and height.** Beams, railings, wheels from inside, ceilings.
4. **Finding the rest** in large jobs with several hundred parts.

Easy moments are placed between hard ones: after a building usually comes a vehicle in the home garage, small, with many bells. Data from FuturLab: the dirt bike rings every 8 seconds, the skatepark only twice a minute (Dev Log 70).

## 12. The first 15 minutes, step by step

The minutes are a guess from the job sizes; the order is from the sources.

| Minute | What happens | What it teaches |
|---|---|---|
| 0 | Main menu with four pictures: Career, Specials, Challenge, Free Play. Career starts at once in the garage of your home | No film, no form, no long text |
| 1 | A filthy blue van in the home garage; your own firm's sign, "Power Wash Services", comes out from under the mud (`003-van-first-job-white-nozzle.jpg`). Friend Harper Shaw writes: he bought it cheap at an auction, and he will think about a name for your business | Story by text; the first thing you uncover is yourself |
| 1 to 2 | Small pictures of keys: turn the nozzle, change nozzle and lance, aim mode. Each goes away once you have done it (added in 0.9, after some video makers had not found the turning key over several episodes) | Controls by doing |
| 2 | You hold a small washer with the yellow nozzle already fitted. Before update 0.4 (July 2021) it was red, and streamers washed the whole van with a line one finger wide (Dev Log 53) | The first tool in the hand must be the good one |
| 2 to 5 | First door: stripe, stripe, flash, bell, money. The white nozzle is enough for the flat sides | The core pleasure in under three minutes |
| 5 to 10 | Wheels, bumpers, gaps, floor of the van: you crouch and lie down, turn the nozzle, change to a narrower one | Angles and stances |
| 10 to 14 | A list with the last three kinds of parts. Tab makes the rest glow | How to finish |
| about 15 | 100 percent, five stars, 50 dollars for the parts and 100 bonus, film of the wash. The back garden of Cal Miller, volcano scientist, opens | Reward, first shopping (short lance 25, turbo 15, soap nozzle 75), next bigger thing |

The Back Garden is already many times bigger (even the gold time in challenge mode is 25 minutes, with good tools) and has fences, a shed, a pond and trellises. For some players this is the first wall (see 09-7).

**Weak points of the teaching:** the shop is only an icon in the tablet; the click on a part in the list, automatic spray and aim mode are hardly explained (GameRant, Kotaku); "there was no tutorials to help you get started" (N332).

## 13. Where the feelings come from

**Satisfaction**
- The clean stripe through black dirt, with a sharp edge (`005-clean-edge-on-fence-panel.jpg`).
- A run of bells: rows of equal parts are laid out so that one long sweep finishes five of them in a row (Subway, Dev Log 43).
- The last bell of a big surface, then turning round and seeing the whole.
- The film at the end, and the films of all jobs in the credits.
- Self-made rules: drawing faces in the dirt (the official key art shows one washed into the garage door, `001-key-art-washer-van-half-clean-house.jpg`); washing one side only, to see before and after side by side (P965); choosing one's own order, which is why tasks that force an order are disliked (N667).

**Tension** is low on purpose. It comes from: one speck missing at 99 percent; tiles that ask for a better washer you cannot buy yet; the challenge clock; near the end the volcano.

**Laughter**
- Clients: a grandfather who types in capitals and sends wasp facts; a mother in a giant shoe whose children steal the telephone; a mayor who comes back as "Timmy Timmerson I" and signs with his own initials.
- The seriousness of washing nonsense: a penny farthing for 9 dollars, a gnome king, a flying saucer.
- Friends falling off roofs.

**Surprise and being moved.** Reviews speak again and again of the end: the cat is found in your own van, with kittens, and the credits show every job you ever did. "Felt like a complete idiot choking up at the post credits scene" (P364).

## 14. What the game leaves out on purpose

| Left out | Reason given by the makers |
|---|---|
| Losing, enemies, clocks in the main game | "enemy threats and time limits are deliberately absent" (Kotaku, 2021-07-19) |
| Breaking things, sandbox, dirt that comes back | wishes of publishers that would have changed the core (DualShockers, 2022) |
| Music during work | so that people choose their own music or podcast (Dev Log 27) |
| Running a business: staff, bills, adverts | not explained; some buyers miss it (N750) |
| A clown face on the helter skelter | removed after players with fear of clowns wrote (Dev Log 29) |
| Religious signs at the temple | "avoid religious stuff" (Dev Log 24) |
| Dirt that looks like human waste | a rule for the washroom job where mud may not be painted (Pocket Tactics, 2025) |

## 15. Not for ours

- **Fortune Teller's Wagon**: client with cards, crystal ball and prophecies. Clean replacement: a travelling puppet stage or an old weather station whose owner "predicts" rain with funny instruments.
- The **Seventh Heaven** pack level is a bar. Clean replacement: a juice stand or a tea room. The town of Duloc (Shrek pack) has a tavern among its shops, of which only the outside is washed (wiki part list): a tea room there too. (The Washroom client's nightclub had cocktail jokes at first; since version 0.7 the texts speak only of soft drinks, which is fine; wiki.)
- **Dice and playing cards** lie about as giant props in two Alice jobs (two dice and five cards in the Mad Tea Party; cards, dominoes and card arches in the Queen of Hearts' Court). Nobody plays with them. Clean replacement: sewing things, seed packets, leaf-shaped arches.
- **Potion factory, fairy glitter, haunted objects** in packs and the **witch's house** of the Halloween job: replace magic with odd machines, a film studio with props, a stormy lighthouse.
