import re
def load(p): return open(p,encoding='utf-8').read()
def save(p,s): open(p,'w',encoding='utf-8',newline='').write(s)
f='08-what-players-liked.md'; s=load(f)
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rep(' "Word search" counts positive reviews that use words for the theme in any of the main languages; it is a rough measure of how often a theme comes up, not of how often it is praised. Players and press are kept apart.',
    ' Players and press are kept apart.\n\n**How often:** the figures are estimates, not counts of opinions. For each point the 1,015 positive reviews with text were searched for keywords in the main languages, hits were then drawn by chance and read (12 to 24 of them, or all where there were fewer than 40), and the share that really praised the point was applied to the number of hits. A search misses other wordings and a small sample can be well off.')
rep('Order: by how often the point is praised in the reviews (reading and word search together), most important first.',
    'Order: most important first, by how often the point came up while reading and how much it matters for a new game; the estimates do not follow this order exactly.')
new=[
 ('word search 206 of 1,139; in reading the batches it was the most or second most common praise in all six.',
  'about 130 (keyword search 197; 16 of 24 hits read praise it). In the batches read it was the most or second most common praise in all six.'),
 ('word search 163 of 1,139 (relaxing, cosy, chill and the same in other languages).',
  'about 115 (relaxing, cosy, chill and the same in other languages: 138 hits; 20 of 24 read praise it).'),
 ('word search 263 of 1,139 for campaign, mission or tutorial words; in the six batches it was praised some 116 times (counted while reading).',
  'about 115 to 160 (counted while reading the six batches: some 116; campaign, mission and tutorial words: 259 hits, 15 of 24 read praise it).'),
 ('word search 169 of 1,139.','about 95 (keyword search 154; 15 of 24 hits read praise it).'),
 ('word search 112 of 1,139 for place names and level words.','about 50 (place names and level words: 121 hits; 9 of 23 read praise the places).'),
 ('word search for graphics words 171 of 1,139 (praise and neutral mentions).','about 75 (words for graphics and detail: 137 hits; 13 of 24 read praise the look).'),
 ('word search 63 of 1,139 for humour words; the mayonnaise appears in many jokes and the pigeon in several.',
  'about 70 (words for humour: 84 hits; 10 of 12 read enjoy it); the mayonnaise appears in many jokes and the pigeon in several.'),
 ('word search 67 of 1,139 for time flies and addictive.','about 60 (words for "addictive" and lost time: 60 hits; all 12 read meant it).'),
 ('word search 45 of 1,139.','19 praise it (all 34 keyword hits read).'),
 ('word search for customer wishes 144 of 1,139 (praise and complaint together).',
  'only about 15 to 20 praise it (words for groups and their wishes: 68 hits; 6 of 24 read praise it, the others are neutral or complaints, see 09 point 5).'),
 ('word search for staff words 150 of 1,139 (praise and complaint together).',
  'about 30 (staff words: 121 hits; 6 of 24 read praise this side, many others complain, see 09 point 11).'),
 ('word search 42 of 1,139.','18 praise them (all 32 keyword hits read).'),
 ('word search for developer and update words 116 of 1,139.','about 70 (words for developer and update: 130 hits; 12 of 23 read praise the team or its updates).'),
 ('word search 68 of 1,139 for nostalgia words and 66 for sale and worth words.',
  '24 compare it warmly with older games (all 38 keyword hits read); about 65 call it worth its price, often the sale price (95 hits, 16 of 23 read).'),
]
for a,b in new: rep('- **How often:** '+a,'- **How often:** '+b)
save(f,s)
f='09-what-players-disliked.md'; s=load(f)
rep('About 160 positive reviews also say the late game or the length runs out (rough count from the batch reading).',
    'About 80 positive reviews say the same about the late game or the length (estimate: keyword search 112; 18 of 24 hits read meant it).')
rep('many positive reviews say "only on sale" (about 40, rough count from the batch reading).',
    'many positive reviews advise buying only on sale (about 35; estimate: 55 keyword hits, 8 of 12 read advise it).')
rep('23 positive reviews mention thieves or guards (word search), some in praise.','23 positive reviews mention thieves or guards (keyword hits, spot-checked), some in praise.')
rep('34 positive reviews mention trends (word search), some as a gripe inside praise.','34 positive reviews mention trends (keyword hits, spot-checked), some as a gripe inside praise.')
save(f,s)
f='00-overview.md'; s=load(f)
rep('Own drinks are what players praise most (206 of 1,139 positive reviews mention them; word search, see `08-what-players-liked.md`).',
    'Own drinks are among the things players praise most (about 130 of the 1,015 positive reviews with text; estimate, see `08-what-players-liked.md`).')
rep('It is the most mentioned topic of all in positive reviews (263 of 1,139), and some call it the best tutorial they know (P332, P943).',
    'It is praised about as often as anything in the game (some 115 to 160 positive reviews; estimate, see 08), and some call it the best tutorial they know (P332, P943).')
save(f,s)
f='07-controls-and-interface.md'; s=load(f)
rep("The tutorial is the game's most praised comfort:",'The tutorial is often praised:')
save(f,s)
print('ok')
