import io
p='D:/Omar Games/games/019-aquarist/10-similar-games.md'
s=io.open(p,encoding='utf-8').read()
new='''## On phones

Read on Google Play on 2026-12-25 (marks out of 5; "downloads" is the store's rounded figure). These three show what a phone audience already accepts. None of them lets you do the care by hand in a 3D room.

| Game | Maker | Downloads | Mark (ratings) | Money | Kind |
|---|---|---|---|---|---|
| Tap Tap Fish AbyssRium | Wemade Connect | 10M+ | 3.9 (380K) | adverts, purchases | idle tapping |
| Fish Tycoon 2 Virtual Aquarium | Last Day of Work | 5M+ | 3.6 (26.9K) | adverts, purchases | breeding and shop in real time |
| Fishdom | Playrix | 100M+ | 4.6 (6.72M) | free, purchases | match-3 puzzles that pay for decorating |

### 14. Tap Tap Fish AbyssRium
- **What it is:** an idle game: you tap, an underwater world grows, new fish, whales, even cats and dogs arrive; a VR view.
- **Better:** plays with one thumb, grows fast without effort, a new friend appears every day (store text).
- **Worse:** nothing to care for or to build; adverts.
- **Not for ours:** surprise rewards in "Mystery Chests" and "Mysterious Eggs" are paid or free random boxes. Clean replacement: a visible goal that opens a known gift.
- **Worth learning:** a steady drip of new faces brings people back.

### 15. Fish Tycoon 2 Virtual Aquarium
- **What it is:** breed fish, sell them, spend the money on the tank and the shop; over 400 species (store text); runs in real time.
- **Better:** breeding is the heart, with many results to hunt for.
- **Worse:** 3.6 of 5. One player wrote that the fish are cheap, die fast and that upgrades take days: "it takes too long to earn money" (store review, July 2019). Fish are cured with "magical zen plants": not for ours, use medicine plants without magic.
- **Worth learning:** waiting must never cost a life; a slow economy drives people away.

### 16. Fishdom
- **What it is:** match-three levels earn the means to furnish aquariums for cartoon fish; events, teams, offline play.
- **Better:** the largest audience in this list by far; decorating as a reward works for people who never touch a simulator.
- **Worse:** the tank is only a prize, not a task. The store warns of "In-Game Purchases (Includes Random Items)": not for ours.
- **Worth learning:** a phone player decorates in tiny steps between other things; each step must look finished.

The studio of Aquarist has its own phone game, "Aquarium Simulator: Fish Life" (design, salt and fresh water fish, feeding, growth from fry), described on a BlueStacks page; figures for it were not found.

## In the making

**Fishkeeper** by Blinkclick Games (Steam page: "Coming soon"; Kickstarter trailer in April 2021, ModDB) promises what Aquarist players miss: living behaviour of the animals, compatibility between species, snails and shrimps, rare specimens sold at auction, and a small home-made diving capsule that you steer through your own tank to look and to clean. No date and no reviews yet. It shows that the next rival may be built on the fish's will, not on the number of places.

'''
old='## The gap that is open\n'
assert s.count(old)==1
s=s.replace(old,new+old)
io.open(p,'w',encoding='utf-8',newline='\n').write(s)
