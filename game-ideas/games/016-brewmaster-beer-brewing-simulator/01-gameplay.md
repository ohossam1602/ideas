# Brewmaster: Beer Brewing Simulator: Gameplay

The product of this game is beer, and that is **not for ours**. The steps are described here because the play behind them (heat, mix, wait, move, mature, name, deliver) works with any clean product. Numbers in brackets such as (004) point to the pictures in `images/`.

## 1. Small dictionary

| Word in the game | Meaning in plain words |
|---|---|
| Batch | One production run. Small, medium or large |
| Extract | Thick syrup from a tin. Gives sugar and colour without much work |
| Grain | Malted grain from paper sacks. Gives sugar, colour and flavour, but must be soaked first |
| Hops | Green cones in small bags. Give bitterness and smell |
| Yeast | Eats sugar and makes alcohol and bubbles |
| Wort | The sweet hot liquid before the yeast goes in |
| Mash tun | Insulated tub in which grain soaks in warm water |
| Fermentation container | Vessel with airlock in which the yeast works |
| Conditioning container | Barrel or keg in which the product matures and gets bubbles |
| Contamination | Spoilage in percent. Shows as "off" flavour |
| ABV, IBU, SRM | Strength in percent, bitterness, colour |
| Tokens | Money of the game |
| Mastery | Points for the player's own rank |
| Reputation | Points with one of the four client companies |

## 2. Who the player is and what the player does

The player is a nameless beginner. No voice, no face, no hands on the screen. The player lives alone in a large house, gets letters from friends, walks through a few rooms, takes things out of cupboards, fills, heats, pours, connects, waits, reads the result, designs a label and sends the product off. That is the whole job, repeated about 50 to 100 times by a dedicated player (guess, based on the achievements for 25 and 50 finished jobs).

**What one sees:** first person view. Vessels float freely in front of the view when they are picked up (012). Top left a wrist watch with time and date, top right a blue notebook with the tracked job, bottom centre eight slots, bottom right the possible actions, beside the target a panel with name, amount and temperature (004).

**What one decides:**

| Moment | Decision |
|---|---|
| Start of a season | Which of the two new jobs? Which of the two new recipes? What to buy with few tokens? |
| Before work | Follow the recipe, change it, or invent one in the Recipe Creator? Small, medium or large batch? |
| During work | How much of each thing, how hot, how long, lid on or off, how to cool |
| While waiting | How fast time runs, and when to stop it |
| At the end | Which style to aim for, what name and look, whom to give it to |

## 3. The house as a tool

| Place | What happens there |
|---|---|
| Entry with front door | New magazine, letters and the delivery box. The door itself ends the season (021) |
| Workshop kitchen | All real work. Sink with tap, gas ring, cross of work tables, cupboard for equipment, cupboard for ingredients, fridge for hops, yeast and malt (GameGrin, 2022-12-17), radio, calendar (001, 006) |
| Bar and tasting room | Rack for finished barrels, tasting table, shelves (022, 023) |
| Living room ("drawing room") | Fireplace, sofas, second barrel rack, decoration (050 to 053) |
| Cellar | A list on the screen with every finished product, its data card and its label (045). It is a menu, not a place to walk in |

Everything lies within a few seconds' walk. The player cannot leave the house. There is no garden, no town and no shop to visit.

## 4. The work, step by step

There are two methods. The game teaches the short one first.

### Short way ("extract")

The recipes share one pattern. The numbers below belong to the first recipes of the game (recipe texts in the pictures 005, 020, 021 and 038).

| Step | What the hands do | What the simulation does | What can go wrong |
|---|---|---|---|
| 1. Water | Pot into the sink, lid off, open tap, close at 21 L | Tap water has about 10 °C. The pot holds 25 L | Too much or too little. While one looks at the tap, the amount in the pot is not shown |
| 2. Extract | Tilt the tin over the pot. The panel counts grams | Sugar and colour rise | Overpouring. Nothing can be taken back out |
| 3. Small grain bag | Put a mesh bag with special grain into the pot, held by a clamp | Colour and flavour seep out | Left in too long: more colour |
| 4. Boil | Pot on the gas ring, light it, lid off | Water steams away, spoilage is driven out | Lid on: more spoilage |
| 5. Bag out | Take the bag off | Stops the flow of colour | Forgetting it |
| 6. First hops | One bag for 50 minutes | Long boiling brings bitterness | Overshooting when time runs fast |
| 7. Second hops | Another bag for the last 10 minutes | Short boiling brings smell | Same |
| 8. Hops out, cool to 20 °C | Wait, or use a cooler | Spoilage grows while the liquid stays warm | Slow cooling: more spoilage |
| 9. Move | Pour or drain into the fermentation container | Amount, heat and all values move along | "Not enough room" message although the vessel is empty (known bug) |
| 10. Yeast | 150 g of yeast, lid with airlock on | Sugar turns into alcohol, a foam crown appears (018) | Too cold or too hot: yeast works badly or dies |
| 11. Wait | About 15 days at 20 °C | Sugar falls to zero | Leaving it too long: more spoilage |
| 12. Sugar | A little corn sugar, 170 to 200 g | Food for the bubbles | Very much sugar cools the liquid like ice (bug) |
| 13. Move again | Tube to a barrel that stands lower | Gravity pulls the liquid | Target too high: nothing flows |
| 14. Mature | About 21 days | Bubbles build up. Spoilage first rises, then falls again | None |
| 15. Taste and pack | Carry the barrel to the rack or use the prompt | The style check runs | A batch of 16 L was refused as too small until water was added (Steam review, 2022-10-11); the studio's own tip is to add water until the batch is "closer to 20L" (Steam post, 2022-06-15; official FAQ) |

### Long way ("all grain")

Steps 2 and 3 are replaced by soaking grain. This is the hardest part of the game (GameGrin, 2022-12-17), and the point where some beginners stop (09, points 8 and 17).

1. Put about 3 to 9 kg of grain into the mash tun (2.95 kg in the English-Style Mild, 9.15 kg in the Wheatwine; 077, 041). The first tun is a picnic cooler (player guide, 2023); the pictures 013, 016 and 017 show a ribbed orange tub, which the screen of 017 calls Basic Mash Tun.
2. Heat 21 L of water in the pot to 73 to 90 °C, depending on the recipe.
3. Pour 10 or 11 L of it over the grain, so that the mix lands at 65 °C.
4. Hold 65 °C for one hour. The tub loses heat, so hot water must be added in small amounts.
5. Flush with the rest ("sparge") or add 11 L of boiling water ("mash out") to wash out the sugar.
6. Drain about 21 L into the pot and go on with step 4 of the short way.

One player's clever method: set the tub on the floor, the hot pot on the stove above, connect them with a tube, and open the tap for a moment whenever the tub drops to 63 °C (Steam review, 2022-10-01). The game never tells this, although it is the most elegant move in it.

### Batch sizes

| Size | Typical vessels | Remark |
|---|---|---|
| Small | 25 L pot, 21 L barrel | The game begins here. 21 L of water at the start |
| Medium | 50 L vessels, 42 L barrel | Needed for one story step. One experienced player advises to skip this size while tokens are short (Steam review, 2022-10-03) |
| Large | 100 L pots on their own floor burners (055) | Heating and moving take much longer |

## 5. What the simulation keeps track of

The X-ray view shows these values for every vessel, with the current value and the speed of change (007, 010, 019):

undissolved matter, liquid, temperature, colour, strength, bitterness, density now, density at the start, protein, bubbles, contamination, sugar that yeast can eat, sugar that it cannot eat.

On top of these come eight **standard flavours** (Crisp & Clean, Sour & Tart, Dark & Roasted, Malty & Sweet, Fruit & Spice, Off, Smokey, Hoppy & Bitter) and dozens of **flavour notes** such as grapefruit, caramel, pine, mint, honey or toast (024, 025, 039). Each has a strength number. The numbers have no upper limit: a joke batch reached 5,337 on the colour scale, where a normal dark product has 30 to 40 (Game Rant picture).

**What makes one ingredient differ from another.** The cupboard and fridge screens show the data of the selected pack (081 to 085; examples and all hop names in `02-content.md`, section 7):

- **Hop:** alpha acid (the more, the more bitterness from the same weight when boiled), origin country, standard flavours and notes. Dhruva has 23.0 % and tastes of mint and pineapple; Sanborn has 11.0 % and tastes of citrus and stone fruit.
- **Yeast:** attenuation (how much of the sugar it eats), ale or lager strain, best temperature, alcohol limit, and notes of its own. Bavarian White Ale I: 76 %, 21 to 22 °C, limit 10 %, banana and clove.
- **Grain:** yield, colour, protein (much protein makes a cloudy drink), flavours and notes. English pale ale malt: yield 80.5 %, colour 4.0 SRM, low protein.
- **Sugar and other goods:** yield and colour, and flavours of their own.

The calculation is honest enough for real recipes: a producer of the publisher tried an IPA from a printed recipe book, and an IPA came out (Steam post, 2021-08-31). Spoilage was added late, only three months before release (Steam post, 2022-06-23).

Rules that players and pictures confirm:

- **Time matters.** The same hops give bitterness when boiled long and smell when boiled short.
- **Temperature matters.** Hot enough to pull sugar from grain, cool enough for yeast to live.
- **Water steams away** during the boil, so everything else gets stronger.
- **Adding water at the end is allowed** and even part of the official tips. CGMagazine found it odd that this does no harm (2022-10-07).
- **Order is free.** Coffee, cocoa, fruit, spices, honey, syrup or sugar can go into any vessel at any time.
- **Cleaning is almost nothing.** Some of the larger equipment has a "clean" action at the sink (Steam review, 2025-01-05), the last patch made the picnic cooler clean properly (Steam news, 2022-12-15), and a dirty tub put into the cupboard comes out clean (Steam review, 2023-07-29). A player's guide warns that residue left in a pot raises spoilage in the next batch (Steam, 2023).

**What was simplified on purpose:** hardly any cleaning, no bottle filling, no shopping trips, no running costs, no spoiled stock. **What experts miss:** cold storage, dry hopping without spoiling the batch, one kettle for everything, measuring tools (09, points 4 and 11).

**Finer rules, from a player's achievement guide (Steam, October 2022) and its comments:**

- Hops boiled too long lose their taste. The X-ray view shows it while it happens.
- A product can be tasted a few days after fermentation; full maturing is not required.
- Sugar added before maturing raises strength and bubbles a little. Corn sugar brings no taste of its own (it is food for the yeast); burnt sugar, molasses and honey add tastes of their own.
- A batch cannot be destroyed. Only a wrong yeast temperature leaves it without alcohol, and then it is not accepted. (The second guide below names one more way: grain soaked too hot.)
- The style match does not change the reward of a job; only the job's own requirements count (Traditional Chinese guide, 2023, translated). If a job asks for no special style, the player may enter the product under any style it matches.
- A closed pot left standing as fermenter gives very strong bubbles.
- For little spoilage: move by tube, cool with the coil, use good vessels. To get 20 % on purpose (there is an achievement): ferment without a lid, pour half away, top up with water, pour back and forth.
- The counterflow cooler needs four tubes: tap to water in, water out to the sink, and the liquid from the pot through the cooler back into the same pot. No pump (comment of 2025).
- The levers for matching a style: strength by the amount of corn sugar; bitterness by a stronger hop or a shorter boil; colour by darker malt; bubbles by using a keg; flavour notes by boiling hops a little under 10 minutes and cooling fast.

**What a second guide adds (Traditional Chinese, 2023; translated):**

- Grain gives up sugar only between 61 and 69 °C, so 62 to 68 °C is good enough. While the soak lasts, 80 °C or more ruins it for good: what is left is porridge. The soak is finished when the "undissolved" value stops falling. The boiling water of step 5 comes after that and lifts the tun only to about 80 to 82 °C, which does no harm.
- Tap water itself brings about 1 % spoilage; a French guide boils the water first to get rid of it (Steam, November 2024, translated).
- Boil with the lid off: spoilage then falls, but only down to a floor, and after that an open pot picks it up again: once the value stops falling, the lid goes back on, unless a bag or a tube hangs over the rim. It stays on while the pot cools without a cooler. Batches from grain keep a small rest; batches from extract can reach 0.
- Spoilage grows between about 30 and 50 °C, lid or no lid (the guide's part on cooling says 30 to 60 °C), so fast cooling matters. Tubes and pumps spoil less than tipping a pot, which lets air in.
- In the fermenter spoilage rises while there is sugar, rests, then rises again when the sugar is gone. In the maturing barrel it rests, falls, rests and rises; with care it can end below 1 %. Experts skip day by day and stop at the right moment.
- Bubbles come from the sugar added before maturing: more sugar, more bubbles and also more strength. Without any sugar a barrel ends at about 0.7 volumes. A steel keg with a gas tank sets the bubbles directly, with no sugar.
- Hop taste fades after 10 to 18 minutes of boiling. Between 83 and 93 °C it stays while bitterness still comes out. Hops added cold give taste and no bitterness.
- Several yeasts may go into one batch, and a heat mat can switch which of them works.

## 6. Time

| Tool | What it does |
|---|---|
| Watch (010) | Time runs at 0, 1, 2, 5, 10, 100, 200, 500 or 1000 times normal speed. The player can go on walking and working |
| Calendar on the kitchen counter | Skips whole days, for fermenting and maturing |
| Front door | Ends the season. Works only after the newest magazine was opened and at least one product was tasted (patch of 2022-12-15, Steam review 2022-10-06) |

There is no limit. A season lasts as long as the player likes: a Chinese reviewer reports from "day 137 of winter" (our translation, Steam review, 2022-10). Jobs have no deadline inside the season. The only penalty of the watch is one's own hurry: at 200 times speed a minute too long ruins the plan. There is no timer, no alarm and no *stop at 50 minutes* button, which 13 reviewers miss (own count, of 1,185 texts).

## 7. Handling and physics

- **Picking up:** look at a thing, press the button, and it floats in front of the view. Eight slots hold tubes, bags and even whole barrels.
- **Lids:** a lid can only be taken off or put on while the vessel stands somewhere.
- **Pouring:** the vessel tilts step by step. On PC the mouse wheel does it, on a controller the shoulder buttons. A counter shows how much is left and how much was poured. One step pours more than many want. The accessibility menu has a slider for pouring sensitivity which starts at 2x; one player writes that turning it down solves this (Steam review, 2026-10-05); no other review names the slider.
- **Gravity:** a tube carries liquid only from a higher to a lower vessel. A pump is meant to remove this limit.
- **Heat:** gas ring, floor burners, electric kettles with thermostat, heat mats under the fermenter. Lids and better tubs hold the heat longer. A fermenter in front of the fireplace stays at 20 °C, says one player. Another saw "no effect" with a vessel beside the heating (N40, 2022-10-05).
- **Cooling:** waiting, a metal coil placed in the pot with cold water running through it, later two kinds of through-flow coolers (all five in 095).
- **Spilling:** overflow makes puddles that fade away. Fire, injuries or broken glass were not found in any picture or review.
- **Furniture:** a build mode freezes the normal rules, shows a blue frame and paints the piece red when it cannot stand there (046).

The physics are quiet helpers, not a joke machine. The studio names this as a clear choice: no slapstick (Steam post, 2022-09-22).

## 8. The result

When a barrel is ready, the scene changes to a dark table with bottle, glass, grain and cones. Four pages follow:

1. General look and values (page 1 was not found as a picture).
2. **Taste:** slider from sweet to bitter, radar chart, notes (025).
3. A further page of values (not found as a picture).
4. **Summary:** the five closest styles with percentages, a stamp "Recipe match", all key values (024).

The style percentage is the share of ticks in a checklist: key ingredient, density at start and end, strength, bitterness, colour, bubbles, standard flavours, notes, clarity, body. It opens when the pointer rests on a style on the result page (026); the same ranges can be looked up beforehand in the Brewpedia (in the story mode only once its articles are unlocked; patch of 2022-10-14). The player then chooses under which style to enter the product. This was a deliberate idea, because real styles overlap (Auroch Digital blog, 2023-01-16).

After that the player gives it a **name**, picks one of the unlocked **bottles** and **glasses**, and builds a **label** from background, picture, banner and texts with sliders for place, size, colours and gradient (027, 028). A sample bottle can be taken along and placed on any shelf (030). No one ever drinks on screen; the store page states this as a rule.

## 9. Goals

### Letters (the story)

Five friends write 26 letter tasks (Jeff 6, Rosa 5, Pat 5, Mei 5, Kristoff 5; player guide on Steam, October 2022). When all are done, Jeff offers one last job. Confirmed goals: make the first batch with extract; finish a job; enter a contest; make a product of a certain family (IPA); make one with the long method; own a medium set of vessels; get contamination below 10 %; use a plate cooler; finish a "Very Difficult" job for one company. Details in `05-story-and-characters.md`.

### Jobs

Two per season, in the magazine and in the journal (035, 036, 037). A job has a short story, one to three requirements, one bonus requirement, a reward, a bonus reward and a difficulty label.

| Kind of requirement | Example |
|---|---|
| Batch size | "Batch Size is Small" |
| Ingredient | "Use the ingredient Dark Malt Extract" |
| Flavour note | "Contains the Flavor Note Citrus" |
| Number range | "ABV is between 1.0% and 3.0%" |
| Style | "Beer Style is Piwo Grodziskie" |
| Pattern of flavours | "Contains at least 5.0 Flavors of strength 5.0 or above", where notes and standard flavours both count (037); all flavours between 3 and 7, and at least five of them; one named flavour strongest and another weakest, at most 1 point apart (the last two from Chinese reviews, translated) |

The last kind leads to strange tricks. For the "small difference" job a player simply made something close to plain water, because then all flavours are near zero (Steam review, 2022-10-06). A skipped job costs only its pay and comes back in another season, writes one reviewer (Steam review, 2022-10, translated); the guides say it only of contests.

### Contests

One contest per year. It is announced in the magazine and decided at the end of winter. The jury looks at style match, contamination and its own wishes, for example a weakness for caramel (043) or a dislike of biscuit taste (072). There are prizes for three places (072). Who comes second meets the same contest again later until it is won; there are seven contests, and very hard ones appear after about 35 finished barrels (player guide). First place is possible without meeting every wish, because the style match counts most (Steam review, 2026-05-13).

### Companies

Four local companies place adverts and orders. Reputation with each of them grows through the levels Unknown, Friend, Colleague and Partner and brings gifts (073). From Colleague on there is one "commercial slot": one of the player's products is then sold by that company, earns tokens again and again, and gets a public rating (the rating app Untappd is named as partner for this). The rating arrives in the next season; what it depends on is never explained (player guide).

### Own goals

At least 50 styles can be collected, 77 hops (by a player's list), at least 50 grains and 30 yeasts can be bought, and own recipes can be written, saved and shared through the Steam Workshop.

## 10. Winning, losing and difficulty

- **Winning:** the story has an end but no final scene that any source shows. When all five letter chains are finished, Jeff offers one last job, to brew anything one likes ("The Joy of Brewing", achievement "Brewer's Journey"). After that the seasons go on.
- **Losing:** impossible. A bad batch costs only time, because ingredients never run out. One player left every lid off for weeks and still got a passable result (Steam review, 2022). The worst failure named is grain soaked too hot (above).
- **Difficulty settings:** none that change the simulation were found. Steam lists "Adjustable Difficulty". The options menu has tips in three steps: all, advanced only, off.
- **How it gets harder:** first the recipe fits the job, then it fits almost, then no recipe fits and the player must build one from the ingredient data. Some players describe a wall in the middle: official recipes stop reaching the needed percentage (09, points 6 and 16: 43 and 21 texts).
- **Labels:** Straightforward, Average, Challenging, Very Difficult.

## 11. Other people

Nobody ever appears. No customer enters, no friend calls. People exist as letters, job texts, contest cards and ratings. Judges and companies "behave" only through fixed preferences. This keeps the calm, but some miss people, customers and a reason to go on (09, points 10 and 12).

## 12. Playing with others

There is no multiplayer. Recipes can be shared through the Steam Workshop (PC only). Five reviewers ask for playing together; one of them wants home brewers to help each other with their batches (Steam reviews, 2022 to 2026).

## 13. Free mode ("Creative" or "Free Play")

Everything is unlocked: 160 recipe pages (two pages per recipe, so about 80 recipes; own count from the page numbers in the pictures), all vessels, all furniture, all articles. The tap and the stove work faster than in the story mode (Steam review, 2025-04-09). The date runs from 1 January instead of seasons. There are no jobs and no letters. Real home brewers use this mode to try their own recipes.

**Warning for our own design:** two players lost their story save when they tried the free game (Steam reviews, 2022-10 and 2026-02); one of them adds that there was no warning.

## 14. The first 15 minutes

Put together from pictures 002, 003, 020, 035, 036, two more pictures of the first two seasons (Steam community, Russian version), the official tips and reviews of the opening. Minutes are estimates (guess), for a player who uses the watch.

| Minute | What happens |
|---|---|
| 0 | Day 1 of spring, about 10 in the morning. The player stands in the stone entry. Jeff's letter fills the screen: welcome, brewing is an art, anyone can begin. Goal: "Brew a beer using the extract brewing method." |
| 1 | Two boxes appear on the left: story goal and lesson goal, with one short sentence on how to do it. The first recipe and its ingredients are already there; nothing has to be chosen or bought. |
| 2 | Small brew pot out of the cupboard, into the sink, lid off, tap on. "Fill Brew Pot (Small) with 21.00 L of water." In real time this takes about three and a half minutes (Steam review, 2025-04-09). A tip says that the watch can speed up time. |
| 4 | Pot on the gas ring. Without the watch, heating takes two hours in the game. |
| 5 to 6 | Extract from the tin, small grain bag, boil, bag out. |
| 7 to 9 | Two bags of hops, one long, one short. First real test of attention with the watch at high speed. |
| 10 | Cooling to 20 °C, pouring into the white fermenter, yeast, lid on. |
| 11 | Calendar: skip 15 days. |
| 12 | Sugar in, tube from the fermenter on the table to the barrel on the floor. Skip 21 days. |
| 13 | Tasting table, radar chart, percentages. First name, first label. |
| 14 | A message celebrates the first own product and says: go on trying things, and use the front door when you are ready. It is now about day 37 of spring. |
| 15 | Summer. A new magazine lies in the entry: two jobs, new recipes, articles. Jeff's tip under each job names the fitting recipe. Purse: 150 tokens. New goals: finish a job, buy the missing ingredients in the catalogue. They lie in a parcel by the door (021). |

So the whole first season is one guided batch, and the freedom begins with the second season. That is a good order: first the hands learn, then the head gets choices.

Reviewers report this opening very differently. One complete beginner calls it a simple step-by-step lesson. Others got stuck after ten minutes, because an ingredient could not be bought or the message "not enough room" blocked the pouring step (09, point 9). One player waited a whole real hour for the water to boil, because they had not seen that time can be sped up (Steam review, 2022-10-03).

## 15. How the game teaches itself

| Means | Works well | Works badly |
|---|---|---|
| Lesson box with one goal at a time (002) | Clear, never more than one new thing in the first batch | Ends after the first cycle. The difficult soaking method gets only text |
| Recipe list on the screen | Shows the current step in white, others grey | Steps must be ticked by hand. The list is hidden while the cupboard or the fridge is open; the screen's header then gives only the recipe's name (081) |
| Jeff's tip on job cards | Names the right recipe | Later cards give only vague hints |
| Orange words | Open an explanation everywhere, in letters, magazine and recipes | None noted |
| Brewpedia | Articles on terms, tools, styles, history; shows the full range of values for a style | Hidden in the journal. Must be unlocked in the story mode |
| Magazine articles | Loved. Teach history while water boils | None noted |
| X-ray | Shows cause and effect live | Too many numbers for a beginner |
| Order of tools | The player feels the trouble of slow heating and cooling first and gets better tools later. One reviewer with 99 hours praises exactly this | Some tools (pumps, chillers) come without a lesson |

## 16. Where tension, laughter and satisfaction come from

**Tension** is mild and comes from two moments: watching the counter creep to the wanted gram, and running time at high speed while the clock nears the right minute. The tasting page adds a short moment of hope: will it be 79 % or 80 %?

**Laughter** comes from the players, not from the game. It lets them do nonsense and answers with a serious face:

- A honey drink instead of the ordered product: "I gave them a bucket of mead instead of beer and got the job completed." (P191)
- Too little coffee taste in a finished batch? One player boiled coffee and poured it into the keg: "Don't tell anyone, but I think I got away with it." (P721)
- About twenty 100-litre pots boiling side by side in the workshop (055).
- Names and labels with puns, from "BananaRama" to "Mug O' Joe" (030).

**Satisfaction** has four sources: the look of the liquid (032, 034), the green stamp and the rising percentage (024), the full shelf of own bottles (030), and the feeling of having understood something real. "I felt so accomplished finally making an American Pale Ale," writes one player (P184).

**Boredom** comes from the same place: water that boils in real time, walking for each ingredient, scrolling for each gram, and the hundredth batch that needs the same clicks as the first.

## 17. What a designer should keep in mind

1. The core is a chain of small physical acts with exact numbers. It is satisfying the first ten times and needs help or variety after that.
2. The simulation is deep, but the player sees it as a table. The best moments are the ones where one can see, hear or almost smell it.
3. Free ingredients and no failure make people brave. The price is that nothing feels precious.
4. The result comes as a report. A face that tastes and smiles is missing.
