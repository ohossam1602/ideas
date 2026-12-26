# Animal Shelter Simulator: how it plays

Everything here describes the PC version of today (patch 1.3.20) unless a line says otherwise. N and P numbers are player reviews, "picture" means a file in `images/`.

## 1. Who you are and what you do

You are the owner of a small shelter. You see the world through your own eyes, you have no name, no face, no arms and no shadow, only a floating hand that strokes and a tool in front of you (N489, N503; picture `011-filling-food-bowl-while-dog-drinks.jpg`). Nobody else is ever visible. Everything that happens outside the fence comes to you through a computer, a van, a drone and e-mails.

You decide all the time about four things:

1. **Which animal do I take in?** (computer, list)
2. **What does this animal need now?** (walk up to it, look at the needs, fetch the right thing)
3. **Who gets it?** (adverts, applicants, matching)
4. **What do I build next?** (build mode from above)

## 2. The rules of an animal

### Six needs

Each animal has six needs, shown as small rings that go from green over yellow and orange to red (pictures `034-animal-card-with-traits.jpg`, `013-petting-cat-with-clipboard.jpg`).

| Need | How it falls | How you fill it |
|---|---|---|
| Hunger | by itself | dry food, wet food or vet food in a bowl; small treats by hand |
| Thirst | by itself | water canister into a second bowl |
| Toilet | by itself after eating | cats use a litter box, dogs go on grass in the run or on a walk; you pick up or sweep up |
| Fun | by itself, faster in a cage | ball, laser, toys, petting, park, riding |
| Hygiene | by itself, faster when the floor is dirty | brush up to 50 %, then the washing station for dogs, puppies, kittens and horses; adult cats are only brushed |
| Health | falls through illness and when other needs stay red | medicines, bandages, vet building |

Rules behind them (Steam patch notes 2022 to 2023):

- The dirtier the cage, the faster the animal gets dirty.
- Dogs and cats become sad when they stay in a cage too long, so they must go into the run.
- The more animals you have, the higher the chance of illness; the chance was halved right after the release because it was too much.
- Infectious illness spreads from animal to animal; the clinic add-on has isolation cages for that.
- On walks and rides animals get hungry, tired and dirty faster, but fun rises very fast.
- While you are in the horse shelter, life in the main shelter runs slower, and the other way round.
- Each hired helper without a special job slows the fall of all needs by about 10 % (P226).

### Trust: the golden bar

Above the needs lies a golden bar from 0 to 5,000 points with five hearts. **From 4,000 points (four hearts, 80 %) the animal may be advertised**; the fourth heart carries a little megaphone (picture `034-animal-card-with-traits.jpg`). It rises by petting, playing, brushing, feeding, healing and simply by having green needs. Healthy, friendly animals start higher; sick ones come with about three of five hearts; aggressive ones still reach five hearts in under three minutes when you stay with them (P249).

This is the weak point of the whole design: 5 to 10 minutes are enough (P11), and players noticed that an animal can get ready by itself in the cage (N109). See 09-1 and 09-9.

### Traits

Every animal has a handful of traits: shy, mischievous, loud, quiet, intelligent, troublemaker, aggressive, kind-hearted, gluttonous, silly, calm, polite, relaxed (press reviews, patch 1.3.10). At first they are question marks; you find them by spending time with the animal. They are shown as little square drawings.

What traits really do:

- They are the raw material for matching: families want or refuse certain traits.
- "Loud" animals make more noise, says INDIAN; The Splintering heard no difference: a "quiet" dog "barked just as much as any other dog", and all cats behaved alike.
- "Aggressive" dogs may fight in the run (P55).
- Horses "like" or "do not like" to be ridden (Steam, February 2023).
- Apart from that "personality, breed, and traits have zero standing on gameplay" (N444).

### Wishes

Animals also have passing wishes: now a certain toy, now petting, now to be left alone (INDIAN; patch 1.0.1 calls them "cravings"). INDIAN liked them at the start and had no time for them later.

## 3. The life of one animal in your shelter, step by step

### Step 1: choose from the list

On the computer (or later on the tablet) you open "pets to take in". The icon is a sad cat under a rain cloud. Each row shows a funny doodle portrait, a half-filled heart for health, a name, dog or cat, a countdown such as "Expires in 0:08:12" and two or three sentences about its fate: found in a sewer, left behind in an empty house, one kitten too many (picture `036-rescue-list-with-funny-portraits.jpg`). You need a free cage of the right kind. The portrait is random and does not show the real animal (N113), so the first sight comes at the van.

### Step 2: the van

A van honks at the gate a few seconds later. You walk there, open the carrier in the back, a small camera movement shows how you lift the animal out (picture `009-cat-lifted-out-of-carrier.jpg`), and you carry it in front of you. The name of the place under your feet turns green where you may put it down (picture `020-carrying-cat-to-cat-yard.jpg`). TheXboxHub found the lifting too slow: three seconds without any sign that it worked.

### Step 3: care

| Act | What the player does | Special touch |
|---|---|---|
| Feed | take a pack from the shelf, hold the button over the bowl | dry food runs out as single grains; "Let the pet finish eating its meal in peace" |
| Water | the same with a canister | many canisters lead to many empty ones |
| Pet | hold the button, move the mouse over head, back or belly | the animal closes its eyes and smiles; a green face with a plus rises |
| Ball (dog) | open the run, throw | the dog brings the ball back and drops it at your feet (picture `017-dog-brings-ball.jpg`) |
| Laser (cat) | move the red dot over the ground | the cat hunts and jumps at it |
| Toys for alone | place scratching post, cat tower, rubber bone, plush toys | the animal uses them without you |
| Toilet | cats: scoop the box (it gets its stink cloud after 3 uses, guide 3226227454), later replace the litter; dogs: poop bag; floor: broom, mop | green stink cloud, yellow puddle |
| Brush | stroke with the brush over the coat | only up to 50 % hygiene |
| Wash | shampoo, sponge, hose, dryer in this order | foam balls cover the coat, the water washes them off, the dryer blows (pictures `025-washing-dog-with-sponge.jpg` to `027-washing-steps-as-task-list.jpg`) |
| Walk | dogs only: leash, glowing circle at the front gate, park map | since April 2023 |

### Step 4: heal

**In the base game** every treatment is a hand movement on a metal table:

- **Tick:** fetch the tweezers, grab the tick, pull, drop it into the metal bowl (pictures `040-tick-treatment-task.jpg`, `041-tick-into-metal-bowl.jpg`). God is a Geek and LadiesGamers name it as a typical scene; Pure Nintendo found it annoying on a gamepad, because the tick hides in "the mass of fur" and must be hit exactly.
- **Wound:** shave around it, ointment, plaster.
- **Sprained leg:** wind the bandage around while a ring fills, wait, take it off.
- **Eyes:** drops.
- **Cold or something inside:** a syringe takes blood and turns into a red tube; you drop it into the box outside; after a short time the vet writes a letter with the name of the illness and the right medicine (picture `045-mail-with-test-result.jpg`). "Sending in a blood sample is the most satisfying noise on earth" (P268).

**With the clinic add-on (August 2023)** you do the diagnosis yourself. Key M opens a medical chart with symptoms, tests to do, diagnosis and steps of treatment (pictures `080-medical-chart-symptoms.jpg`, `084-medical-chart-treatment-steps.jpg`).

| Machine | What you do |
|---|---|
| Stethoscope | put it on the marked place and hold it while a circle fills; breathing puppies interrupt it (N364) |
| Thermometer | hold it |
| X-ray | switch the machine on first, then work it from the computer on the wall outside the room (guide 3226227454): animal under the arm of the machine, choose one of seven body parts, press "Capture", look at the picture on that screen (picture `082-x-ray-control-panel.jpg`) |
| Ultrasound | move the head over the shaved belly |
| Microscope | put the sample on a cover slip, then find four key points in a blurred picture while indicators change colour as the mouse moves (N351, P697, guide 3226227454). Since patch 1.3.7 (22 August 2023) an infected sample shows itself at a key point with 75 % chance, before 50 %. "One of the worst mini-game I've ever played" (P697); nine out of ten times nothing is found (N483). "The low level microscope is awful" (guide 3226227454) |
| Analyzer | find and turn germ shapes: nine tiles at the left, the pink sample at the right (picture `083-analyzer-shape-game.jpg`; the screen reads "PIECZAREK ANALYZER 2000 Version 3.0"). N483 calls it a bacteria puzzle whose machine may answer that the results are wrong although the diagnosis changes; P697 finds it less broken than the microscope, but dull |
| Centrifuge | put the sample in and wait |

Waiting: before the add-on a medicine took 30 to 60 seconds, after it 3 to 20 real minutes, a dressing about 20 minutes (N430, N293). Samples can also be sent by mail to outside vets, one at a time, minutes each (P697, GameGrin). GameGrin's reviewer had to do so until buying the add-on's vet clinic building, which replaces the ordinary clinic and tests in the house.

**Claws and hooves** (add-ons): overgrown claws (dogs, cats, puppies, kittens) and hooves (horses, with a hoof file bought in the shop) are clipped or filed in a small game of clicks in which good ones count as "perfect hits"; better clippers and files make it easier (guide 3226227454). Both are seldom: three claw cases in about 200 cats and dogs and one hoof case in about 70 horses (N483).

### Step 5: photo

Take the camera out of the shelf. A green eye and a paw in the finder show that the animal is well in the picture (picture `028-taking-photo-for-the-advert.jpg`). The first camera has only six places in its memory; when it is full you delete on the computer. A dearer camera prints at once. Photos from the hand cameras still have to be scanned at the scanner beside the computer before an advert can use them (N489 describes instant prints scanned one at a time); only the photo studio's camera sends pictures to the computer by itself (guide 2814214794). In the studio (building of its own) you choose a painted backdrop, a pose, a hat, glasses, a scarf and shoes (pictures `031-photo-studio.jpg`, `032-photo-studio-dress-up-panel.jpg`). The photo has **no influence** on who applies (INDIAN), which many players find a pity.

### Step 6: advert and applicants

The advert has type, name, description and photo; the text is written already but can be changed (picture `035-advert-with-life-story.jpg`). Within minutes people answer. An advert that has stood too long must be posted again (guide 3226227454). There are two lists: people who answer your advert, and people who write by themselves and look for "a quiet cat". You see a name, a black and white portrait, a short letter, what they wish, what they refuse, and question marks where you know nothing about the home. For **25 coins and about 10 seconds** (P19, N240) you send somebody for a home visit, and the question marks turn into facts: garden, children, other animals, much time, little money.

### Step 7: decide

The screen lays the animal beside the person (picture `103-matching-screen-animal-and-letter.jpg`). At the left stand the traits, the best and worst conditions and the story of the animal; at the right the letter, with the wishes printed in bold (in the French picture: polite, happy, trusting, and "I do not like noise", translated) and once more as small signs, unwanted ones on red. Below wait three buttons: match, home visit for 25 coins, cancel the advert. Since August 2023 a person who answers an advert always shares at least one good trait with the animal (patch 1.3.4), and twice as many people answer (patch 1.3.7).

This is the only real thinking task in the game, and those who play it seriously love it: "I take way too long to make matches because i am very strict on who i give the animals to" (P331, 156 people found the review helpful). But the game does not mark which words fit, there is no "decline all" and no filter (N240, N455), and before August 2023 only two people per animal waited at one time (P20, P245); how many wait since patch 1.3.7 doubled the answers was not found (patch notes and reviews searched; picture `037-adoption-applicants-list.jpg` shows one common list with at least four applicants for cats and a dog, not a count per animal).

### Step 8: goodbye

A van comes for the animal. You carry it there; dogs jump in and seem to smile, cats go into a black carrier (N452), and the animal lifts a paw to say goodbye (Christ Centered Gamer; picture `038-goodbye-in-the-van.jpg`). Then a summary opens with points for happiness, health and match, multiplied, for example 119 × 1.60 = "Awesome", 2,124 reputation points (picture `039-adoption-summary.jpg`). Matching signs turn green. Later a thank-you mail comes with a gift of money. There are only two or so different texts (P486).

## 4. The shelter around it

**Reputation.** Points fill stars, up to five. Stars unlock medicines, building levels, more helpers and expansion tickets. The same points place you in a league of the region, the country and the world. The other shelters there are not real players and their numbers never change (N184, P160).

**Inspections.** From time to time an e-mail warns you about five minutes before. The inspector is not seen. If the shelter is clean you get money and reputation. 95 % five times brings an achievement. At the release they came about every 10 hours, since patch 1.0.13 about every hour.

**Dirt.** Cage floors turn dark, litter boxes smell, food boxes and canisters lie around, parcels leave cardboard. You carry rubbish to the container by hand, later you own bins that can be moved.

**Losing.** No animal can die: "It is not possible for an animal to die in our game, it just gets taken away" (developer). If you neglect one for long, it is fetched and you lose reputation. If money and/or reputation get too low, the shelter closes and the save is deleted: P673 writes "money (and/or) reputation". In normal play this almost never happens; Xboxygen says one cannot lose, and P866 writes that it is "hard to loose money" (sic).

**Helpers** (since April 2023). On the computer you hire up to four people, depending on stars. You never see them. Without a job each slows the needs by about 10 %; with a job ("cleaner" or "caretaker") they lose this bonus and now and then sweep, throw away boxes or fill bowls, about one task every five minutes (N365).

**Your own pet** (since April 2023). One animal in the whole game may stay as yours. It cannot be given away for adoption again, follows you, and sleeps on a special cushion in the office. The most-wished change afterwards: "LET ME ADOPT MORE THAN ONE PET PLEASE" (P422, 74 found it helpful).

**Park** (since April 2023). Only dogs can be walked (guide 3226227454): with a dog on the leash you step into the glowing circle at the front gate, agree to go to the dog park and arrive on a second map with a gravel path, tall pines and morning haze (picture `022-walk-in-the-park.jpg`); another glowing circle there leads back; one player calls it "surprisingly large" (P769). Meanwhile the others get hungry (P942), and you cannot pick up poop there (N455).

## 5. Build mode

One key and you float above the ground (pictures `052-build-mode-office-levels.jpg` to `055-furnishing-the-office.jpg`).

- Three tabs: buildings, furniture, decorations.
- A building appears as a green ghost with an arrow for the door on a dotted grid; red means blocked. White clouds puff up when it stands.
- It can be turned and moved later, but not while animals live in it (N435). A moved building leaves some things behind: photos hung in the air for N424.
- To get level 2 you do not improve the old house: you place a new one and sell the old one. Everything inside is lost if you forget to empty it (N455).
- Ground is bought field by field with one expansion ticket each. Tickets come with reputation or from the shop.
- Trees, kerbs and the fountain on the ground could not be removed at the release (N5, N28).
- Everything inside can be shifted freely, millimetre by millimetre. Even the critic of TheXboxHub calls this "surprisingly generous". The most-liked tip: office and clinic beside the gate, to save walking (P149).
- The game does **not** stop while you build. P697 lost two animals during it.

### Physics and loose objects

- Supplies and decorations bought on the computer are loose things with physics, unlike buildings: they "all have physical properties" (P40, translated from Chinese). Empty food boxes, canisters and cardboard lie about until you carry them to the container or a bin. The ball is thrown and the dog brings it back. There is no jumping (N489).
- The physics is shaky. Dropped things sink through the floor (N155, N220, N251, N468) or slide under fixed objects (P312); photos stay hanging in the air after buildings are moved (N424), and things from the bag float after a reload (P55).
- So is collision: dogs stick in fences, doors and walls or walk through walls (P146, P323, N182, N247, N362), the player gets stuck in a wall (N182), and invisible walls stop him while he walks a dog (N306).
- Patches name levitating animals and a levitating syringe (1.0.2, 1.0.3, 1.2.13); patch 1.3.4 (August 2023) put back colliders missing from the park, so that animals and objects no longer pass through trees.

## 6. Puppies and kittens, horses (add-ons)

**Puppies and kittens** need their own houses. They sleep a lot, tumble, run away while you stroke them, bite playfully, eat with a spoon from your hand, get medicine as syrup, and are washed in a small tub on a table. They cannot leave their pen alone. Catching them is hard: they run "like wild horses" (P970, from Chinese).

**Horses** live on their own map with mountains, a ranch, stable, washing place, paddock and its own office and reputation; you get there by clicking the front gate of the main shelter (guide 3226227454). A horse truck brings them. You brush, comb, clean hooves, bring hay and carrots, wash in the bay, lead on the rope, saddle and ride with a stamina bar over low jumps (pictures `085-horse-ranch.jpg` to `093-paddock-under-heavy-clouds.jpg`).

## 7. The first 15 minutes

Put together from GameGrin, LadiesGamers, The Splintering, the task texts in pictures and P19. Minutes are our estimate (guess), the order is certain.

| Minute | What happens | What you learn |
|---|---|---|
| 0 | Main menu. You type a name for the shelter and choose who comes first: dog or cat (picture `002-main-menu-new-game.jpg`) | it is mine |
| 1 | You stand in the empty, sunny yard. Task list in the upper left: "Use WSAD keys to approach the computer" (picture `003-first-view-office-with-first-tasks.jpg`) | walking, the office |
| 2 | Computer: "Take a new animal into your shelter". You read little stories and choose | the list |
| 3 | A horn. The van. You lift the animal out and carry it to its box (picture `008-blue-van-at-gate-with-carrier.jpg`) | carrying |
| 4 | The boxes are empty: order bowls and food in the shop; a drone drops the parcel on the "H" after about 10 seconds (picture `048-drone-drops-parcel.jpg`) | shop, unpacking |
| 5 to 7 | Fill the bowls. Let it eat in peace. Pet it until the ring is full | needs, holding the button |
| 8 to 9 | Take ball or laser, open the box, go to the run, play | second place, fun |
| 10 | The bar passes the fourth heart. Take the camera, take a photo, walk to the scanner beside the computer | the ready sign |
| 11 | Create the advert. People write. Pay for a home visit | matching |
| 13 | Choose a family. The van comes. Carry the animal out | goodbye |
| 14 | Summary with points, then the thank-you mail with money | reward |
| 15 | "Hand over two more animals." After that comes the first building: clinic for cat players, washing station for dog players | the big loop opens |

## 8. How it teaches

- **One task at a time**, at least 17 numbered missions (the patch notes name a "mission task 17"); the last ones ask you to own all buildings of level 1, then 2, then 3. GameGrin: "constantly rewarded with new things to try".
- Arrows and coloured outlines show the thing you need; a pop-up explains each new thing once, and the text goes into the encyclopedia on the computer.
- Missions can be switched off for a new game; saving is blocked in the first part (Xboxygen).
- What it forgets to teach: broom and mop, rubbish, unlocking the camera, tickets (LadiesGamers, P743), the medical chart on key M (N268), the stethoscope (N452). After the last mission the teaching stops all at once and only the stars remain as a goal (P283, retold).
- The worst mistakes of the game were made here: tasks that did not tick off blocked beginners for hours (about 14 reviews between August 2022 and November 2023 alone).

## 9. Difficulty

There are presets (from easy to hard) and a "Modifications" menu that can be opened at any time since July 2022: speed of the needs, friendship, money, missions on or off, even endless money and full reputation (P795, LadiesGamers, developer answers to N506 and N509). "Easy" means more donations but slower friendship (LadiesGamers). The exact numbers of the presets were not found. The real difficulty depends on one thing you choose yourself: how many animals you take.

| Animals at one time | What players say |
|---|---|
| 1 | most efficient; nothing goes wrong (N184) |
| 2 to 3 | the best balance (P182) |
| 6 | "It's a struggle for me to even take care of 3 dogs and 3 cats at once" (N204, 80 found it helpful) |
| 10 | "really crowdy" in the words of the achievement for it |
| 16 | "i cannot handle all of these sick children myself" (P186) |
| 52 | tested by P182: possible and useless |

## 10. Multiplayer

None. The leagues only show invented shelters. About 30 positive reviews wish for co-op. Animal Shelter 2 has it for up to six people (Steam, 2026-12-25).

## 11. Where tension comes from

- **Rings turning red** in several boxes while you stand at the computer.
- **An illness in the litter:** the snot, the line "Toffy doesn't look too good" on the medical chart (picture `080-medical-chart-symptoms.jpg`), the wait for the letter from the vet.
- **The mail about the inspection** with five minutes left and a dirty yard.
- **The countdown** on a sick animal in the list: do I have room and medicine for this one?
- **The choice** between two families that both almost fit.

It is always soft tension. There is no clock over an animal, which fans like: "no time crunch or big money worries" (P459).

## 12. Where laughter comes from

- The doodle portraits in the rescue list: cross-eyed, fat, proud, drooling. "shout out to whoever drew those" (P828).
- The names, invented or typed by the player: "Oopy Goopy, General Munchkin Man, Lil Jim Bob. And worst of all...Larry" (P615).
- Joke quotes on the computer desktop ("Thursday, I guess?"), the "Blepshop", food called "Good Boi".
- Dress-up photos in the studio.
- Bugs that nobody planned: necks that stretch like rubber (N178), heads that clip through shoulders (Pocket Tactics), dogs that hover (Movies Games and Tech).
- Black humour about vet work: "10/10 would stick thermometer up a dog's bum again (for medical purposes)" (P301).

## 13. Where satisfaction comes from

- **Before and after:** a dirty floor becomes light under the broom, a foam dog comes out clean.
- **Rings and sounds:** each ring that fills ends with a small sign and tone.
- **Green signs in the summary** when traits and home fit.
- **The wall of photos.** For P25 a wall full of photos is the best feeling of the game (retold). P149: "I covered my office walls in the pics of animals saved!"
- **The first dog that brings the ball back.**
- **The empty box after the goodbye:** sad for a moment, then there is room for the next one. Players describe this mixture more often than any other single moment.

## 14. How the phone version plays

The phone version is a different, smaller game (pictures `099-mobile-version-care-screen.jpg` to `101-mobile-version-rescue-map.jpg`): four needs instead of six, big buttons instead of walking, a town map with rescue cards that run out, dogs, cats and **rabbits**, levels, two kinds of money, adverts and purchases. It also has a training place on the map and a free walking mode called exploration. 4.1 of 5 stars on Google Play, 4.7 of 5 from 19,000 ratings on the App Store (2026-12-25); players call it "simplified" and "a bit monotonous", find the adverts "quite excessive", the animals "very stiff", and note that it has only two pieces of music.
