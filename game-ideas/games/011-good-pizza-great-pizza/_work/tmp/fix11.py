import sys, io
sys.stdout.reconfigure(encoding='utf-8')
base = r"D:\Omar Games\games\011-good-pizza-great-pizza"
def rep(fn, pairs):
    p = base + "\\" + fn
    s = io.open(p, encoding='utf-8', newline='').read()
    for old, new in pairs:
        n = s.count(old)
        if n != 1:
            print("MISS", fn, n, old[:70])
            continue
        s = s.replace(old, new)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
    print("done", fn)

rep("11-how-ours-could-be-better.md", [
 ('(see "A frame of our own")', '(see the section A frame of our own)'),
 ('- **Also for tired hands:** "tap to start, tap to stop" without holding;', '- **Also for tired hands:** tap to start and tap to stop, without holding;'),
 ('Never in outside knowledge such as "a tomato is a fruit".', 'Never in outside knowledge such as *a tomato is a fruit*.'),
 ('- **Examples of our own:** "Only things that have never seen the sun" (onion, garlic, mushroom, potato). "As many olives as you have chairs." "What the lady before me had, but on the other side."', '- **Examples of our own:** *Only things that have never seen the sun* (onion, garlic, mushroom, potato). *As many olives as you have chairs. What the lady before me had, but on the other side.*'),
 ('A small bill shows it: "Crust 12.00. Few olives on the left -0.80. Edge pale -1.00. Paid 10.20."', 'A small bill shows it: *Crust 12.00. Few olives on the left -0.80. Edge pale -1.00. Paid 10.20.*'),
 ('- **Say it openly on the store page:** "No shop. No passes. No adverts. Works offline."', '- **Say it openly on the store page:** *No shop. No passes. No adverts. Works offline.*'),
 ('a few for craft and humour ("served a dish the dog approved of").', 'a few for craft and humour (*served a dish the dog approved of*).'),
 ('(09, "Why people stopped playing")', '(09, section Why people stopped playing)'),
 ('Then you say "watch".', 'Then you say *watch*.'),
 ('Friends can lend each other an apprentice: "that is my sister\'s spiral".', 'Friends can lend each other an apprentice and know each other\'s hand: *that is my sister\'s spiral*.'),
 ('a "tidy it up a little" button helps.', 'a button *tidy it up a little* helps.'),
 ('He notices: "You remembered."', 'He notices: *You remembered.*'),
 ('She tastes it and says: "More sour." Next week: "The edge was darker." Then she brings a stained piece of paper on which only "a cup, the one with the broken handle" can be read.', 'She tastes it and says: *More sour.* Next week: *The edge was darker.* Then she brings a stained piece of paper on which only *a cup, the one with the broken handle* can be read.'),
 ('All values are targets; the sums work out if nothing is wasted and leave a little for the room. In the evening the sheet shows the profit of each dish, so the player sees that a full dish pays more than a plain one. **More work must always mean more money.**', 'All values are targets; the sums work out if nothing is wasted and leave a little for the room. In the evening the sheet shows the profit of each dish, so the player sees that a full dish pays more than a plain one. **More work must always mean more money.** In GPGP it hardly does: by a player\'s price table, six toppings and 108 clicks add 0.90 to the profit of a plain cheese pizza (file 03, section 2).'),
 ('- **Test:** 40 of 100 buyers finish chapter 2 (target). In GPGP it is 9.8% (Steam).', '- **Test:** 40 of 100 buyers finish chapter 2 (target). In GPGP 9.8% of owners have the chapter 2 achievement, about 27% of those who have played an hour since January 2025 (Steam, own calculation in file 03).'),
])
