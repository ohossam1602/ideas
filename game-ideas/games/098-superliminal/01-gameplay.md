# Superliminal: gameplay

Where a rule comes from a player, the review number stands behind it. Where players disagree, both sides are given. Pictures stand in the folder `images/`; a short number such as `012` means the first three digits of the file name.

## The one rule everything grows from

1. Point at an object that can be grabbed and click. The pointer changes to a hand; the object gets a white outline while it is held (pictures `019-bouncy-castle-held-in-hand.jpg`, `041-chess-piece-against-its-own-hole.jpg`).
2. While you hold it, the object **always covers the same part of your view**. The game puts it as far away as it can go: against the wall, the floor or the thing behind it (P160, P699).
3. When you let go, it stays there with the size that fits this distance. A block that hid a far wall *is* now as big as that wall.
4. Then it falls down near you. Now it fills more of your view than before; pick it up again, let it go high up again, and it grows once more.

What follows from this:

| You do | Result | Source |
|---|---|---|
| Look up and let go | The object drops from high up and becomes **bigger** | P699, P27 |
| Look down and let go, or press it against a near wall | It becomes **smaller** | P699, P971 |
| Hold it over your head and drop it again and again | It grows step by step; many players do nothing else | P27, P571, N962 |
| Take something far away through a gap, a window or over a wall | It can be grabbed at any distance and lands in your hand | P160, P34, P699 |
| Let go of something large | It pushes other things with more force; its mass changes with its size | N28, P324 |
| Drop a large and a small thing | The large one falls slowly and sounds deep, the small one falls fast and sounds high | P93 |

## All rules found

### Grabbing and placing

| Rule | Detail | Source |
|---|---|---|
| Only chosen things can be grabbed | In most rooms one or a few. Which ones changes from chapter to chapter: an object that worked in one level may be dead in the next | N431, N492, P212 |
| How to see it | The pointer changes when you look at a usable thing; since the update of 13 November 2021 multiplayer shows more clearly what cannot be grabbed | N492; news 2021-11-13 |
| Turning | Hold the right mouse button. Only one axis turns: you cannot tip an object forward or sideways as you like | picture `002`; N25, N781, N1001 |
| No distance key | The mouse wheel does not change the distance; one player asks for exactly that | N781 |
| No placing behind | An object can't be put behind another object | N439 |
| Contact | Two objects that touch may push each other away; stacking is hard | N1001 |
| **One object, one trick** | What can be copied or pulled can't be resized by carrying: "only one mechanic applies per actionable item". Where copying is the trick, a click on an object always makes a copy: "In some areas, all objects are duplicated when selected." This is one reason why the tricks are hardly ever combined (see 09-1) | N130; P99 |
| Sizes jump | Some players find that a thing jumps from "somewhat large" to huge with nothing in between | N976 |
| Doors that filter | Some passages let you through but not the object. A maker says in the commentary that otherwise one box would solve the whole game; for the player it means "leave everything here" | P22, P93, P360, N511 |
| Too big for the door | A thing can only pass a door if it is small enough, the same goes for you | P139, P699 |

### Moving

- Walk with W, A, S, D and look with the mouse (N194). A controller works too (see `07`).
- **No running and no crouching** (N478, N102, N530). Walking speed stays the same except when you are small: then you move and fall much more slowly and hear wind (N481, P27, P110, N142).
- A jump reaches about knee height (N238). There is a short pause before the next jump (N557).
- **Automatic climbing:** if you jump against an edge just above you, you are pulled up. Players call it "mantle" and like it more than almost any other detail: "Whichever dev added this, you're a genius." (N286); also N166, P881.
- You can climb your own objects, also slopes; on steep ones you get stuck (N557, P896).

### Saving, failing, starting again

- **You cannot die and nothing hurts you** (P615, N514, P199). A fall either leads further or puts you back.
- The game saves alone at checkpoints and when you quit (P143, P20). There are no save slots to choose (P143). The saves go into the Steam Cloud (Steam; P143).
- The pause menu has **Reset To Checkpoint**; since 23 November 2020 it shows how long ago the last checkpoint was (news).
- Finished chapters can be started again from a list; single rooms can't (P896). You can't walk back to earlier rooms inside a chapter (P297). The list also shows which hidden things you still miss (N133).
- A mistake that locks a room (object lost, falling out of the map) is mended with the reset; in co-op it does not always restore everything, for example an alarm stays off (N308, N309).

### Pressing buttons

- Orange floor plates open a door as long as something heavy lies on them: a block, a chess piece (picture `001`).
- Later the same plate is used with a trick: the big chess piece on it turns out to be painted on the wall and floor (P68).
- Fire alarms, fire extinguishers, radios, drink machines, alarm clocks and light switches are pressed with the same click.

## The tricks, one after the other

The game is a string of rules that each live for a few rooms. "Each mechanic is introduced, fleshed out a bit, and then put away without overstaying its welcome" (P56) is the friendly view. "When the rules change in every single room, they're not puzzles anymore - they're just blind guesses." (N1) is the other.

| No. | Trick | How it works | Where |
|---|---|---|---|
| 1 | **Growing and shrinking** | See above | from chapter 1, comes back everywhere |
| 2 | **Ramp** | A wedge of cheese or a leaning sign becomes a slope | 1, 2 |
| 3 | **Reaching through** | In a closed room you look through a gap in the wall and take things from outside; then you climb out | end of 1 (P34) |
| 4 | **Painted pieces that line up** | Marks on walls, floor and furniture are nonsense until you stand on one spot; there they become a cube or a door (perhaps also a chess piece, picture `041`, guess) and turn real. The game helps: near the right spot it moves the view into place by itself | 2 for the cube on the trolley (by its pink hotel; pictures `012`, `013`); door of sticks and paint: chapter not named (P68) |
| 5 | **Real thing turns into paint** | The other way round: a thing you put down is smeared flat over wall and floor | chapter not named (P139, N134) |
| 6 | **The tool that breaks the floor** | A staircase is made large as learned before; it falls, breaks the floor, and you fall with it | chapter not named (N925; a spiral staircase, P127). Two guesses: 3, the only chapter whose patch notes name a stairway, or 7, the only one whose patch notes name a breaking floor (news 2020-11-12, 2020-11-23) |
| 7 | **Going into the dark** | The only exit is the corner you cannot see; a plank over a pit shows only as a black shape; a glowing exit sign is your lamp | 4 (P23, N115, N205) |
| 8 | **Copying** | Each click leaves a copy of the thing at a fixed place in your view. Doors, apples and clocks pile up to stairs. The right mouse button removes all copies | 5 (P615) |
| 9 | **Pulling a room apart** | Single wall parts such as an air vent can be drawn out like a drawer and walked on; used in one room only | "early on", chapter not named (N850, N853) |
| 10 | **Changing your own size** | Two linked doors, one small, one large: go in large, come out small. The doors can be picked up and resized | 6 (P27, N697, N28) |
| 11 | **The house in the house** | You pick up the very house you are standing in, and carry it into itself, until the dream breaks | 6 (P110, P127, N820) |
| 12 | **Tipped world** | Floors become walls; you fall sideways through corridors | 7 |
| 13 | **Look the other way** | A corridor with left and right end: the side you look at first is walled up. You must look where you do *not* want to go | 7 (N86, N1011, P524) |
| 14 | **Follow the arrow** | A maze of lifts: go only where the exit sign or arrow is lit | 7 (N897, P632) |
| 15 | **Black and white** | Black is hole or wall, white is floor, and then the reverse; a white staircase has to be walked into and then climbed as a black one; in other places one walks into a shadow | 8 (N925, N289, P942) |
| 16 | **Walking inside pictures** | Kaleidoscope corridors, the view fed back into itself, light storms: only walking | end of 8 and 9 (N80, N860) |

## The first fifteen minutes, step by step

Put together from pictures and reviews; the exact order of single rooms can differ slightly.

1. **Warning.** Before the title a notice speaks of flashing light and of feeling detached from yourself (N46, news 2023-02-20).
2. **Television.** An advert for Dr. Pierce's "SomnaSculpt" dream therapy: patent *pending*, next to the *second overflow car park* of the university medical centre (P160). The first jokes are hidden in words that sound serious. The screen flashes "help" (N27).
3. **Waking up** in a small warm hotel room (number 208, N27), alarm clock on the bedside table (`007-hotel-bedroom-front.jpg`). The clock is the first thing to click.
4. **A desk with a contract** you sign with a click; it frees the clinic of all responsibility (P324, N804). An early lesson: a click does something.
5. **The first beige rooms.** Letter blocks and orange chess pieces lie about (`002`, `003`, `004`). Nothing explains the rule. You take a small block, it is suddenly huge. A cardboard box says "HOLD RIGHT CLICK TO ROTATE".
6. **Too big in the way:** a pawn fills the corridor (`005`). Take it, look down, let go: it is a toy.
7. **Block on plate:** a floor button, a door, a block (`001`). The machine voice speaks as in a test laboratory.
8. **High ledge:** build a step from blocks, then a ramp of cheese (P68, P67).
9. **The broken promise:** the last room has no exit. The solution lies *outside*: through a gap in the wall something can be grabbed (P34). The big look behind the scenery follows in chapter 2, when an exit sign as a ladder takes you over the wall (P23).
10. **First radio:** Dr. Glenn Pierce speaks, very kindly, and does not know where you are. Then a lift, a loading joke, the next bed.

## How it teaches

- **Almost no text.** Key hints stand on things of the world: a cardboard box says how to turn, another hint says that the right mouse button removes copies (P615). Many players love that; others call new tricks unexplained (N853, P699, P615).
- **One thing in the room.** Early rooms hold a single object and a single plate, so trying is enough.
- **Expectation as teacher.** The game first makes you sure of a rule and then breaks it: after several real blocks and pieces comes a painted one (P68).
- **A trap taken away.** In one room (not named) an achievement confused people even more, so the makers "disabled an achievement here until the second playthrough"; the player who tells this read it on the web after finishing (N933). Lesson: no joke achievement in a room whose rule is new.
- **Radio lines as hints.** One player notes that a sentence on the radio tells you how to pass the chessboard room in chapter 8 (P810). In the last real puzzle a voice gives the solution after some minutes (N1).
- **Sound and colour as hints.** Right and wrong sound different, and colour leads the eye (P360).
- **Automatic help with lining up** (P68).

**Where the teaching fails**, named again and again:

| Place | Why people get stuck | Reviews |
|---|---|---|
| Apple against the fan (5) | The fan blows the apple away. The solution uses the exact place in the view where a new copy appears, and the game never says a word about that; it only tells how to remove copies | P615, P592, P569, P730, N1011, N853, P475 |
| Look-the-other-way corridor (7) | The hint "Perception is not reality" stands there once; those who miss it walk in circles for a long time. The makers changed it on 23 November 2020: "Labyrinth - Dead-end Hallway puzzle tweak" (news 2020-11-23) | N1011, N625, P632, P161, P809, P356 |
| A room not named | One player needed "AN HOUR", because "i was imagining an entire puzzle that didn't even exist", and read later that the room had once been even more confusing (see "How it teaches", last point but three) | N933 |
| The moon | Visible all over the hall, but it can only be grabbed from the right place; nothing says that it is a thing | N625, N648, P592 |
| Lift maze (7) | Only the lit arrow counts; no earlier, easier version | N860, N897, P632 |
| Inflatable castle in the pool (6) | One knows what to do, but the size has to be hit exactly, and jumping up fails | N781, N143, N583, N925, N446 |
| Keyhole room with two doors (6) | Doors must fit through a keyhole; objects slip away | N1001, N697 |
| Plank over the pit (4) | The plank can only be seen as a black shape | N115 |

Other ways to win exist: some solved the fan room with copies of the fire alarm or the extinguisher instead of the apple (P132, P569), one carried a can from the first drink machine through chapter 8 and used it in a late puzzle (P827), and piles of doors reach nearly every ledge (N134).

## Is there tension without danger?

Yes, and it is the most quoted surprise: "There is nothing in the game except you." (P199)

- **Expectation:** red streaks on the floor, a giant shadow of a knife, a door ajar, wind and distant noises, but nothing ever comes (P5, P748, N62).
- **Falling:** the floor gives way again and again. Some feel their stomach drop with joy, others count "7x times in less than 10 minutes" (N1014).
- **Loops:** corridors that end in the same brick wall (P110).
- **Being small:** slow steps, wind, giant furniture.

## Challenge mode

Opens after the first ending. It uses the rooms you know, but each marked puzzle has a limit: so many grabs, so many jumps (news 2020-11-05; P748). There are 32 of them, says a player who solved 29 without help (P896), at least six of them in chapter 1 (N892); one player finds that whoever has done the timed run has already solved 95% of them as asked (P44); the level also counts time.

- Good: it teaches fast solutions for the timed run (P748) and one needs only an evening.
- Bad: not every room takes part, there is no jump from one challenge to the next, so you walk all the empty parts again, and "Only 1 (ONE) puzzle in the game had any actual changes made to it for the Challenge Mode." (N894). The reset key in the last chapter throws you back to the start of the level instead of the challenge (N615). Hitting exact sizes with few tries is luck, say others (P878, P896).

## Playing against the clock

The game counts the time itself. An hour is easy to reach, half an hour is tight: the first six chapters take at least 18 to 20 minutes, the last two about 5:30 each because they are only walking (P95). Others report 28:30 (P101) and 27:06 (P559). In chapter 7 there is a two-minute speech; the makers left a short cut in the wall beside the lift (P829). After the end a black screen of more than ten seconds still counts, and you must quickly click the alarm clock (P552). Speedrunners differ: a friendly scene with many categories (P274), or "the worst game i've ever speedran" because objects throw you around by chance (N557).

## Playing together

**Co-op (since 17 December 2021, up to 4):** the whole story game. Friends can pick each other up, shrink, throw and copy each other (P390, P266). That is great fun and breaks most puzzles: "you can solve basically every puzzle in two steps grabbing each other" (N204). Rules one should know before buying: chapters must have been finished alone before they can be played together, progress and achievements are not kept, and after the last opened chapter you land at its start again (N202, N223). The update of 20 February 2023 mended the case where the host has no opened levels; whether the rule itself fell is not proven (no review after that day says it). That progress is thrown away was still told in December 2026 (N1012).

**Battle royale "Group Therapy" (since 5 November 2021, up to 12):** a race through a random row of rooms to the exit sign, three rounds make a session. Everyone is a chess piece (picture `061`). Objects and other players can be grabbed; power-ups disturb the others (details in `02`). From 2022 on most write that nobody is there (N501, N761, P568, P290); a player in 2026 still found half an hour to an hour of fun before the rooms repeat (P896).

## Is there a second way through the story?

One branch: at the end of chapter 4 the light comes back and a pawn peeps round the corner. If you follow it instead of walking on, you get a short secret ending with credits full of dogs (N386, P818, P720; picture `029`). The way there: switch on the generator and run straight back after the pawn (P424); one player got the same credits by going back against the way on purpose and jumping down into the abyss (P615). It opens nothing and does not count as finishing the game (N578, P475). Several people took it for the real end: "I was ready to request a refund until I looked it up and discovered that no, it wasn't the "real" ending." (N967) Pressing Continue goes on with chapter 5 (N386, P897).
