import io, sys, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
base = 'D:/Omar Games/games/033-coffee-caravan/'
def load(f): return open(base+f, encoding='utf-8', newline='').read()
def save(f,t): open(base+f, 'w', encoding='utf-8', newline='').write(t)
t = load('02-content.md')
a = t.index('## 11. Achievements'); b = t.index('## 12. Character parts')
rows = '''## 11. Achievements

Share of all owners who have it (Steam, 2026-12-25). Conditions are those of a player's achievement guide (Steam guide 3249832389, updated 2024-11-17), with P3, P314 and P337; they are players' findings, not the makers' word. Steam shows a counter for the counting ones (P3).

| Achievement | Share | Condition |
|---|---|---|
| Initiation into Service | 98.3% | Play the first practice lesson |
| Master Barista | 68.3% | Serve 100 coffees |
| Coffee Grinder Guru | 66.5% | Grind coffee 15 times; the automatic grinder counts |
| First Extreme Triumph | 63.2% | Get through the first map |
| Speedy Service | 63.0% | 100 times the drink is on the table before the guest sits (the guide adds that it probably only has to be made before the order) |
| Caravan Collector | 49.8% | Finish two maps, so that the third caravan opens |
| Dishwashing Dynamo | 46.4% | Wash 250 cups; the dishwasher counts |
| Customer Diversity Champion | 46.1% | Unlock every type of guest (question marks on the map) |
| Upgrade Enthusiast | 44.4% | Own 10 upgraded pieces, bought or found |
| Heartbreak at the Finish Line | 42.5% | Fail the stop just before the last one; failing the last one does not count. Not on Cozy |
| Coffee Maestro | 37.9% | Buy all 14 coffee recipes |
| Treasure Hunter | 33.5% | Get something free at a treasure (or a question mark) |
| Super Master Barista | 31.8% | Serve 500 coffees and teas |
| Zero Customer Scenario | 29.2% | Serve nobody for a whole day. Not on Cozy |
| Scoop Champion | 16.5% | 100 scoops of ice cream |
| Bubble Tea Boss | 12.3% | Make 25 bubble teas (tip of P314: sell nothing else on an easy day) |
| Total Taste Tour | 8.6% | One day with every recipe chosen and all its equipment placed |
| Diligent Student of Coffee | 8.2% | Finish 10 coffee lessons without skipping; the same one counts |
| Floral Artist | 5.4% | Buy 20 plants (a comment under the guide says 10, and that flower boxes do not count) |
| Still Standstill | 5.0% | Eight guests waiting in line |
| Diligent Student of Tea | 4.4% | 10 tea lessons |
| Diligent Student of Ice Cream | 3.8% | 10 ice cream lessons |
| Frozen Fashionista | 3.7% | Buy five giant ice cream cones |

'''
t = t[:a] + rows + t[b:]
save('02-content.md', t)
E = [
 ('03-progression-and-economy.md', 'Hardly any. Nothing has to be repeated a hundred times. The few counting goals (100 scoops of ice cream, 20 plants, 10 finished lessons per world) are done in passing or within half an hour.',
  'Little. Buying needs no repetition. The counting goals of the achievements (100 and 500 drinks served, 250 cups washed, 100 scoops, 20 plants, 10 lessons per world; see 02) mostly fill up on their own.'),
 ('12-sources.md', '| https://bonus-action.com/guides/coffee-caravan-full-walkthrough/ |',
  '| https://steamcommunity.com/sharedfiles/filedetails/?id=3249832389 | Player\'s achievement guide (updated 2024-11-17): the condition of every achievement | 02 |\n| https://bonus-action.com/guides/coffee-caravan-full-walkthrough/ |'),
 ('images/index.md', 'What decoration bought only for numbers looks like: the same pieces in rows (the red signs are probably the Catchy Ad, the stools with paper the News Stand)',
  'What decoration bought only for numbers looks like: the same pieces in rows. The red standing signs raise the number of guests (the Catchy Ad), the stools with a paper are probably the News Stand'),
]
for f, old, new in E:
    t = load(f); assert t.count(old) == 1, (f, old[:60]); save(f, t.replace(old, new))
print('ok')
