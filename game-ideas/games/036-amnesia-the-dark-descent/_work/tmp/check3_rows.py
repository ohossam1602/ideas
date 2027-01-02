import sys
B='/home/user/gmwork/games/036-amnesia-the-dark-descent/'
T=[('02-content.md','patrolling Brutes, no closets; ritual memory where'),
('01-gameplay.md','One player speaks of five to ten minutes of fuel left, without saying how much oil that was (N34).'),
('01-gameplay.md','the guides name no wardrobe where it walks'),
('02-content.md','Touching a machine brings a short text about a victim, here and in the Transept (W, G, TV).'),
('01-gameplay.md','no walkthrough gives a time')]
for f,t in T: print(f, open(B+f,encoding='utf8').read().count(t), t[:50])
