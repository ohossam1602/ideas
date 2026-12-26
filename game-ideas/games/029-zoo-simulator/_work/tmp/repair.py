import io, sys, os
sys.stdout.reconfigure(encoding='utf-8')
base = 'D:/Omar Games/games/029-zoo-simulator/'
E = []
def r(f, old, new):
    E.append((f, old, new))

f = '01-gameplay.md'
r(f, "- **Losing:** not possible as far as any source tells. The worst that happens is that neglected animals are taken away, guests write bad opinions and money comes slowly.",
"- **Losing:** not possible as far as any source tells. What is known to happen: neglected animals are worth less when given away (diary of 23 May 2024), guests write bad opinions and money comes slowly. One player says \"you get them taken if you neglect them\"; that player fears it and does not report that it happened, and nothing else confirms it.")
r(f, "An animal can later be moved to another enclosure or given to another zoo, but only at the office computer.",
"An animal can later be moved to another enclosure or given to another zoo. One forum player says this works only at the office computer, not on the tablet; the press test says the tablet does everything but adopting.")
r(f, "| Need | Rises with | Sign over the head |", "| Need | Rises with | Sign |")
r(f, "| Thirst | water in the basin | a water drop (guess: the sign used on the pages) |", "| Thirst | water in the basin | a water drop |")
r(f, "| Relax | scratcher, plants, no broken things near | not seen |", "| Relax | scratcher, plants, no broken things near | a calm face with shut eyes |")
r(f, "| Fun | the right toys for the species | not seen |", "| Fun | the right toys for the species | a laughing face |")
r(f, "| Social | the right number of companions | not seen |\n",
"| Social | the right number of companions | two speech bubbles |\n\nThe signs are those of the computer page in `069-moving-an-animal-to-another-zoo.jpg`. The makers' diary of 13 July 2023 says that every need, and an empty food or water supply, shows as a cloud over the head; of these clouds only those for hunger are pictured.\n")
r(f, "- With many open enclosures repairs become the main work. One player reports 11 pens and no quiet minute; another had four and already could not keep up.",
"- With many open enclosures repairs become the main work. A player with only four pens already could not keep up with the running about; in the forum another wrote \"One person can not keep up with everything.\" (topic \"zoo keeper wanted\", 28 July 2024).")
r(f, "The makers' diary of 19 September 2023 says that acting on them raises the zoo's rating and ignoring them may stall it.\n",
"The makers' diary of 19 September 2023 says that acting on them raises the zoo's rating and ignoring them may stall it.\n\nPictures from before release show a scale of five stars (`066-map-to-choose-an-enclosure.jpg`, `067-map-panel-with-possible-species.jpg`, `070-zoo-status-page.jpg`); in the finished game the zoo's reputation goes to three stars (trophies, tasks, reviews).\n")
r(f, "- Wishes appear as clouds: burger, drink, toilet.",
"- Wishes appear as clouds; the one pictured shows a burger, fries and a drink (`084-guest-wants-food.jpg`).")
r(f, "Tigers, lions, hyenas and coyotes can live together; fennecs can live among elephants.",
"One player reports that tigers, lions, hyenas and coyotes can share a pen, and fennecs can live among elephants.")
r(f, "The game runs in real time without pause of its own.",
"The game runs in real time, as two players say; whether it can be paused was not found.")
r(f, "The orders are proven by pictures; the minutes are a guess.",
"The order lines are read from pictures, except for the first animal (minutes 11 to 14), where only the result is pictured. The minutes are a guess, and so is whether washing comes before or after that animal.")
r(f, "- An offer with a rare animal runs out in seconds.",
"- An offer with a rare animal runs out within minutes (the three timers in `068-adoption-list.jpg` show 4:58 to 27:32).")
r(f, "| Right climate, water, land | the enclosure never tells its values; no loss reported |",
"| Right climate, water, land | the enclosure never tells its values; no loss reported, though one German player says the surroundings must suit the species |")
r(f, "| Who can live with whom | every mix works |",
"| Who can live with whom | no penalty seen for the mixes players tried, although the map names which species a pen takes |")
r(f, "| Tool upgrades | the tools are hardly needed by then |",
"| Upgrades for shovel and hammer | these two have no work once all pens are open; welder, wrench and drill stay in use |")

f = '02-content.md'
r(f, "The last column shows how many Steam players have opened the enclosure; it is also the best sign of the usual order of play.",
"The last column shows how many Steam players have opened the enclosure. The first three come in the guided order; after that pens are opened in any order, so the later shares only show which pens more players have opened.")
r(f, "**What is new in each one.** Sunny Savannah teaches welding, washing, decorating, the food machine and the rating. Forest Burrow teaches the encyclopedia, adoption by size, naming, water and food.",
"**What is new in each one.** Sunny Savannah teaches welding, washing, decorating, the first animal (a rhino, released and named), the food machine and the rating. Forest Burrow adds the encyclopedia and adoption by size, and orders naming, water and food once more.")
r(f, "`071-encyclopedia-gorilla.jpg` | seen in Far Oasis |",
"`071-encyclopedia-gorilla.jpg` | plant eater: leaves, fruit, bamboo shoots, roots (encyclopedia); seen in Far Oasis |")
r(f, "| Tablet | office in the pocket: all pages except adoption, plus map, quick travel and camera | bought early |",
"| Tablet | office in the pocket: all pages except adoption, plus map, quick travel and camera | bought early; whether animals can be moved from it is disputed (the press test: all but adopting; one forum player: moving works only at the computer) |")
r(f, "A tool that has not been bought yet stands at level 0 in the upgrade page; buying it makes level 1; level 3 is the end.\n",
"A tool that has not been bought yet stands at level 0 in the upgrade page; buying it makes level 1; level 3 is the end.\n\n**What an upgrade does.** The shovel carries more (2, 3, then 4 loads). What the levels change for welder, hammer, drill, wrench and food dispenser was **not found**: only the shovel's cards are pictured (`072-tool-upgrades-shovel.jpg`, with \"Bag Capacity\" and an empty line \"Special\"). The makers say upgrades make work \"easier, quicker and more enjoyable\" (diary, 24 January 2024), the press test that upgraded tools work more efficiently, one player that they save some time. Looked in: shop and upgrade pictures, all 55 diaries, 197 reviews, the forum, the press test, two web searches.\n")
r(f, "Bought goods lie in the warehouse at once.",
"**What the materials are for.** Bars go into a gate with a hole and are welded. The use of Steel Mesh, Bamboo, Straw and Timber Plank was **not found** (looked in: the shop picture, all 55 diaries, 197 reviews, the forum, the press test, two web searches). In `065-shop-with-buying-question.jpg` all four are greyed as \"Out of stock\" (guess: each can be bought once a pen needs it).\n\nBought goods lie in the warehouse at once.")
old_orders = """| 4 | buy, fetch, place and fill the food dispenser |
| 5 | Forest Burrow: read the size in the encyclopedia, adopt a fitting animal, free and name it, give water, buy vegetables and fruit |
| 6 | remove the tap with the wrench, mount a water dispenser |
| 7 | read the first opinion |
| 8 | adopt 6 different species and repair 6 enclosures |
| 9 | build 15 facilities and make 6 renovations |
| 10 | make 10 renovations and adopt 10 different species |
| 11 | adopt 20 animals and repair 9 enclosures |
| 12 | reach 3 stars of reputation |

Read from players' pictures. The order of 1 to 7 is sure; the order of 9 to 11 is a guess."""
new_orders = """| 4 | first animal: a White Rhino for Sunny Savannah, released and named (the wording of this order was not found) |
| 5 | buy, fetch, place and fill the food dispenser |
| 6 | Forest Burrow: read the size in the encyclopedia, adopt a fitting animal, free and name it, give water, buy vegetables and fruit |
| 7 | remove the tap with the wrench, mount a water dispenser |
| 8 | read the first opinion |
| 9 | adopt 6 different species and repair 6 enclosures |
| 10 | build 15 facilities and make 6 renovations |
| 11 | make 10 renovations and adopt 10 different species |
| 12 | adopt 20 animals and repair 9 enclosures |
| 13 | reach 3 stars of reputation |

Read from players' and store pictures. Steps 1 and 2 certainly come first. The first animal comes before step 5: two rhinos already eat in Sunny Savannah while that step is open (`038-rhinos-eating-while-you-pour.jpg`), and more Steam players have a first animal (86.6%) than have repaired Forest Burrow (75.1%). It may even come before step 3: an early map picture offers a rhino for Sunny Savannah while the pen is repaired but still marked \"Cleaning needed\" (`066-map-to-choose-an-enclosure.jpg`). The order of the other steps is our reading of the pictures (guess), least sure for 10 to 12."""
r(f, old_orders, new_orders)

f = '03-progression-and-economy.md'
r(f, "**The big loss** is between the third enclosure (64.9%) and the fourth (42.2%). One third of the players who came so far stop here. As far as the order list shows (guess), this is the moment when the guided steps end and the first \"do six of everything\" order starts.",
"**Where players stop cannot be read exactly from these shares.** 88.1% repaired the first pen, 75.1% the second, 64.9% the third. After that pens are opened in any order (one player: \"I could choose the enclosures\"), so 42.2% (Secluded Grove) is one named pen and not \"the fourth\": the share who opened any fourth pen is at least 42.2% and may be as high as 64.9%. The later pens one by one stand between 29.1% and 42.2%. Guess: a good part stops when the guided steps end and the first \"do six of everything\" order starts.")
r(f, "- Animals are taken away when neglected, but the game does not always tell what is wrong. One player saw 90% of his animals with red sleep bars and never found out what the hint \"Free favorite place to sleep\" asked for.",
"- The game does not always tell what is wrong. One player saw 90% of the animals with red sleep bars and never found out what the hint \"Free favorite place to sleep\" asked for; the same player fears losing them, saying that neglected animals are taken away (one report, not confirmed).")
r(f, "- Tool upgrades cost money and bring little, because the tools are hardly used any more by then.",
"- Some upgrades feel wasted: shovel and hammer have no work once every pen is open (two players call upgrading such tools pointless), while welder, wrench and drill stay in use.")
r(f, "- Rules that look important (climate, company, closed gates) cost nothing when ignored. This makes good care feel pointless.",
"- Rules that look important (company, closed gates) cost nothing that players noticed when ignored, and whether climate counts is disputed. This makes good care feel pointless.")
r(f, "- Put a new kind of work into every third enclosure, exactly where players now leave.",
"- Put a new kind of work into every third enclosure, so that the end of the guided orders is not the end of new things.")

f = '04-art-and-look.md'
r(f, "- All animals of one species share one model. Lions exist only as males. Players noticed both.",
"- All animals of one species seem to share one model (guess from the pictures: the two rhinos in `038-rhinos-eating-while-you-pour.jpg` and the two ostriches in `054-two-ostriches.jpg` look alike; no review or forum post says it). Lions exist only as males; players noticed that.")

f = '05-story-and-characters.md'
r(f, "They hardly react to the player; the one exception is the washer, with which you can spray them (achievement \"I can't swim!\").",
"No source tells of any reaction to the player. You can spray them with the washer (achievement \"I can't swim!\"), but how they take it is not reported.")
r(f, "Sunshine without evening, no danger, no loss except neglected animals that are taken away.",
"Sunshine without evening, no danger and no known way to lose (only one player says that neglected animals are taken away; not confirmed).")

f = '00-overview.md'
r(f, "4. Visitors pay at the gate, eat at your stands, fill donation boxes and write opinions, and that money pays for the next enclosure, animal, building or renovation.",
"4. Visitors pay at the gate, fill donation boxes and write opinions, your stands earn on their own although guests are hardly seen using them, and that money pays for the next enclosure, animal, building or renovation.")

f = '07-controls-and-interface.md'
r(f, "lacks adoption and the \"i\" page, and has map and camera instead.",
"lacks adoption and the \"i\" page, and has map and camera instead. Whether animals can be moved from the tablet is disputed (press test: it does all but adopting; one forum player: moving works only at the computer).")

f = '09-what-players-disliked.md'
r(f, "- **What:** the washer is taught, sold and then never needed; hammer and drill are idle once all pens are open; their upgrades are wasted.",
"- **What:** the washer is taught, sold and then never needed; shovel and hammer have nothing to do once all pens are open, so upgrading them feels wasted. Welder and wrench stay in use at every repair, and the drill still mends information boards, which wear out too (diary of 23 May 2024; two players count boards among the repairs).")
r(f, "- **How often:** neg 6, pos 6; 3 also call the upgrades pointless.",
"- **How often:** neg 6, pos 6; two also call upgrading such tools pointless.")
r(f, "- **Why:** dirt does not come back, and after the last gate no wall is left to break.",
"- **Why:** dirt does not come back, and once the last pen is open no wall or rubble is left.")
r(f, "- **What:** open gates, wrong neighbours, wrong climate, traits: nothing happens.",
"- **What:** open gates and traits do nothing, and no penalty was seen for the mixes players tried (lion, coyote, hyena and tiger together; fennecs among elephants). Whether climate counts is disputed: one German player says the surroundings of a pen must suit the species, another that the keeping rules are ignored.")
r(f, "### 20. Small things\n\n",
"""### 20. Small things

- **What:** single faults that few players name (table).
- **Why:** each gets in the way of something done again and again: the Portuguese lesson calls a mouse button \"BIR\" and one player could not tell what that is; a broken side gate does not open, so one has to walk round to weld it from outside; the drill game comes back with every board (that this is what a short last polish leaves behind is my reading: guess).
- **Quotes:** \"The drill mini game is pointless and annoying, can we just drill things please?\" / \"There were small quirks with the translation/typo's but besides that it was a fine product!\"
- **For a new game:** play each repeated action a hundred times and read every language on screen before release; let a mini game be switched off.

""")
r(f, "some upgrades not worth it", "some upgrades better than others")
r(f, "| \"You don't want your lions next to your monkeys\" | Dec 2022 | every mix works (point 12) |",
"| \"You don't want your lions next to your monkeys\" | Dec 2022 | no penalty seen for the mixes players tried (point 12) |")
r(f, "| Lost the thread | a third of players stop between the third and the fourth enclosure, where the guided orders end |",
"| Lost the thread | \"it is no longer quite clear what to do next\" after the lesson (translated) (Russian); guess: some stop where the guided orders end, but the trophies cannot show how many (file 03) |")

f = '10-similar-games.md'
r(f, "In Zoo Simulator the upgrades come when the tool is no longer needed.",
"In Zoo Simulator the shovel's upgrades open early (at two and four open pens), but shovel and hammer have no work left once all pens are open.")

f = '11-how-ours-could-be-better.md'
r(f, "### 7. A new chapter where players now leave", "### 7. A new chapter when the guided part ends")
r(f, "*Answers 09-1, 09-2 and the loss between the third and fourth enclosure in file 03.*",
"*Answers 09-1 and 09-2, and the fall in play after the guided orders that file 03 guesses at.*")

f = '12-sources.md'
r(f, "| https://steamcommunity.com/app/2129220/discussions/0/4511002532251565149/ | cricket sound, slider for background noises |\n",
"| https://steamcommunity.com/app/2129220/discussions/0/4511002532251565149/ | cricket sound, slider for background noises |\n| https://steamcommunity.com/app/2129220/discussions/0/4511002214527115596/ | wish for zoo keepers; players who could not keep up; the makers' answer about the gardener |\n| https://steamcommunity.com/app/2129220/discussions/0/4511002214536638543/ | crash at loading on release day and the makers' request for machine data; nothing on the rules of play |\n")
r(f, "- Pictures of the African buffalo and the fennec,",
"- What Steel Mesh, Bamboo, Straw and Timber Plank are used for, and what the upgrades of welder, hammer, drill, wrench and food dispenser change: not in the diaries, pictures, reviews, forum or press test, and two later web searches found nothing.\n- Pictures of the African buffalo and the fennec,")
r(f, "| Dates, prices, conditions of achievements, updates | read in at least two places |",
"| Dates, prices, updates | read in at least two places |\n| Conditions of achievements | 26 on Steam's page and in the PlayStation list; the other 14 from that list (gamerguides.com) alone |")

f = 'images/index.md'
r(f, "shows the steps of the first adoption: encyclopedia, adopt, release and name, water, buy vegetables and fruit.",
"shows the steps of the adoption in Forest Burrow (the first animal of all came to Sunny Savannah before it): encyclopedia, adopt, release and name, water, buy vegetables and fruit.")
r(f, "Shows two weak points at once: any mix of species is allowed, and bodies pass through each other.",
"Shows two weak points at once: species with nothing in common share one pen, and bodies pass through each other.")

# apply: all files are checked first, nothing is written if one text is not found exactly once
files = {}
for fn, old, new in E:
    if fn not in files:
        with open(base + fn, encoding='utf-8', newline='') as h:
            files[fn] = h.read()
bad = []
out = dict(files)
for fn, old, new in E:
    s = out[fn]
    if '\r\n' in s:
        old = old.replace('\n', '\r\n'); new = new.replace('\n', '\r\n')
    c = s.count(old)
    if c != 1:
        bad.append((fn, c, old[:90]))
        continue
    out[fn] = s.replace(old, new)
if bad:
    print('NOT FOUND EXACTLY ONCE:')
    for b in bad: print(' ', b)
    sys.exit(1)
for fn, s in out.items():
    with open(base + fn, 'w', encoding='utf-8', newline='') as h:
        h.write(s)
print('applied', len(E), 'replacements in', len(out), 'files')
