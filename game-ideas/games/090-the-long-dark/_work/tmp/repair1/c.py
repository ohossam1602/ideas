import json
R={}
R['02-content.md']=[("**Pictures** (in `images/`; *guess* = recognised by a landmark, not proven): Mystery Lake `011`, `012`, `013` (guess), its dam `014` (guess); coast `026` (guess); Pleasant Valley `028`, `029` (guess); Desolation Point `025`, `033` (guess); Timberwolf Mountain `017` (guess); Forlorn Muskeg `022`, `023`, `024` (guess); Mountain Town `001` to `004`, `006`, `009`, `010`, and `005`, `007` (guess); Blackrock `030`; Perseverance Mills `032` and the radio telescope `031` (guess). None of the other regions. How each looks is told in 04, section 5.","How each region looks, with its pictures: 04, section 5.")]
R['04-art-and-look.md']=[
("**Father Thomas**: bald head, grey beard, round glasses, clerical collar, rust-red cardigan (`064`, `065`). **Grey Mother**: a cap pulled over blind eyes, wrapped jacket, rifle beside the chair (`067`). **Molly** (guess): short fair hair, red jumper, dungarees, half the face in the dark (`066`). **Mackenzie** is known by his hands: green sleeve with checked lining and a wedding ring (`036`, `040`). Painted film scenes","So each is known at once: Father Thomas by collar and red cardigan (`064`, `065`), the Grey Mother by the cap over her eyes (`067`), Mackenzie by his sleeve and ring (`036`, `040`); all looks in 05, section 8. Painted film scenes"),
("It runs on old laptops, because forms are simple, regions separate and doors are loading screens (the reason is a guess) (figures and limits in 07, section 8; praise in 08, point 21). Costs of the style: one wood is one stamp, and inside and outside never meet. Frames sink where people stand close together (N990) and in the great mines (P760). On Switch","It runs on old laptops (08, point 21; figures and weak spots in 07, section 8). Costs of the style: one wood is one stamp, and inside and outside never meet. On Switch"),
]
R['05-story-and-characters.md']=[
("| **Grey Mother** | very old, cap over blind eyes, rifle at hand (`067`) |","| **Grey Mother** | very old, cap pulled over blind eyes, wrapped jacket, rifle beside the chair (`067`) |"),
("| **Molly** | lean, short fair hair, dungarees (`066`, guess) |","| **Molly** | lean, short fair hair, red jumper, dungarees, half the face in the dark (`066`, guess) |"),
("| **Father Thomas** | bald, bearded, round glasses, red cardigan, collar (`064`) |","| **Father Thomas** | bald, grey beard, round glasses, rust-red cardigan, clerical collar (`064`, `065`) |"),
]
R['07-controls-and-interface.md']=[("""1. The world shows an edge of 30 cm that the body can't step over (09, point 19).
2. Menus want many clicks for small things; repair is hidden in a side field (P974).
3. The ring over every job: one waits and looks (09, point 20).
4. The map does not say where one is, and the game does not say how to draw it.
5. The struggle asks for fast clicking, not for thinking (09, point 10).
6. Two or three programs""","""The fight by fast clicking, the edge one can't step over, the ring over every job, the many clicks and the silent map: 09, points 10, 19, 20, 22 and 24. Besides:

1. Repair is hidden in a side field (P974).
2. Two or three programs""")]
R['09-what-players-disliked.md']=[("**Not for ours.** Tins of pork and beans are among the common finds: ours holds beans with beef or lentil stew. The injections that lift the hero for an hour (Episode Five, and the emergency stim in survival) are shown as a help: hot broth, sugar and a short rest do the same. Old men's sayings and prayers over the dead can be left out without loss.","**Not for ours:** the list stands in 00. Old men's sayings and prayers over the dead can be left out too, without loss.")]
R['10-similar-games.md']=[("The seven traits in 00 (\"What makes it special\").","The seven traits that 00 lists as special.")]
R['03-progression-and-economy.md']=[("""## 10. For a designer: what the curve needs

- A reason to go on after the needs are solved, in the base game: 48 disappointed reviews name just that.
- Small lasting gains that never make the next run easy: feats show how.
- Decay as a cost must be told: a coat that rots in a house nobody entered feels like theft (P861).
- One product with one price. Every split cost trust (09, points 5 and 13).

The full proposals for our game stand in 11.""","What this means for the curve, the decay and the price of our game: 11, improvements 1, 12, 13 and 29.")]
json.dump(R,open('_work/tmp/repair1/c.json','w'))
