import sys; sys.path.insert(0,'/home/user/gmwork/games/091-grounded/_work/tmp')
from fixlib import apply
O='00-overview.md'; K='07-controls-and-interface.md'; X='images/index.md'; W='_work/keep.txt'; S='05-story-and-characters.md'; P='03-progression-and-economy.md'; C='02-content.md'
apply([
(O,'| All achievements (one round of New Game+ is needed: P710, P762, P930) | second playthrough alone about 70 hours (P710); in all 172 (P762), 283 (P579), about 520 (P394) | players |',
   '| All achievements | before 1.4: 283 hours (P579), about 520 (P394). Since 1.4 one round of New Game+ belongs to it: about 70 hours from a fresh start for one who had 30 hours of practice (P710), about 170 (P762) | players |'),
(C,'They are lost in a custom game.','Since 1.4 one needs at least one round of New Game+ for all of them (P710, P762, P930); the full mark on the report card should be earned before one starts it (P706). They are lost in a custom game.'),
(W,'towers over a player with a bow in fog and falling petals','towers over a player with a glowing orange blade in fog and falling petals'),
(X,'against several black spiders with red eyes. | Cold night','against several black spiders; three pairs of red eyes are plain to see, a fourth behind them. | Cold night'),
(W,'against several black spiders with red eyes. | Cold night','against several black spiders; three pairs of red eyes are plain to see, a fourth behind them. | Cold night'),
(X,'mutations below, hotbar of eight, weapon and key hints at the right,','mutations below, hotbar of eight with wrench, axe, hammer and shovel in it, the wrench in the hand, key hints at the right,'),
(W,'mutations below, hotbar of eight, weapon and key hints at the right,','mutations below, hotbar of eight with wrench, axe, hammer and shovel in it, the wrench in the hand, key hints at the right,'),
(K,'| eight places of the bar, with number and wear |','| eight places of the bar, with number and wear; at its left end the key V, at its right three dots for the three rows and the sign of the mouse wheel |'),
(K,'| Bottom right | the weapon in hand with its tier (III), keys for hit, throw, block, second hand |','| Bottom right | the tool in hand (here a wrench) with its tier (III), keys for "use", throw, block; above them the sign of the second hand (a shield) |'),
(S,'| **Dr Wendell Tully** | inventor','| **Dr Wendell Tully** | inventor' ) if False else (S,'a very strange sight: only a head is left of him (N567)','a very strange sight: only a head is left of him (N567; P445 jokes about it)'),
])
