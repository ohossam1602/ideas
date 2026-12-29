exec(open('_work/tmp/r2w/ed.py').read())
import re
f=F('09-what-players-disliked.md')
N={
1:"Decide whose story it is. Put what everybody needs to understand on the main road and only the extras into hidden finds. New lines for street people after each step of the plot are cheap: three per person and stage. More: 11, numbers 11 and 13.",
2:"A price that follows the length, the length said openly, and a finished world to walk in with new tasks after the end: 11, numbers 22 and 10.",
3:"One skill that grows, each new thing used at least three times and never taken away: 11, number 2.",
5:"Show what one does, minute by minute, and say what the game is not (not an open world, no free climbing): 11, number 22. A promise kept is worth more than a wish list filled by the wrong people.",
6:"Offer both, a free leap with a soft magnet and a switch for help, and rules that hold everywhere: 11, numbers 1 and 3.",
7:"If the promise is calm, keep the danger calm too, or say it on the store page. Slower pursuers after failures, a way past, a checkpoint in every bend, tests with people who seldom play: 11, numbers 5 to 7.",
8:"Easy is fine; dull is not. Build riddles from what the animal alone can do: smell, hearing, slipping through, being underestimated. Two solutions in one room: 11, number 9.",
9:"Three open quarters with corridors between them, all open after the end, and a warning before each point of no return: 11, numbers 10 and 17. Here one robot warns in the Slums and nobody in Midtown (N560).",
10:"Fixed step, catch net, a button *I am stuck* and repairs for years: 11, number 18. A chapter restart must keep all finds. These faults are still reported more than three years after the last patch.",
11:"Errands with an animal's reason and in an animal's way, no chain longer than two links: 11, number 4. Let one errand change the street for good, so that the walk was worth it.",
12:"Mouse and keyboard tested in every scene, the camera never taken away while one steers: 11, number 7. Raise the camera a little when an animal hero walks in open streets.",
13:"Whoever chooses an animal must build the rules around it: it does not read, does not trade and does not take orders. Let people misunderstand it, and let the plot move because of that. A helper who wants something else than the animal: 11, number 12.",
14:"One landmark for eye, ear or nose in each alley, and help in three steps, always called: 11, number 15.",
15:"Reward with something used at once: a new sleeping place, a trick, a person who greets the hero (11, number 14). Show at the end of each chapter what was left behind and let the player jump to that spot. Leave out achievements that need luck.",
16:"Answer the question of the first scene in the last one and let the player walk in the place that was the goal: 11, number 11. If the end stays open on purpose, show that somebody meant it so.",
17:"One question about sickness in the first menu that sets view, distance, blur, turning and the dot together, each to be changed singly: 11, number 8.",
18:"Save each find and the place on leaving, keep three older states: 11, number 16.",
19:"The hero is on the screen all the time, so its fur comes first, in close-up too: 11, number 19.",
20:"The player chooses the coat, with enough patterns to build one's own pet: 11, number 20. It costs little, and here 15 P reviews ask for it unasked. A photo mode likewise: this kind of game is advertised by its players' pictures.",
22:"Shaders built before the first scene, the worst room as the measure: 11, number 24.",
23:"Whatever the first ten minutes teach the player to love must come back in every chapter: 11, number 25.",
24:"Strange things are welcome if one person in the game finds them strange too: 11, number 26.",
25:"Another picture for failure, and a word on the store page whether the animal comes through alive: 11, number 21. P543 does it for the studio: \"The good news is no cats die.\" (P543, 7 h, December 2024, 15 helpful).",
}
for i,t in N.items():
    pat=re.compile(rf'(\n### {i}\. (?:(?!\n### |\n## ).)*?\*\*For our game\.\*\* )[^\n]*',re.S)
    f.t,n=pat.subn(lambda m:m[1]+t,f.t)
    if n!=1: print('!!',i,n)
f.save()
f=F('11-how-ours-could-be-better.md')
f.r("Each new kind is used at least three times, each time in another sense.","Each new kind is used at least three times, each time in another sense; balance and speed grow with it.")
f.save()
f=F('01-gameplay.md')
f.r("- **Light leads.** A meow makes screens and lamps that lie on the way light up (P255, P289). Neon arrows,","- **Light leads.** Lamps that answer a meow (section 3), neon arrows,")
f.r("- **Sound leads.** Drips and air conditioners always sound the same at the same place, so that one finds the way (A Sound Effect).","- **Sound leads** by fixed noises at fixed places (06).")
f.r("that brushing boxes makes noise (P413), or which badges are missing (N750).","or that brushing boxes makes noise (P413).")
f.save()
f=F('06-sound-and-music.md'); f.r("| Not told, apart from the cats calling from above after the fall (P289) |","| Not told, apart from the call of the other cats (below) |"); f.save()
f=F('07-controls-and-interface.md'); f.r(" The Neco factory has only two points (P741).",""); f.save()
f=F('02-content.md')
i=f.t.index('## The 12 chapters'); j=f.t.index('The look of each place in detail')
s=re.sub(r' \((?:`[^`]*\.jpg`(?:, )?)+\)','',f.t[i:j]); f.t=f.t[:i]+s+f.t[j:]
f.save()
