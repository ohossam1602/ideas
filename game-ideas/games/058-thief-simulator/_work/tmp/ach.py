import io,re,sys
p='02-content.md'
s=io.open(p,encoding='utf-8').read()
a=s.index('## 12. Achievements')
b=s.index('## 13. Seasonal content')
new='''## 12. Achievements (44 on Steam)

Names and tasks as listed by vgtimes.ru; the percentages are the share of Steam players who hold the achievement, shown on Steam's page for 26 of them (both read 2026-12-25).

| Theme | Achievement, what it takes, share of players |
|---|---|
| Story | Debt free man (finish the story; 9.6%) |
| Stealth and skill | Hackerman (disable 10 control panels; 17.1%); Sneaky sneak (10 thefts of rank S without being seen; 16.6%); Nice throw man (break a window with a brick; 5.8%) |
| Money | Wealth redistribution 1 to 4 (steal things worth 5,000, 20,000, 50,000, 100,000; 29.0%, 21.4%, 15.7%, 11.4%) |
| Cars | Car enthusiast 1 to 5 (steal the Bolthorn 86 Classic, 21.0%; Aisan Cougar, 10.5%; Bolthorn Family MkV, 15.9%; Vulcan Spectre, 14.2%; Kubra GTS, 4.9%); Crazy about cars (steal 5 cars; 4.1%); Forking workflow (steal the forklift; 1.7%); Skid mark (steal the skid loader; 1.8%) |
| Collect | Too much television is bad for you (5 televisions; 28.9%); Art connoisseur (10 paintings; 13.3%); Console gamer (5 consoles; 8.5%); All Toasters Toast Toast (10 toasters; 7.9%); Egg hunt (5 jewelled egg replicas in Richie R.; 2.1%); Well equipped (5 yellow tool boxes from the building site); Toys for greedy boys (6 big toy boxes); VHS is the best (sell 5 video tapes) |
| Break | Fresh air (10 windows; 22.9%); Plumbing expert (10 toilets; 3.3%); Who needs dishes (10 dishes; 1.8%) |
| Seasons | Reverse Santa (sell all presents); Dude, where's my sleigh? (steal the sleigh car); Like candy from a baby (sell 8 candy bags; 1.7%); Creepy (sell 4 dolls); Halloween is here (sell 7 pumpkins) |
| New Game+ | A what? (buy the cloaking device; 1.7%) |
| Private Collection (11) | Borrowed Time, Virtuoso's Encore, Heavy Provenance, White Walls (all pieces of one of the four collections: clocks, music, antiques, paintings); The Real Private Collection (reunite the Aurelian Cabinet); Not For Sale (all four and the cabinet on show at once); Specialist (5 display cases, 5 pressure pads, 5 alarmed frames without an alarm); Nobody Saw the Seer (take "La Veggente" unseen); Everything Has a Price (sell the cabinet); White Gloves (four collections without damage); Butterfingers (damage every piece) |

PlayStation 4 has 24.

'''
s=s[:a]+new+s[b:]
io.open(p,'w',encoding='utf-8',newline='').write(s)
print(len(s.split()))
