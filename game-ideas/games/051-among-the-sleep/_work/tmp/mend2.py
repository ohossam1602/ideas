import io, sys, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
p = r"D:\Omar Games\games\051-among-the-sleep\images\index.md"
pairs = [
 ("Second memory: the mother's white figure holds the music box in black hands-breadth contrast, hand icon on it | The mother is always cut off at the head by the low camera: near, huge and not to be reached",
  "Second memory: the mother's white figure holds the dark music box in both hands, hand icon on it, the room around in black and white | Seen from below the white figure fills the view: near, huge and not to be reached; the one dark object is the thing to take"),
 ("House in the Forest: the old well with crank and roof, a toy hanging from it, a child's drawing at its foot, blue fog and a wall lamp on a far tree | Clear outline against bright fog; the collectible drawing is placed where the player looks anyway",
  "House in the Forest: the old well with crank and roof, two pacifiers tied together hanging from the roof, a child's drawing of a figure with yellow eyes at its foot, blue fog and a wall lamp on a far tree | Clear outline against bright fog; the small hanging toy and the sheet of paper are the only pale things near and pull the eye"),
 ("entries Resume, Options, Load From Last Checkpoint, Main Menu |", "entries Resume, Options, Load From Last Checkpoint, Main Menu, and above them \"Hint: Press ESC to cover your eyes\" |"),
 ("reads \"Five thirsty animals upon a dry dry hill\"; toy train rails", "reads \"Five thirsty animals upon on a dry dry hill\" (the doubled word stands on screen); toy train rails"),
 ("Teddy's heavy lids make him kind and a little sad", "looking up from under his lids, Teddy seems kind and a little sad"),
 ("Three warm window squares in blue-black are enough to say: there is the way", "A few warm window squares in blue-black are enough to say: there is the way"),
 ("a purple toy caterpillar two steps away just visible", "a pink-purple plush toy with antennae two steps away just visible"),
 ("For study only: never use these in a game, a shop page or anything public.\n",
  "For study only: never use these in a game, a shop page or anything public.\n\nMany pictures are 1024 pixels wide and carry a PortForward mark: that walkthrough is the only complete picture record of the game. No usable picture was found of the main menu, the options menu, the game-over pacifier, the touch controls or the furnace monster of the Prologue.\n"),
]
t = open(p, encoding="utf-8", newline="").read()
for old, new in pairs:
    c = t.count(old)
    if c != 1:
        print("MISS", c, old[:80])
        continue
    t = t.replace(old, new)
    print("ok", old[:60])
open(p, "w", encoding="utf-8", newline="").write(t)
