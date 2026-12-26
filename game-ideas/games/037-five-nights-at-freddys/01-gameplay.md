# Five Nights at Freddy's: gameplay

How to read the numbers: values marked *(research notes)* come from two notes by a player who rebuilt the game's rules in a simulator (CeriW on GitHub, based on taking the program apart, plus own tests). The Ludo guide and the page rorotestsite agree with them. *(our sum)* = calculated by us from those values. "N" and "P" with a number are player reviews from Steam.

## 1. The task, winning and losing

You sit in the guard's office of Freddy Fazbear's Pizza from 12 AM to 6 AM.

- **You win** the night when the clock reaches 6 AM. You need not catch, beat or repair anything.
- **You lose** when a robot is in the office with you, or when Freddy finds you after the power has failed. Either way: a sudden scream and a face, static, then a still picture of an empty costume with your eyes in it and the words "Game Over" (`007-game-over-backstage.jpg`).
- **After losing** the same night starts again at midnight. Nothing is kept from the failed try except what you learned.
- **After winning** the next night is unlocked and saved. There is no saving inside a night, and on PC no pause.

There are no lives, no score, no money, no difficulty choice before night 7, no other player and no physics that matter for play. Every scene is a set of finished pictures; the "movement" of the robots is a change from one picture to another.

## 2. Everything you can touch

| Control | What it does | What it costs | Details that matter |
| --- | --- | --- | --- |
| Look left and right | The room picture is a quarter wider than the screen (1600 against 1280 points, measured by us on `010` and `012`) and slides when the pointer nears an edge | Nothing | You can never see both doors at once; both are "JUST out of your peripheral vision" (P3) |
| Left and right **LIGHT** | Lights the blind spot in front of the door (left) or behind the window (right) | One unit of usage while on | Only one light at a time; both go off when the monitor comes up (Ludo guide). On PC a click switches on, another click switches off, so it can be forgotten (N29) |
| Left and right **DOOR** | Drops a steel door in half a second or so (guess); nothing gets through | One unit of usage while shut | Red button = open, green = shut. Needs power to stay down: some players find that silly (P985, N467) |
| **Monitor** bar at the bottom | Pointer over the bar: monitor flips up or down | One unit while up | It opens by accident when you sweep the mouse from side to side (N65) |
| Camera map | 11 cameras; click a box to change | Included | Ten give a picture, the kitchen only sound. While you look, you cannot see the office |
| **MUTE CALL** | Stops the phone message | Nothing | Only there at the start of a night |
| Freddy's nose on the big poster | Squeaks | Nothing | Pure joke; players use it "like a stress ball" (P143) |

You cannot leave the chair, hide, fight, switch off the fan, close the curtains, or shut both eyes and wait: being passive costs power too.

## 3. Time

| Clock | Real length *(research notes)* | What usually happens |
| --- | --- | --- |
| 12 AM | 90 seconds | Phone message; on night 1 nobody can move |
| 1 AM to 5 AM | 89 seconds each | 2 AM Bonnie gets faster; 3 AM and 4 AM Bonnie, Chica and Foxy get faster |
| 6 AM | - | Bell and cheering children, night won |

A whole night is 535 seconds, or 8:55. The phone versions may run faster: one unverified page says about 45 seconds an hour, so a night of about 4:30 (wiki-en.org). The clock shows only full hours. That vagueness is useful: "the clock shows only hours, so you stay tense" (P95, our translation).

## 4. Power: the heart of the game

You start each night with 99%. "Usage" is shown as one to four coloured bars: one bar for the lamp and fan, one more for each door, light or raised monitor, four at most (Ludo guide; our pictures show one bar at rest and two with the monitor up). The game never says what a bar costs. According to the research notes:

- every bar takes about **0.1% per second**;
- every night adds a small hidden extra on top, growing from night to night.

The author calls these rates his best estimate, because sources disagree; in his formula the first tool in use adds nothing. We follow the bars on the screen (`019-both-doors-shut.jpg`: two doors down, three bars).

| Night | Hidden extra per second | Used by doing nothing all night *(our sum)* | Left for tools *(our sum)* | One tool may stay on for *(our sum)* |
| --- | --- | --- | --- | --- |
| 1 | 0.010% | 59% | 40% | 6 min 39 s of 8:55 |
| 2 | 0.017% | 62% | 37% | 6 min 6 s |
| 3 | 0.020% | 64% | 35% | 5 min 48 s |
| 4 | 0.025% | 67% | 32% | 5 min 21 s |
| 5 and later | 0.033% | 71% | 28% | 4 min 37 s |

So a guard who does nothing uses up most of the power anyway, and by night 5 one single door can be kept shut for only half of the night. This table is the whole difficulty curve on the player's side. There are two more ways to lose power: **Foxy's knock** takes 1%, then 6%, then 11% at each visit (section 6), and a robot that refuses to leave a shut door makes you pay for every second.

At 0% the doors open, lights, monitor, fan and lamp die, and section 7 begins.

## 5. How the robots decide

There is no hunting intelligence. Each robot has a level from 0 to 20. At fixed moments it gets a chance to move; the game draws a number from 1 to 20, and if it is not higher than the level, the robot moves. Level 1 therefore means 5% per chance, level 20 means always *(research notes)*.

| Robot | A chance every | N1 | N2 | N3 | N4 | N5 | N6 | Rises during the night |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Freddy | 3.02 s | 0 | 0 | 1 | 1 or 2 | 3 | 4 | never |
| Bonnie | 4.97 s | 0 | 3 | 0 | 2 | 5 | 10 | +1 at 2, 3 and 4 AM |
| Chica | 4.98 s | 0 | 1 | 5 | 4 | 7 | 12 | +1 at 3 and 4 AM |
| Foxy | 5.01 s | 0 | 1 | 2 | 6 | 5 | 16 | +1 at 3 and 4 AM |

What that feels like *(our sum)*: Bonnie at level 1 moves about every 99 seconds, at level 5 every 20, at level 10 every 10, at level 20 every 5. The different clocks never fall into step, so the pattern always feels new although the rule is tiny. Middle levels are in a way nastier than 20: at 20 a robot leaves a shut door after five seconds at most, at 8 it may stand there for half a minute while you pay.

## 6. The enemies one by one

**What they have in common.** They do not hear or see you. They never run from room to room before your eyes: if a robot moves in the room you are watching, that camera goes black for a few seconds. If two are in one room only one is drawn (P469). Bonnie, Chica and Freddy never go back to the stage in the same night (Ludo guide).

### Bonnie, the rabbit: left side, unpredictable
- **Way:** stage, dining area, backstage, west hall, supply closet, west hall corner, left door; he jumps back and forth between them.
- **Notices:** nothing. Cameras do not slow him.
- **At the left door:** at his next success he walks in if it is open, or returns to the dining area if it is shut.
- **You learn of him by:** the light (a sting sounds when a face appears), or the camera in the corner.
- **Answer:** shut the left door, wait, check with the light, open again.

### Chica, the hen: right side, slower and louder
- **Way:** stage, dining area, restrooms, kitchen, east hall, east hall corner, right door.
- **Sign:** pots and pans clatter while she is in the kitchen, where the camera has no picture. While you hear them, Chica is not at the right door.
- **At the right window:** same rule as Bonnie, mirrored.

### Freddy, the bear: patient
- **Active** from night 3. He cannot leave before both others have left the stage; alone at level 20 in the custom night he starts only after 3 AM, when they do.
- **Way:** always the same: stage, dining area, restrooms, kitchen, east hall, corner, office. He comes on; he does not wander.
- **Notices the camera:** while the monitor is up his chances fail. After a success he still waits: 15 seconds at level 1, 10 at level 4, none from level 10.
- **Sign:** a low laugh at each move. In the kitchen his music box tune plays. On camera only his eyes are easy to see.
- **At the last corner (camera 4B)** the rule turns round: now only a look at 4B itself holds him, and he slips in while you look at *any other* camera. You never see him at the window. A shut right door sends him one room back.
- **Inside** he waits until the monitor is down and then attacks with a chance of 25% per second. He never pulls it down himself, so holding it up until 6 AM would save you, if the power lasts.

### Foxy, the fox: the one who punishes neglect
- **Place:** alone behind a curtain in Pirate Cove (camera 1C). Four stages: hidden, peeping out, standing outside, gone (`062-pirate-cove-closed.jpg`, `027-pirate-cove-foxy-peeking.jpg`, `063-pirate-cove-foxy-stepping-out.jpg`, `064-pirate-cove-empty.jpg`).
- **Notices:** *any* use of the cameras freezes him, and he stays frozen for a random 0.8 to 16.7 seconds after you lower the monitor.
- **Attack:** once gone he runs down the west hall. The run starts when you look at camera 2A, or by itself after 25 seconds. He is the only one seen running.
- **Shut left door:** he bangs on it, takes 1%, 6%, 11% of the power and begins again at stage one or two. **Open door:** the night is over.
- **Why he exists:** the other three only kill you after you raise and lower the monitor, so a player could simply sit still. Foxy closes that hole (TV Tropes).

### The golden bear: the secret
- **Chance:** each look at camera 2B has a tiny chance (0.001% in the Ludo guide, 0.0001% in the research notes) that the party poster turns into a yellow bear face without eyes, with a child's giggle.
- **Effect:** when you lower the monitor he sits in the office (`020-golden-freddy-in-office.jpg`). Raise the monitor within about five seconds and he is gone. If you stare at him, his face fills the screen and **the game closes itself**.
- He can also be called by typing 1, 9, 8, 7 as the four custom levels (TV Tropes).

### What happens when Bonnie or Chica gets in
Nothing, at first. The door and light on that side stop working and only click with an error sound. A breath may be heard while the monitor is up. The scream comes when you lower the monitor; if you keep it up, it is pulled down after about 30 seconds. You often die seconds after the real mistake, which is frightening the first time and annoying later: "when you can't do anything for ten seconds before you die, they just become anoying" (N103).

## 7. When the power fails

1. Everything stops and the doors open. Up to 20 seconds of dark blue room and distant steps.
2. Freddy's face lights up in the left door, blinking to a tinny music box version of the Toreador song, for up to 20 seconds (`070-blackout-face-in-door.jpg`).
3. Full black: complete silence in the research notes, soft steps coming nearer in TV Tropes. Then the scream (`071-freddy-blackout-attack-frame.jpg`).

Each part ends by chance (20% every 5 seconds, in the last part 20% every 2 seconds), so it can last more than 40 seconds, long enough for the 6 AM bell to save you *(research notes)*. This is the best designed minute of the game: you can do nothing but hope, and hope is sometimes right.

## 8. Night by night

| Night | What is new | How hard |
| --- | --- | --- |
| 1 | Learn the room. Bonnie may stir at 2 AM, Chica and Foxy at 3 AM | Easy; the first three minutes are safe |
| 2 | All but Freddy active from the start; the caller explains door lights and the curtain | First deaths |
| 3 | Freddy leaves the stage; robot voices at the corners (research notes; a Steam guide says from night 4); Chica strong | Middle |
| 4 | Foxy at 6, later 8; heads twitch on camera | A wall for some: one player spent 80% of his time here (P416) |
| 5 | All strong, power short; the phone message is garbled noise | Hard: "like trying to juggle twelve eggs" (P84) |
| 6 | Optional; levels 4, 10, 12, 16 | Very hard |
| 7 | Custom: any level from 0 to 20 for each | From toy to near impossible; "4/20" (all four at 20) took one player eight hours (P135), another 57 tries on a phone (Google Play) |

## 9. The first 15 minutes, step by step

| Real time | What the player sees and does |
| --- | --- |
| 0:00 | A warning screen as the game starts (review P78: "There's a warning at the start of this game."; Pocket Gamer mentions a "not for the faint hearted" warning on phones; its exact words: not found). Then the title screen: grey static, half a bear face that twitches. Two words: New Game, Continue |
| 0:10 | A newspaper advert for the job, with "Not responsible for injury/dismemberment" in small print; fade; "12:00 AM 1st Night" |
| 0:20 | The office. 99%. The fan roars, the phone rings. The caller is friendly and unsure; he reads a company greeting that promises "a missing person report will be filed within 90 days", then says what the robots will do to you |
| 0:20 to 3:20 | Nobody can move. The player finds out by touch how looking, lights, doors and monitor work, and clicks through all cameras. Many waste power now, because the warning ("Gotta conserve power") is the last sentence of a long call |
| about 3:20 | 2 AM. Bonnie can move. The player looks at the stage again: two figures instead of three. This is the first real scare, and it is silent |
| 4:50 | 3 AM. Pots in the kitchen, a shape in the dining area. The player starts to shut doors too early and too long |
| 7:45 | 5 AM. Power is low; our pictures show 28% and 13% at this hour. The player learns to watch the number instead of the clock |
| 9:15 | 6 AM. A black screen with the big "6 AM" (`075-six-am-screen.jpg`), bell, cheering children, relief. One player names "to just seeing that 6am" among what stays with them (P476) |
| 9:30 | Night 2. The caller explains blind spots and the curtain. Robots move from the first minute |
| about 11 to 14 | First death for most (guess): Bonnie in the left door, or Foxy running. Pocket Gamer counted "four fear-quits just fifteen minutes into the game" |

## 10. How the game teaches itself

- **By voice.** Five phone calls give the rules a night at a time and always a little late or wrongly. Night 1 warns about power, night 2 about blind spots and the curtain, night 3 gives a useless tip ("try playing dead!") and takes it back.
- **By a safe start.** Three quiet minutes *(our sum)* for finding the buttons.
- **By labels.** DOOR, LIGHT, MUTE CALL and the camera boxes (CAM 1A and so on), and on screen the hour, the night, "Power left", "Usage" and the room name (`063-pirate-cove-foxy-stepping-out.jpg`). No written help explains them.
- **By death.** Every scream names the robot that got you and thereby the side you neglected.

What it does **not** teach: what a usage bar costs, that Freddy's rule flips at 4B, what killed you when Freddy did. About Foxy it only hints: right after naming the curtain, the night 2 call says he "becomes more active if the cameras remain off for long periods of time" (Genius transcript), but not that any camera will hold him. "The game doesn't make it apparent how Freddy works and forces you to rely on Google" (N949). The long first call also traps beginners, who listen while the power runs out (N1, N37, N118).

## 11. How players really play it

After a few hours nearly everyone ends in the same loop: left light, right light, one short look at a camera, repeat. P923 does it in under five seconds with camera 4B, which stalls Foxy and holds Freddy at once. Of eleven cameras only three or four are still used (stage, Pirate Cove, 4B, sometimes the hall). P581 calls this the loss of the best part: "tense watching" becomes "tense reflex survival" (our translation). On nights 1 and 2 even simpler tricks work, such as leaving the left door shut after the first hour (Ludo guide).

Ways round the game: a skip key (`02-content.md`, section 6), or letting a laptop sleep while the clock runs on (P464).

## 12. Where tension, relief and laughter come from

| Feeling | Cause in the rules | Example |
| --- | --- | --- |
| Dread | You must do the frightening thing to survive | Opening the door you just shut; lowering the monitor. "You still will dread looking down from the camera for fear of an Animatronic hiding behind it" (P51) |
| Suspicion | Absence is the signal | The empty stage; the open curtain |
| Pressure | Three clocks at once: hour, power, enemies | 5 AM with 12% (`014-office-with-plush-dolls.jpg`) |
| Guilt | The mistake is nearly always yours | "More often than not the player will end up panicking and being punished for it" (P2) |
| Helplessness | No weapon, no exit, known outcome | The blackout |
| Relief | A clear, kind signal at the end | 6 AM bell and cheering: "truly blissful" (P581, our translation) |
| Laughter | Dry voice, bad employer, friends screaming | The caller, the pink dismissal slip, watching someone else jump: "scared but laughing" (P621) |
