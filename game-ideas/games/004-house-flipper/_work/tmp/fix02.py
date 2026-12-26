# -*- coding: utf-8 -*-
import io

p = '02-content.md'
s = io.open(p, encoding='utf-8').read()

def rep(a, b):
    global s
    assert s.count(a) == 1, repr(a[:60])
    s = s.replace(a, b)

# job order
rep(u"Names, clients and tasks follow the wiki, the details the guide of 2018. The first 17 are played one after the other; the rest came with free updates.",
    u"Names, clients and tasks follow the wiki, the details the guide of 2018. The numbers are the wiki's and are not the order of release: job 19 is already in the 2018 guide, while job 17 seems to be of December 2019. A done job opens the next one.")

# Dine Out jobs: dishes per job (player's guide of 2024 and 2026)
a = u"| 1 | Just like grandma used to make | not named in my source | not described in my source |  |"
rep(a, u"| 1 | Just like grandma used to make | not named in my source | not described in my source | Dish: dumplings |")
rep(u"| By its name a wine restaurant: **not for ours**; replacement: tea house or juice bar |",
    u"| Dish: spaghetti. By its name a wine restaurant: **not for ours**; replacement: tea house or juice bar |")
rep(u"| Renovate Merricat's café-bookshop. | Café with books |",
    u"| Renovate Merricat's café-bookshop. | Café with books; cupcakes and latte art; two hidden recipes |")
rep(u"| 4 | Delicious Nook of Tin Pavilions | not named in my source | not described in my source |  |",
    u"| 4 | Delicious Nook of Tin Pavilions | not named in my source | not described in my source | Dish: ramen |")
rep(u"| 5 | Rematch is a dish... | not named in my source | not described in my source |  |",
    u"| 5 | Rematch is a dish... | not named in my source | not described in my source | Dish: tacos |")
rep(u"| Turn a decaying house made of shipping containers into a seafood restaurant. |  |",
    u"| Turn a decaying house made of shipping containers into a seafood restaurant. | Dish: fish and chips |")
rep(u"| 7 | Cloud-High surprise | not named in my source | not described in my source |  |",
    u"| 7 | Cloud-High surprise | not named in my source | not described in my source | Dish: ratatouille; there is a hole in a floor to fall through |")
rep(u"| Turn a former hair salon into a sweet bakery. |  |",
    u"| Turn a former hair salon into a sweet bakery. | Dish: macarons |")
rep(u"| 9 | The new face of mastery | not named in my source | not described in my source |  |",
    u"| 9 | The new face of mastery | not named in my source | not described in my source | Dish: sushi |")
rep(u"| By its name a pizzeria |", u"| Dish: pizza. By its name a pizzeria |")

rep(u"The same picture names six of them: Barbecue Brisket, Bibimbap, Cheeseburger, Chicken Nuggets, Tavuk Şiş and Cupcakes. The other names were not found.",
    u"The same picture names six of them: Barbecue Brisket, Bibimbap, Cheeseburger, Chicken Nuggets, Tavuk Şiş and Cupcakes. A player's guide on Steam (2026) counts 31 recipes: 20 are opened in the skill tree and 11 are hidden in the ten jobs, one in each and two in Espresso tales. With the dish of each job in the table above, 16 dishes are named here; the others were not found.")

# achievements
rep(u"Steam counts 96, of which 85 are visible and 11 hidden (2026-12-25). Of these I found 73 by name; about 13 of Pets and 10 of Dine Out are still missing (guess from the sums), because the Steam page shows only the 26 most common ones to a program.",
    u"Steam counts 96, of which 85 are visible and 11 hidden (2026-12-25). All 96 are named below. Steam's page showed a program only the 26 most common ones with their shares; the other names and tasks come from guides of players (the wiki, guide sites, gamepretty.com for Pets, and two guides on Steam of 2024 and 2026). Where two guides give different tasks, both are written.")

rep(u"Negotiator (haggle with full skill at the house Alone Home)", u"Negotiator (earn 50,000 euros or more by haggling on one sale; easiest at Alone Home with the full skill)")
rep(u"Knock, knock (hammer on a certain front door)", u"Knock, knock (hammer on the front door of Huckster's House)")
rep(u"Whac-A-Mole (all molehills, 9.6 %)", u"Whack-A-Mole (all molehills, 9.6 %)")
rep(u"Let's Swim (stand in a pond while it fills)", u"Let's Swim (fill ponds again and again, about 15 times)")
rep(u"Whole family (table for 8, 8.3 %)", u"Whole family (a big room for the family, 8.3 %; one guide says a table for 8, another a corner sofa and TV)")
rep(u"Modern Solutions (no visible pipes)", u"Modern Solutions (in the job Only One Half hammer a wall with a pipe in it and sell the broken pipe; an older guide says a house without pipes)")
rep(u"I hope there's no cellar · The furnisher · The Wi-Fi password, anyone? · You are too creative! |",
    u"I hope there's no cellar (a swimming pool inside a closed room) · The furnisher (restore old furniture 5 times) · The Wi-Fi password, anyone? (move the office to a Luxury house) · You are too creative! (try to sell the icon of a client's choice) · This belongs in a museum (find the peacock statue behind the waterfall in the last job) |")
rep(u"Hardworking farmer (about 40 harvested plants)", u"Hardworking farmer (about 40 harvested plants by one guide, one of every crop by another)")
rep(u"They're all in one basket · Old McDonald (one of each animal) · Drone master · Free spirit (build on an empty plot) |",
    u"They're all in one basket (20 eggs) · Old McDonald (one of each animal) · Drone master (photograph and fertilise a field with the drone) · Free spirit (move the office to an empty plot) |")
rep(u"| Dine Out | not found |",
    u"| Dine Out | Appetite comes with eating (first job) · The way to one's heart… (any five jobs) · The cherry on top (all ten) · 5 Flipper stars (cook 5 dishes in the Universal Cooker) · Flavours Hunter (unlock every recipe) · Don't judge a restaurant by its sign (design a neon sign) · Table, Deck Yourself! (save 10 table settings) · Property manager (let 5 houses) · Why live on bread and water? (earn rent: about 15,000 dollars by one guide, about 10,000 euros by the other) · Land in hot water (fall through a hole in a floor) |")

# missing
rep(u"- Clients of ten jobs (one of HGTV, nine of Dine Out) and tasks of eleven jobs (four of Farm, seven of Dine Out); they are marked in the tables.",
    u"- Clients of ten jobs (one of HGTV, nine of Dine Out) and tasks of eleven jobs (four of Farm, seven of Dine Out, of which only the dish is known); they are marked in the tables.")
rep(u"- About 23 achievements (Pets, Dine Out), the 30 dishes, the full price list of the store.",
    u"- About half of the dish names of Dine Out and the full price list of the store.")

io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
