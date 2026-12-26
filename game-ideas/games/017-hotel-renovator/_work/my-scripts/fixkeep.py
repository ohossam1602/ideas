p="D:/Omar Games/games/017-hotel-renovator/_work/keep.txt"
L=open(p,encoding="utf-8").read().splitlines()
new={
"c085":"c085 | character | memory-at-the-pool | Cutscene on the roof terrace: a dark-haired man in a brown suit holds out his hand, a woman in a long red dress turns away; a column of water rises in front. Probably the flashback \"Brilliant Memory\" about young Roy and the ring in the pool (guess). Not for ours: a love story. | The past is shown in the very place the player has just repaired, so the find in the pool gets a meaning.",
"c066":"c066 | effect | fireworks-over-the-city | Last scene: white-haired Roy in a flowered shirt and his old love watch the fireworks from the terrace; balloons placed by the player hide her. | Cutscenes use the real room with the player's things in it: charming, but the camera must check what is in its way.",
"c033":"c033 | play | newspaper-and-diamonds | Behind the hidden door: boxes, burnt papers, big diamonds and the old newspaper \"From bellboy to a hotel owner\" with a man beside a horse, quest \"Lucky race\". Not for ours: the money came from a bet on a horse. | A secret room as reward for a puzzle is excellent; the finder's gift should come from a clean source.",
"c081":"c081 | character | rock-band-films-in-the-lobby | Cutscene: a singer and two guitar players film a music video in the unrenovated lobby at night, a film lamp on a tripod, BB101 watching from the desk. | A show that uses the player's place as a stage. It ends with explosives that empty the lobby, also when it was already renovated.",
"c057":"c057 | interface | booking-app-late-floor-1 | The same app after the story: eight rented rooms on floor 1, cleanliness 7 to 10, satisfaction 10.6, profit +223 750 $ a day. | Compare with the early picture: the profit grew more than 2 000 times, but there is no new decision on the page.",
"c092":"c092 | character | guest-event-yes-or-no | A dark-haired woman with crowns behind her (a beauty queen, guess) asks for a private room: portrait, a few lines of text, buttons Yes and No; a guest with cowboy hat walks through the lobby. | A request as one card with one choice. Saying no costs nothing according to players, so the choice has little weight.",
"c086":"c086 | character | cowboys-horse-in-the-lobby | The cowboy's horse stands beside the elevator (the pink neon loops above its head belong to a lamp behind it, guess); furniture bar open at the category \"Special\" (Russian text). | Absurd guests are what people remember and tell. The menu bar shows seven category icons at a time and must be scrolled.",
}
out=[]
for l in L:
    k=l.split("|")[0].strip()
    out.append(new.pop(k) if k in new else l)
assert not new, new
open(p,"w",encoding="utf-8",newline="\n").write("\n".join(out)+"\n")
print(len([l for l in out if l and not l.startswith("#")]))
