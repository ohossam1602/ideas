import re
def rep(f, old, new, count=1):
    s = open(f, encoding='utf-8').read()
    n = s.count(old)
    if n != count:
        print('NOT DONE (found %d): %s | %s' % (n, f, old[:70])); return
    open(f, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print('ok', f, old[:40])

# 1 scoring rule
f = '01-gameplay.md'
rep(f, "about 500 for jumping from trampoline to trampoline or for riding a firework (sums read from the pictures)", "about 500 for jumping from trampoline to trampoline or for riding a firework (sums read from the pictures)") if False else None
rep(f, "60 for licking a known person or toppling a stone of Goathenge", "60 for licking a known person or jumping over a stone of Goathenge")
rep(f, "3. The multiplier rises with each **new kind** of act (on the pictures one kind shows x 1, two kinds x 2). \"HEADBUTT CHAIR 10 x 1\" becomes \"1485 x 6\" when a car, a person, a plate, a party and a \"skillshot\" join in (`images/015-party-crasher-at-dusk.jpg`).",
    "3. The multiplier rises with **every act** in the chain, also a repeated one (`images/014-low-gravity-hall-red-light.jpg`: four headbutts of basketballs show 51 x 4). One act shows x 1: \"HEADBUTT CHAIR 10 x 1\" (`images/097-garden-party-remastered.jpg`). A car, a person, a plate, a party and two skill shots make six acts: 1485 x 6 (`images/015-party-crasher-at-dusk.jpg`). Press writers call it a combo system of linked acts and one says ramming the same shelves and chairs sent the multiplier \"through the roof\".")
rep(f, "4. Repeats turn grey and pay 1 point. This is the only pressure against doing the same thing again (`images/014-low-gravity-hall-red-light.jpg`).", "4. A repeated act turns grey and pays only 1 point, so chaining many different things pays most. This is the only pressure against doing the same thing again.")
rep(f, "| Tension | Nearly none; short moments at height | Last metre of the crane, holding on in the centrifuge, night in GoatZ |", "| Tension | Nearly none; short moments at height | Last metre of the crane, holding on in the centrifuge, zombie attacks in GoatZ |")
f = '00-overview.md'
rep(f, "different acts in quick succession raise a multiplier, as in an old skateboarding game.", "acts in quick succession raise a multiplier, as in an old skateboarding game (a repeated act pays almost nothing).")

# 3 full picture names in file 04
import glob, os
full = {os.path.basename(p)[:3]: os.path.basename(p) for p in glob.glob('images/*.jpg')}
s = open('04-art-and-look.md', encoding='utf-8').read()
s, n = re.subn(r'`(\d{3})`', lambda m: '`%s`' % full[m.group(1)], s)
open('04-art-and-look.md', 'w', encoding='utf-8', newline='\n').write(s); print('expanded', n)
# headings of file 10
s = open('10-similar-games.md', encoding='utf-8').read()
s, n = re.subn(r'^## (\d+)\. ', r'### \1. ', s, flags=re.M)
open('10-similar-games.md', 'w', encoding='utf-8', newline='\n').write(s); print('headings', n)

# 2 and 4: files 08 and 09
f = '08-what-players-liked.md'
rep(f, "- **Quote:** \"the gameplay is meaningless and i would not have it any other way\" (2024)", "") if False else None
rep(f, "- **Quote:** \"gameplay is meaningless and i would not have it any other way\" (2024)", "- **Quote:** \"The bugs aren't even bugs at this point. They're practically employees.\" (2026)")
rep(f, "- **Quote:** \"the charm of Goat Simulator is that it lets you feel like a child on a playground again\" (translated from Russian, 2020)", "- **Quote:** \"I was 10 years old when i got this game and now i m 16 years old and still playing this game.\" (2022)")
rep(f, "- **Quotes:** \"Play for a few hours, get bored, stop playing, pick it back up a few years later, repeat.\" (2019) / \"Then I got happy and talkative and got far more done, because I wanted to finish my work fast and play Goat Simulator.\" (translated from Chinese, 2017, 111 helpful)", "- **Quote:** \"Then I got happy and talkative and got far more done, because I wanted to finish my work fast and play Goat Simulator.\" (translated from Chinese, 2017, 111 helpful)")
rep(f, "- **Why:** new jokes for free.\n", "- **Why:** new jokes for free.\n- **Quote:** \"Steam Workshop is also integrated into this title allowing you to download new maps, powers and even game-modes such as pinball.\" (2015)\n")
rep(f, "- **How often:** about 40 of 994 (4 %).\n- **For a new game:** a low price lowers what players expect (see `09`, price).", "- **How often:** about 40 of 994 (4 %).\n- **Why:** a short, silly toy feels fair at a low price.\n- **Quote:** \"To be fair, I only recommend this game if you can get it on sale.\" (2018)\n- **For a new game:** a low price lowers what players expect (see `09`, price).")
f = '09-what-players-disliked.md'
rep(f, "- **Why:** old Unreal Engine 3 code; physics with many objects.", "- **Why:** probably old Unreal Engine 3 code and many loose physics objects (guess).")
rep(f, ", more in the 2014 to 2019 reviews.", ".")
rep(f, "the price felt wrong after a refund (91 of the bad reviews)", "the price felt high for the length (91 of the bad reviews were refunded, for reasons of all kinds)")
rep(f, "- **How often:** about 35 of 1,085 (3 %).\n", "- **How often:** about 35 of 1,085 (3 %).\n- **Why:** once every building has been tried, little is left to discover.\n")
rep(f, "- **How often:** about 27 of 1,085 (2.5 %), plus about 10 of 994 good reviews that wish for it.\n", "- **How often:** about 27 of 1,085 (2.5 %), plus about 10 of 994 good reviews that wish for it.\n- **Why:** the chat looks real, so some buyers expected other people; others just want to share the chaos.\n")
rep(f, "- **How often:** about 26 of 1,085 (2.4 %).\n", "- **How often:** about 26 of 1,085 (2.4 %).\n- **Why:** much of the fun is mixing powers to solve a problem, and a trip to the menu breaks it.\n- **Quote:** \"you are unable to change your goat mutators on a whim\" (2021)\n")
rep(f, "- **How often:** about 22 of 1,085 on old humour, about 14 on content for children.\n", "- **How often:** about 22 of 1,085 on old humour, about 14 on content for children.\n- **Why:** jokes tied to a year go stale, and rude words or signs embarrass parents.\n")
rep(f, "- **How often:** about 14 of 1,085 for the minigame, about 14 for motion sickness.\n", "- **How often:** about 14 of 1,085 for the minigame, about 14 for motion sickness.\n- **Why:** a precision test inside a toy feels unfair, and a restless camera makes some people ill.\n- **Quotes:** \"The hitbox on the character is the size of a football field\" (2024, on the bird minigame) / \"you'll get sick if you play it for too long\" (2017)\n")
rep(f, "pressing the \\\"cancel ragdoll\\\" button", "pressing the 'cancel ragdoll' button")

# 4: files 04, 05, 03
f = '04-art-and-look.md'
rep(f, "| Event light |", "| Special light |")
rep(f, "| Base maps | One fixed time of day per map: cool, slightly hazy daylight, soft shadows (`101-first-screen-flipping-task.jpg`, `005-man-knocked-down-on-road.jpg`). The garden party sits in warmer, darker evening light (`015-party-crasher-at-dusk.jpg`) |",
    "| Base maps | Mostly cool, slightly hazy daylight with soft shadows (`101-first-screen-flipping-task.jpg`, `005-man-knocked-down-on-road.jpg`); some views are warm dusk (`015-party-crasher-at-dusk.jpg`, the GoatVille garden party) or a pink sunset (`025-giraffe-over-city-bay-at-sunset.jpg`, City Bay) |")
rep(f, "| Dusk and night | Only in add-on or event maps: winter night (`048-winter-town-at-night.jpg`), Halloween night (`060-haunted-mansion-with-lightning.jpg`), GoatZ sunset (`059-church-at-sunset.jpg`) |",
    "| Night and evening | Winter night (`048-winter-town-at-night.jpg`) and Halloween night (`060-haunted-mansion-with-lightning.jpg`) are event maps; the GoatZ map has a rose evening sky (`059-church-at-sunset.jpg`) |")
rep(f, "| Explosion | White-hot core, flying debris | `053-mall-with-gumball-gun.jpg`, `045-magician-explosion.jpg` |",
    "| Explosion | A bright yellow-white flash with flying debris, or a dark red, smoky blast | `045-magician-explosion.jpg`, `053-mall-with-gumball-gun.jpg` |")
rep(f, "| Fireworks, jetpack | Trails of flame | `010-riding-a-firework.jpg`, `023-jetpack-drags-a-man.jpg` |",
    "| Firework, jetpack | The rocket or tank on the goat's back and, for the firework, a big magenta caption; no flame trail shows in these pictures | `010-riding-a-firework.jpg`, `023-jetpack-drags-a-man.jpg` |")
rep('images/index.md', "Magenta text marks a rare special event, green an ordinary trick; simple sparks and a clear trail are enough", "Magenta text marks a rare special event, green an ordinary trick; the caption and the rocket on the goat carry the effect, no flames are seen")
f = '05-story-and-characters.md'
rep(f, "players and press talked about the purgatory idea for weeks.", "the press wrote about the purgatory idea soon after release (IBTimes, The Mary Sue, May 2014).")
rep(f, "a governor and a fortune teller with their own zombie faces", "a governor who, once infected, turns into a red zombie bodyguard (official wiki)")
rep(f, "| The Wizard | A pig who wants crisps and soda (wizard theme **not for ours**) |", "| The wizard in Twistram | Wants a demon's horn to open a portal (wizard theme **not for ours**) |\n| A pig in Goatwind | Wants crisps and soda (quest \"Wizard Ascension\"; wizard theme **not for ours**) |")
rep(f, "a sign saying \\\"Himlen\\\" and the other has a sign saying \\\"Helvete\\\"\"", "a sign saying 'Himlen' and the other has a sign saying 'Helvete'\"")
f = '03-progression-and-economy.md'
rep(f, "(**not for ours**: paid and random boxes; a fixed reward", "(**not for ours**: random boxes; a fixed reward")
rep(f, "**Sales in numbers:**", "**Coin prices of the phone forms.** The wiki prices forms in Goat Bucks by rarity. Since version 2.21.2 (7 October) the coins can no longer be bought; saved coins still buy goats.\n\n| Map of the form | Common | Rare | Epic | Legendary |\n|---|---|---|---|---|\n| PAYDAY | 35 | 70 | 150 | 300 |\n| Waste of Space | 35 | 70 | not found | not found |\n| GoatZ | 25 | 60 | 120 | 250 |\n| GoatVille High | 20 | 50 | 100 | not found |\n| GoatVille and MMO | not found | 50 (GoatVille), 60 (MMO) | not found | not found |\n\n**Sales in numbers:**")
