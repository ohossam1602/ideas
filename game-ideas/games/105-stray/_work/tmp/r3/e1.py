G='/home/claude/run/game-ideas/games/105-stray/'
import sys
def ed(f,rows):
    t=open(G+f).read()
    for a,b in rows:
        n=t.count(a)
        if n!=1: print('!!',f,n,a[:80]); continue
        t=t.replace(a,b)
    open(G+f,'w').write(t)
R2='''| 1 | Inside the Wall | Overgrown ruins of concrete in daylight, huge pipes, waterfalls | Play with the three cats, sleep, follow them; fall | Walking, jump sign, rubbing, scratching, drinking |
| 2 | Dead City | Empty night streets, blue haze, single lamps, neon arrows | Climb house by house towards a lit flat; first swarm | Bucket, fan, paint can, barrel, tipping boards, Zurks |
| 3 | The Flat | A dark flat full of old screens and cables, a hidden laboratory with a white capsule for a robot's body | Answer the computer; put the drone's body together; get out; ride down in a bucket to the picture of a beach | B-12, bag, light, talk, codes, memories, riding in a bucket |
| 4 | The Slums | A quarter of piled up houses round a broken lift; red and orange lamps, plants, washing, shops, roofs with string lights | Show the postcard; find Momo; bring him the three note books of his friends; free: music, cans, poncho | An open quarter, trade, showing things, sleeping places, side tasks |
| 5 | Rooftops | Shaky roofs, cranes, a half-built tower full of red growth, a radio mast | Carry the transceiver through the swarms to the top and plug it in | Luring by meow, gates, turning beams, waiting among enemies |
| 6 | The Slums, part 2 | The same quarter, new scenes | Meet Momo in the bar; hear Zbaltazar by radio; find the tracker in Seamus's secret room; go out by the great door with Seamus | People have moved and talk anew; nothing new to collect (PowerPyx) |
| 7 | Dead End | A drain, flooded yards, a lonely house in the dark | Flee; find Doc and bring back his current; burn the way home side by side with him; father and son meet | The Defluxor, a partner who fights along |
| 8 | The Sewers | Round tunnels in lamplight, then halls of flesh with egg sacs and eyes | Raft with Momo, who stays behind at a door; through the nests; B-12 burns out; carry him and run | Eggs, body horror, carrying the friend; the weapon is lost |
'''
t=open(G+'02-content.md').read()
i=t.index('| 1 | Inside the Wall |'); j=t.index('| 9 | Antvillage | A village')
t=t[:i]+R2+t[j:]
open(G+'02-content.md','w').write(t)
RID='''### How the riddles go, step by step

By PowerPyx; chapters 1 and 9 have none. Codes and their clues: below. The free finds stand in the lists.

| Chapter | Steps |
|---|---|
| 2 | Over barrels in the green water. Before the pipes, fetch the bucket on the right, carry it up one level and drop it into the fan. Push one paint can off its platform: that makes a way to the next roof. Push the second off the ledge above: it breaks the window below, the way in. After the chase: tip a board that leans on the wall, roll a barrel under the lit window and climb it, tip a second board, pull the battery out of a box on the left wall: the second fan stops |
| 3 | Stand on the keyboard, once for each line. Four batteries for the slots under the computers: one on the top shelf (by the stool), one on the middle table; a leap on the switch on the right lets a trolley roll, which brings the third and frees the fourth in the corner. The bookcase opens. From the white capsule up to the shelf, push down the box, lay the small body that falls out in the lit spot. Keys for the first door; for the second light up the side room: the code stands behind a paint can |
| 4 | Meow at the sign while the robot on the laundry roof throws paint: the can falls and brings out the owner; take the detergent; Azooz gives a cable for it; Grandma knits the poncho from it; Elliot wants the poncho (needed only in chapter 6). Library: keys from the note on the bed, knock over the stacks of books, open the safe behind them. Zbaltazar's old flat: pull the battery of the air conditioner on the roof, in by its shaft. Three note books to Momo: transceiver |
| 5 | Call a swarm by meowing, draw it back, cross the gap on the beams. One beam turns far enough only when one jumps on it a second time. Double gate: a press on the lock changes which door is open; the first draws the Zurks into the fenced middle, a second and a quick leap over the gap shut them in. In the tower: lead them up the ramp till they are stuck, then over the fence and on by barrel and hanging beams. Four narrow planks: lure them to one side, run over on the other. Call the lift, run rings round the edge of the roof till it is down, by the boxes on to its top and in |
| 6 | Follow Momo closely, or he stands still. He pulls a board from the vent of Seamus's flat; show Seamus the note book of his father; pull down the picture on the far left, type the code; tracker from the white box on the shelf; show it to Seamus, take it to Elliot, bring it back |
| 7 | Doc gives a fuse: out by the window, along the cable to the generator, power on, hold out while Doc's lamp kills. Way back: clear the fence with the beam; push one barrel to the door, roll the other to the far end, up into the vent; a leap on the switch powers the gate; burn the Zurks that leap on Doc while he shuts it |
| 8 | Water gate: from the raft to the right, round the room by the pipes, run through the sacs, press the switch, run a circle to shake off the swarm, back to the raft. Momo holds the next door up: over barrels to the small gap below it. Last room: a floating barrel to the switch, a second switch; the first sets off the alarm. After the last flight touch B-12 a few times to wake him; a console stops the fan |
| 10 | Clothes: leap on three cameras, and a robot in the yard gives a cassette; play it in the back of the clothes shop, take the jacket in front. In the bar push a crate of bottles on the sleeping robot; he goes back to work; climb into his box, be carried into the hat shop, take the helmet. Factory: walk behind the moving cubes; roll a barrel through the lasers; free the second walking robot, set both on the side buttons and a barrel on the third: battery. Way back into the flat: between two turning drones, a box in the hall. Club: change the strange drink for a lever with the two robots right of the stage, set it into the console, press the left and right light buttons, up to the VIP room |
| 11 | Swing the cage left and right until it has struck the metal on the left twice. Keys from the wall to Clementine. Past lasers by boxes and vents to a booth: its switch frees the way to B-12. Two yards: be seen or meow, into a cell, round the block, out through the tall grass, lock (first one drone, then two in one cell). Truck: keys from its door, final switch behind the fence, back and after it |
| 12 | Lead the platform robot to the square on the floor left of the door; press the panel twice; leap on the robot, scratch the wires. Walk over the keys of the three middle rows till every screen is blue. Three consoles: leap on the first and scratch it; push the metal plate off the second from behind; the third at the front, right of the window, low down. Lay B-12 into the panel of the roof |

'''
CH='''
**The first chase, piece by piece** (P741, P682, PowerPyx). It starts where the cat begins to run; that is also the checkpoint.

1. A first alley with two stairs. At each the Zurks come from one side: change to the other.
2. Four Zurks wait below the third stairs: keep to the right wall.
3. A second alley, where Zurks fall from above: change from the right to the left when the first one falls.
4. The last quarter: zigzag, partly luck. It ends with a leap through a window.

On the narrow way past the first shop slowing down a little makes far fewer of them catch hold (P682, who does not say between which steps it lies). They always start from the same places, so the run can be learnt (PowerPyx).

**The second**, chapter 7 (PowerPyx): slide into the drain; round the first groups left or right, or over them by a leap in the middle; up one side of the stairs, let them follow, down the other side and through a small gap below; up a wall, over the water by beams and pipes (push one beam right, then left); from a wall on to a cart that rolls the rest by itself.

**In the Sewers** (PowerPyx): two runs. First through a door on the left, over a long walkway, past a second group on the stairs, then the one of three ways where no Zurk moves, till a drop on to a pipe ends it. The last one follows when B-12 has burnt out. P682 runs along open edges, above all at the switch among the eggs, and many leap past and fall.

**The truck**, chapter 11: over the fence and after it in zigzag under slow fire, then a leap on to its back (PowerPyx).
'''
ed('02-content.md',[
 ('### Dangers\n',RID+'### Dangers\n'),
 ('| 10 | Midtown | A metro station, then a shining shopping street with a turning hologram, police gates, a block of flats, a factory, a club | Find Clementine; worker\'s jacket and helmet for Blazer; steal the atomic battery; sneak back into her sealed flat; read her four clues; get into the club and up to the VIP room; be betrayed |',
  '| 10 | Midtown | A metro station, then a shining shopping street with a turning hologram, police gates, a block of flats, a factory, a club | Find Clementine; dress as a worker for Blazer; steal the atomic battery; read the four clues in her sealed flat; find her in the club; be betrayed |'),
 ('| Swing the cage open; bring Clementine her keys; free B-12 behind lasers; lock drones into cells; flee in a truck; start the metro alone |','| Get out of the cage; free Clementine and B-12; flee in a truck; start the metro alone |'),
 ('| Open the door together; wake the screens by walking over the keys; scratch free three consoles; carry B-12 to the last panel; go out |','| Open the door together; wake three consoles; carry B-12 to the last panel; go out |'),
 ('| White, clean, empty like an airport; silent robots who clean |','| White and clean like an airport lounge (NamuWiki); silent robots who clean |'),
 ('| Down a drain with a way left, middle and right, ending on a cart. It is the one that fails','| It is the one that fails'),
 ('guess: the story needs the cat to run |\n','guess: the story needs the cat to run |\n'+CH),
 ('about two dozen have names we found (05) |','about two dozen have names we found (05). By P413 they stay in their places; only in Midtown a few walk about |'),
])
ed('01-gameplay.md',[
 ('''All are solved in the room or the quarter where they stand. The kinds, with one example each:

| Kind | Example |
|---|---|
| Stop a fan | Drop a bucket into it, or pull out its battery (chapters 2, 4, 8) |
| Make a stair | Walk into a barrel and roll it; push over a board; hang on a beam until it turns (2, 5, 7) |
| Feed a machine | Four batteries into four slots under the computers (3) |
| Find a code | 3748 behind a paint can (3); 1283 behind a picture in the bar (4); 2511 from the hands of four clocks (6); 8542 in a back room of a shop (10) |
| Break something | A paint can through a roof window (2), three police cameras by jumping on them (10) |
| Distract | Paint on the laundry's window brings the owner out (4); loud music in the changing room (10) |
| Be carried | Climb into a box and let a robot take you through the door (10) |
| Trap | Lure Zurks behind a fence, throw the switch (5); lure Sentinels into a cell and lock it (11) |
| Three buttons | Two walking robots and a barrel as weights (10) |
| Work together | B-12 opens the lid, the cat tears the wires (12) |

Fetching chains join them (09, point 11). The longest in the Slums: paint falls → detergent → cable → poncho → Elliot repairs the tracker → Seamus. The longest in Midtown: cameras → cassette → jacket; bottles → box → helmet; both to Blazer.
''','''All are solved in the room or the quarter where they stand. Each one step by step: 02. The kinds, with the chapters where they come:

- **Stop a fan** by a thing dropped into it, by its battery or by a console (2, 4, 8).
- **Make a stair** out of barrels, boards and beams that turn (2, 5, 7).
- **Feed a machine**: batteries, a fuse (3, 7).
- **Find a code** in the picture, clock or writing that hides it (3, 4, 6, 10).
- **Break something** by pushing it down or leaping on it (2, 10).
- **Distract** a person with noise or a spilt pot of paint (4, 10).
- **Be carried** through a door in a box (10).
- **Trap** the enemies behind a gate or in a cell (5, 11).
- **Weights on buttons** (10).
- **Work together**: B-12 opens the lid, the cat tears the wires (12).

Fetching chains join them (09, point 11); the longest runs through chapters 4 and 6, from a pot of paint to the mended tracker.
'''),
 ('**The four chases** and the other places where they wait: 02, table of dangers.','**The chases**, piece by piece, and the other places where they wait: 02, Dangers.'),
 ('- Places and checkpoints: 02, table of dangers.','- Places and checkpoints: 02, Dangers.'),
 ('| 7 to 11 | Dead City: bin, awning, fence; barrels in green water; a bucket carried in the mouth and dropped into a fan; two paint cans pushed off a ledge, the second through a roof window. Neon arrows show the way; watching cameras turn after the cat, and nod when it meows (P195, P245) | Climbing in earnest, first riddles, "somebody helps me" |',
  '| 7 to 11 | Dead City up to the bucket and the two paint cans (steps: 02). Neon arrows show the way; watching cameras turn after the cat, and nod when it meows (P195, P245) | Climbing in earnest, first riddles, "somebody helps me" |'),
 ('The first chase, about a minute, over stairs and round corners, through a window at the end','The first chase, about a minute, over stairs and through two alleys to a window (02, Dangers)'),
])
ed('03-progression-and-economy.md',[
 ('records just under 1 h (Laced Records) |','records just under 1 h (Laced Records). Scenes do not count for the award: playing time less about ten minutes (P682) |'),
])
ed('04-art-and-look.md',[
 (' |<br>| PC | More',' |\n| PC | More'),
 ('<br>The city itself','\nThe city itself'),
 ('| Danger | Picture: `008','| Danger | Picture: `008'),
 ('| The same houses, now without lamps | Brown darkness, orange dots | The eyes of the enemies, one red window |','| The same kind of houses, shutters, rubble, painted walls | Brown darkness, orange dots | The eyes of the enemies, a dull glow from above, one red window |'),
 ('A small crowded room, the first place where nothing hunts; shelves overhead, a worn soft rug below','A crowded room; a high shelf overhead, a worn rug below'),
 ('a large monitor with "NEED HELP", dusty keyboard, a framed degree','a large monitor with "NEED HELP", keyboard, a framed degree'),
 ('| Flickering screens, B-12\'s bright lamp |','| Flickering screens, then B-12\'s torch |'),
 ('at the end the lamps of the antenna go on one after the other','at the end the lamps along the antenna go on'),
 ('window over the yard; then a tight passage with a metal floor','window over the yard; then a passage with a metal floor and grimy walls'),
 ('House not told; the passage red, with violet flashes','House not told; the passage red, the beam violet'),
 ('gate on a chain, two great fans','gate on a chain, fans'),
 ('red eyes, red warning lamps, B-12\'s beam | Disgust, watched |','red eyes, red lamps that flash at the gate, B-12\'s beam | Disgust, watched |'),
 ('warm pipes, moss, one tree, rugs, a noodle kitchen, an open school corner, hand-painted signs','warm pipes, moss, a large tree, rugs, a noodle kitchen, an open corner like a classroom, hand-drawn signs'),
 ('Green, with rust and warm yellow lamps (guess from the words); three flowers in red, yellow and violet','Green, with rust and warm yellow lamps (guess from the words); three plants in red, yellow and purple'),
 ('cloths and a chain with a lamp overhead, a patterned carpet','cloths, a lantern and a hanging plant overhead, a patterned carpet'),
 ('cables, dancers of light on a lift |','cables, dancers of light, one of whom a lever lowers |'),
 ('Coloured beams in haze, screens, lamps one can turn into a path','Coloured beams in haze, lamps one can turn into a path'),
 ('white by NamuWiki ("airport-like"), brown-grey at dusk in our picture','"everything is white and clean" (NamuWiki), brown-grey in our picture'),
 ('- Detail is highest at the height of the cat\'s eyes and in lamplight. Very near','- Detail seems highest at the height of the cat\'s eyes and in lamplight (guess from the pictures). Very near'),
 ('They are cute one by one and horrible in numbers.','One by one they look nearly cute, in numbers horrible (our view).'),
 ('the cone of light on the floor is their whole expression: blue, yellow, red.','their mood shows in the light: blue, yellow, red.'),
 ('In chases the camera leads by itself.','In chases it is fixed (09, point 12). Light and focus follow what one looks at (P195).'),
])
ed('05-story-and-characters.md',[
 ('The metro was closed "due to pandemic restriction", and nobody above opened a door. All died.','The metro was closed "due to pandemic restriction", and the rulers did nothing (memory 27). All died.'),
 ('wants to go no further. He gives the picture with Clementine\'s address.','gives the picture with Clementine\'s address and goes back to his meditation; no source tells why he stays.'),
 ('| Shows the way, wants to go no further | He has found his outside within |','| Shows the way, stays in his village | The calm one among four restless friends (our reading) |'),
 ('Quick, brave, teacher of the children in Antvillage, who call her aunt','Quick, brave; taught the children in Antvillage (TV Tropes), where the robots call her aunt'),
 ('stays behind as a lure; lives |','stays behind as a lure; lives (one GDC paper: is caught again) |'),
 ('| **Elliot** | Before a wall of screens, trembling | Believes that he is always about to break down |','| **Elliot** | At a desk full of screens, trembling | A hypochondriac, says his companion |'),
 ('five friends, five partings, each one harder. Each friend is gone for good once the cat has left his quarter.','five friends, five partings. None of them can be visited again once the cat has gone on (guess for all but the Slums\' people, whose quarter shuts after chapter 7).'),
 ('| Cheerful | Lets the cat scratch |','| Easy-going | Lets the cat scratch |'),
])
ed('06-sound-and-music.md',[
 (' The two men worked on each place for players who put the pad down and listen.',''),
 ('- Radios in Midtown carry the same music that lies under the scene; walking up to one turns the score into a sound in the room.','- Where a radio or player sounds in the scene, as in the clothes shop, its music takes the place of the score (Laced Records). In some places one can switch the tune (P824).'),
 ('pitch, length and tone were matched to make one voice.','all of them were changed in pitch, length and tone.'),
 ('A few numbers (pitch, course) make a person of them; important people have pieces of their own.','Most robots share one stock of voices and differ by a few values such as the course of the pitch; important people have samples of their own.'),
 ('some in the quiet spring of 2020, and people were removed from them.','some in France during the lockdown of 2020, and every human sound was taken out by hand.'),
])
ed('07-controls-and-interface.md',[
 ('| At the first meeting | B-12 names them |','| At the first meeting | B-12 names them. Before the first talk the sign reads "Meet" (P289, translated) |'),
])
ed('10-similar-games.md',[
 ('- **Worse:** very hard, "hundreds of deaths". Nothing for Stray\'s audience.','- **Worse:** very hard, "hundreds of deaths"; uneven save points and vague steering are blamed too (Wikipedia). Nothing for Stray\'s audience (guess).'),
])
ed('09-what-players-disliked.md',[
 ('**How often.** It comes early and late alike.\n\n',''),
 ('**How often.** This is the complaint of the first hours, heads the list of the refunded N reviews and is most frequent in Russian ones.\n\n',''),
 ('**How often.** It fades, faster than most points (see "By year").\n\n',''),
 ('**How often.** It grows with the hours.\n\n',''),
 ('**How often.** Among the refunded N reviews it is second.\n\n',''),
 ('**How often.** Chinese reviews name it four times as often as English ones.\n\n',''),
 ('**How often.** It is a matter of those who finished, and stronger in English reviews.\n\n',''),
 ('**How often.** Rising until 2025. No news post names a change.\n\n',''),
 ('**How often.** Mostly in Chinese and Russian reviews, and mostly in 2022.\n\n',''),
 ('**How often.** Mostly in Chinese reviews.\n\n',''),
 ('**How often.** Most in the first two hours. 45 of','**How often.** 45 of'),
])
