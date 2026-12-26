base = "D:/Omar Games/games/024-slime-rancher/"
cache, fails = {}, []

def sub(name, old, new):
    if name not in cache:
        cache[name] = open(base + name, encoding="utf-8").read()
    n = cache[name].count(old)
    if n != 1:
        fails.append((name, n, old[:70]))
        return
    cache[name] = cache[name].replace(old, new)

G = "01-gameplay.md"
sub(G, "- **Knock-out:** you are not dead. You wake up in the house at 6:00 the next morning, and what was in your slots is lost, also in Casual mode (N982, P520).",
    "- **Knock-out:** you are not dead. At least 12 hours pass and you wake up in the house at 6:00, so a knock-out after 18:00 costs the whole next day as well (TV Tropes). What was in your slots is lost, also in Casual mode (N982, P520).")
sub(G, "upgrades to 250 each, 350 health with the club.\n", "upgrades to 250 each, 350 health with the club.\n- **Health** comes back by itself, quickly, after a few moments without damage (TV Tropes).\n")
sub(G, "The world is seven zones around the ranch, joined by", "The world is eight zones around the ranch (one of them a computer copy), joined by")
sub(G, "| 5:00 | one gilded ginger grows somewhere in the Glass Desert |", "| 5:00 | a new gilded ginger grows in the Glass Desert; the old one is pushed out and rots after 12 hours (TV Tropes). Since version 1.3.2 the patch notes speak of two places a day |")
sub(G, "angry brows (011, 034).", "angry brows (019-tabby-slimes-and-a-pink-slime.jpg, 034-feral-largos-behind-a-skull-sign.jpg).")
sub(G, "pictures 009, 010, 011, 013, 014)", "pictures 009, 010, 012, 013, 014)")
sub(G, "two stations per expansion, and stop after about a day until you splash them with water.", "two stations per expansion, cannot use warp depots (TV Tropes), and stop after about a day until you splash them with water.")
sub(G, "of a kind that eats the bait or a pink one. One use only.\n", "of a kind that eats the bait or a pink one. One use only.\n- **Utilities:** med station, water turrets, spring and dash pads, slime baits, taming bell and more; what each does and costs stands in 02, section 7.\n")

C = "03-progression-and-economy.md"
sub(C, "| 10 | one key and quantum plorts for the statues | Glass Desert |", "| 10 | a slime key and 5 quantum plorts for the portal statues (Steam guide) | Glass Desert |")
sub(C, "over 5 million players by January 2019 (Vice).", "free on the Epic Games Store for two weeks in March 2019 (TV Tropes); over 5 million players by January 2019 (Vice).")
sub(C, "| Gilded ginger | one a day in the Desert | 5 gold plorts |", "| Gilded ginger | a new one every day in the Desert | 5 gold plorts when fed to a gold slime |")
sub(C, "The same work earns thirty times as much with the last pen.", "Puddle slimes need no food at all, only water, and TV Tropes calls them \"absolutely broken in terms of income\".\n\nThe same work earns thirty times as much with the last pen.")

A = "04-art-and-look.md"
sub(A, "003-painting-rad-slime-and-puddle-slime.jpg, 005-painting-crystal-slime-volcano-cave.jpg.", "003-painting-rad-slime-and-puddle-slime.jpg, 004-painting-hunter-slime-at-night.jpg.")
sub(A, "See 018-pink-slime-towers-in-the-reef.jpg and 011-first-corral-pink-slimes-stack-up.jpg.", "See 018-pink-slime-towers-in-the-reef.jpg and 042-fully-upgraded-corral-with-pink-slimes.jpg.")
sub(A, "| Rock | sky blue #3B92C5, grey half-clear spikes on the back | 043-rock-corral-with-net-at-dusk.jpg |", "| Rock | strong blue, grey half-clear spikes on the back | 041-pink-rock-largos-and-rock-plorts.jpg, 049-spring-pad-throws-a-rock-slime.jpg |")
sub(A, "In masses they look like sweets: 050-plorts-spill-out-of-the-corral.jpg.", "In masses they look like sweets: 104-phosphor-slimes-fill-the-grotto.jpg.")
sub(A, "- **Clothes:** snorkel, party hat, star glasses are simply set on the face (023-pink-slime-with-scuba-fashion.jpg, 037-party-gordo-with-hat-and-star-glasses.jpg).",
    "- **Clothes:** snorkel, party hat, star glasses are simply set on the face (023-pink-slime-with-scuba-fashion.jpg, 037-party-gordo-with-hat-and-star-glasses.jpg).\n- **A guest for one season** is told apart by material alone: the December twinkle slime is a clear soap bubble with rainbow colours and sparks inside, not a solid drop (110-twinkle-slime-of-the-winter-event.jpg).")
sub(A, "(060-range-exchange-machine.jpg), Ogden, Mochi, Viktor (065-ogden-exchange-kookadoba.jpg, 066-mochi-exchange-quicksilver.jpg, 067-viktor-exchange-bug-reports.jpg).",
    "(060-range-exchange-machine.jpg), Ogden, Mochi, Viktor (065-ogden-exchange-kookadoba.jpg, 066-mochi-exchange-quicksilver.jpg, 067-viktor-exchange-bug-reports.jpg). When one of them talks, the portrait stands large at the left over the blurred world (101-talk-window-with-bob.jpg).")
sub(A, "| Ogden's Retreat | #20414A, #2D5569 at dusk | plank paths, torches, a tree in a glass bulb: old and homely | 085-ogdens-retreat-at-dusk.jpg |",
    "| Ogden's Retreat | #20414A, #2D5569 at dusk | plank paths, torches, a tree in a glass bulb: old and homely | 085-ogdens-retreat-at-dusk.jpg |\n| Viktor's Workshop | dim teal light, warm roof window | round hall under a ribbed metal dome, benches with machines, loose cables, orange soil plots in the floor | 109-viktors-workshop-from-inside.jpg |\n| Slimeulation | the known zones in cold blue and grey, poison green for faults | walls of unfinished squares, a grid for ground, black square holes, a yellow running-man sign in the air | 106-glitch-slime-breaks-into-green-shards.jpg, 107-digital-tarrs-and-a-black-rift.jpg, 108-slimeulation-exit-sign-in-the-air.jpg |")
sub(A, "(011-first-corral-pink-slimes-stack-up.jpg, 042-fully-upgraded-corral-with-pink-slimes.jpg).", "(012-vacuum-pulls-pink-slimes.jpg, 042-fully-upgraded-corral-with-pink-slimes.jpg).")
sub(A, "(091-tarr-bursts-in-the-water.jpg, 094-tarr-shards-over-the-ranch.jpg).", "(094-tarr-shards-over-the-ranch.jpg).")
sub(A, "(057-vacpack-upgrades-shop.jpg, 063-gadget-fabricator-drone-recipe.jpg, 059-starmail-from-hobson.jpg).", "(105-vacpack-upgrade-shop-on-day-27.jpg, 063-gadget-fabricator-drone-recipe.jpg, 059-starmail-from-hobson.jpg).")
sub(A, "- Weather is only the firestorm of the Desert. No rain, no wind that changes anything.", "- Weather is only the firestorm of the Desert. No rain, no wind that changes anything. Rain was built and then left switched off (TV Tropes).")

U = "07-controls-and-interface.md"
sub(U, "See 013-ranch-on-day-two.jpg, 060-range-exchange-machine.jpg.", "See 013-ranch-on-day-two.jpg, 060-range-exchange-machine.jpg, 104-phosphor-slimes-fill-the-grotto.jpg.")
sub(U, "(069-slimepedia-card-in-the-slimeulation.jpg)", "(010-first-hobson-note-and-slimepedia-card.jpg)")
sub(U, "- Near rad slimes a radiation meter with a number joins the bars (seen on a guide picture at Almar's Guides).", "- Near rad slimes a radiation meter with a number appears above the slots (108-slimeulation-exit-sign-in-the-air.jpg).")
sub(U, "| Title | Continue, Load, New Game, DLC, Options, About, Quit; live slimes beside it | 007-title-screen-version-1-4-3.jpg |",
    "| Title | Continue, Load, New Game, DLC, Options, About, Quit; live slimes beside it; in 1.4.4 a card at the side advertises part 2 | 007-title-screen-version-1-4-3.jpg, 102-title-screen-1-4-4-with-part-2-advert.jpg |")
sub(U, "| Shops (vacpack, expansions, toys, club) | list left, big sticker picture, one joke, price, \"Purchase\" | 056-ranch-expansion-card-the-overgrowth.jpg, 057-vacpack-upgrades-shop.jpg, 058-seven-zee-rewards-club.jpg |",
    "| Shops (vacpack, expansions, toys, club) | list left, big sticker picture, one joke, price, \"Purchase\"; what you cannot buy yet sinks pale to the end of the list | 056-ranch-expansion-card-the-overgrowth.jpg, 105-vacpack-upgrade-shop-on-day-27.jpg, 058-seven-zee-rewards-club.jpg |\n| Talk window | the neighbour's portrait at the left, name tag, one speech card, a mouse sign for \"next\"; the world behind is blurred | 101-talk-window-with-bob.jpg |\n| Achievements | medal, name, task in one line, green tick; counter 57 / 57 | 103-achievements-window.jpg |")

M = "06-sound-and-music.md"
sub(M, "eight instruments from marimba to flute are listed (TheGamer; the studio speaks of nine in 2021), and a \"Chime Changer\" swaps them.",
    "nine instruments are listed, from marimba (the first) to slime singing, which only the twinkle slime of 30 December gives (TheGamer); a \"Chime Changer\" swaps them (110-twinkle-slime-of-the-winter-event.jpg).")
sub(M, "| tabby | own cheeky sound when it steals |", "| tabby | goes \"Mew!\" now and then (TV Tropes); own cheeky sound when it steals |")
sub(M, "- **Machines:** extractors sound while working", "- **Answers to what you do** (TV Tropes): a rapid \"Popopopopop\" while you empty or sell a big load, a \"ching\" when Mochi's bonus sells a plort for double, slimes cheering for every achievement (also the one for burning a chick), and a choir of slimes that builds up while the big gate of the Ruins opens.\n- **Machines:** extractors sound while working")

O = "00-overview.md"
if False:
    sub(O, "", "")

for name, text in cache.items():
    open(base + name, "w", encoding="utf-8").write(text)
print("files written", sorted(cache))
print("FAILS", fails)
