import io,sys
p="02-content.md"
s=io.open(p,encoding="utf-8").read()
def rep(a,b):
    global s
    assert s.count(a)==1,("not unique/absent",a[:60],s.count(a))
    s=s.replace(a,b)
a=s[s.index("## 5. Police cars"):s.index("## 6. The five countries")]
b="""## 5. Police cars

| Car | Use | Upkeep per day | Health | Weight | Engine | Prisoner places | Cargo places |
|---|---|---|---|---|---|---|---|
| Azar-V ZZ van | from the start, benches for prisoners | 15 (first level), 30 (second level) | 500 | 2,000 | 39 | 5 | 25 |
| Zaved XT | fast, for chases | 30 (second level) | 450 | 1,150 | 39 | 2 | 16 |
| Grazduk P9 | many prisoners at once; slowest | not found (the "biggest truck" cost about 4,000, N187) | 700 | 3,400 | 42 | 8 | 25 |
| Micros 26D, Varila 4x4 | Inspector Mode. At first no seats for prisoners (P92); space for them since 10 November 2023 (Steam news) | not found | not found | not found | not found | not found | not found |
| Sina | since March 2024, "best handling" (P89) | not found | not found | not found | not found | not found | not found |

Health, weight, engine and places are from one player's guide (March 2023; numbers taken from the game files and from tests, units not given; Steam guide 2949105071); later patches may have changed them. Each car can be improved in speed, strength and load. Repair costs 50 dollars whatever the damage.

"""
rep(a,b)
a=s[s.index("## 9. Tools, weapons and other things to buy at Vlad's"):s.index("## 10. The 30 days")]
b="""## 9. Tools, weapons and other things to buy at Vlad's

Numbers in the two tables below are from one player's guide (19 March 2023, updated 20 March; values he took from the game files and from tests; Steam guide 2949105071). Later patches may have changed them. All prices are in dollars.

**Tools: five classes.** Each entry is name, durability / damage to the car / price.

| Class | What it is for | From cheapest to dearest |
|---|---|---|
| Batons | wings, bumpers, air filters, hard cargo | Branch 25/5/8; Handle 29/6/15; Gas pipe 33/8.75/40; Tonfa 36/11.6/65; Crowbar 40/17.5/100 |
| Knives | trim inside the cabin, sacks, tyres (also easier than an axe, says a comment) | Kitchen knife 25/5/12; Scalpel 30/7/25; Tactical knife 35/11.6/55; Commando knife 40/17.5/100 |
| Axes | hitting, fuel tanks, fallen trees | Axe 25/10/25; Fire axe 32/15/50; Ice axe 40/24/100 |
| Shovels | story tasks and the buried money (6 strokes per box) | Shovel 40/8.75/25; Spade 55/8.75/100 |
| Pitchforks | piercing tyres only | Pitchfork 30/5.8/25; Devil's pitchfork 45/8.75/100 |

The guide's author worked out that the cheapest tools give the most work per dollar, except for axes, where all three are nearly equal.

**Firearms.**

| Weapon (real model) | Damage | Shots per minute | Magazine | Reload, seconds | Price | Ammunition |
|---|---|---|---|---|---|---|
| Pistol (Makarov) | 9.9 | 300 | 8 | 2 | 250; the first one is free on day 5 (SteamAH) | 8 rounds for 10 |
| Shotgun (KS-23) | 39.6 | 89 | 4 | 0.8 per shell | 700 | 12 for 30 |
| Submachine gun (PPS) | 8.58 | 923 | 40 | 2.56 | 1,300 | 40 for 30 |
| Rifle (AKM) | 11.58 | 857 | 30 | 2.45 | 2,000 | 30 for 40 |
| Sniper rifle (SKS; scope version since March 2024) | 26.4 | 147 | 10 | 3.45 | 2,800 | 10 for 50 |
| Revolver (since August 2024) | not found | not found | not found | not found | not found | not found |
| Grenade (RGD-5) | destroys any vehicle | - | - | - | 150 | - |

Better weapons open with rank; the sniper rifle is the last. Grenades can also go through windows.

**Services by telephone** (same guide):

- Calling Vlad to the post costs 200; he stays with his shop until midnight.
- Calling a police transport costs 500 (N110, P63 say about the same); it takes all prisoners and all stored contraband and stays until midnight. It opens with the highest campaign rank.
- Destroying either of the two visiting cars loses the game at once.

Trade goods with drivers (price range in dollars, itemlevel.net, 2023-03-12): coffee 11 to 58, vodka 21 to 75, potato sack 7 to 26, toilet paper 2 to 24, detergent 5 to 38, cigarettes 9 to 47. The guide above gives slightly wider ranges: coffee 10 to 64, vodka 12 to 75, potato sack 7 to 34, toilet paper 2 to 24, detergent 5 to 39, cigarettes 8 to 50. The bartender buys things too (three achievements).

Vodka can be drunk; the effect lasts until you sleep and an achievement asks for a perfect check in this state (Steam news, WeMod). **Not for ours**: use a sneezing fit, a wasp or a power cut as the handicap.

"""
rep(a,b)
io.open(p,"w",encoding="utf-8",newline="\n").write(s)
print("ok")
