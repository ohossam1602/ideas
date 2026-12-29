import sys,pathlib
R=pathlib.Path(sys.argv[1])
def ed(f,pairs):
    p=R/f; t=p.read_text("utf-8")
    for a,b in pairs:
        n=t.count(a)
        if n!=1: print("!!",f,n,a[:90]); continue
        t=t.replace(a,b)
    p.write_text(t,"utf-8")
ed("02-content.md",[
 ("first bowl for the brew, map A; plans of dryer, cage trap, campfire, stone ring |","first bowl for the brew, map A |"),
 ("notes, bamboo; plans of killer trap, grill rack, water collector |","notes, bamboo |"),
 ("beds, hammock, fish traps, water filter plan, bamboo smoker plan; many","beds, hammock, fish traps; many"),
 ("needs the fuel; snare trap plan in the cave |","needs the fuel; cave below |"),
 ("small cave with the plan of the log bed |","small cave with a log bed, tins, dried beef |"),
 ("diaries, a map, caiman; plans of prawn trap, rod trap, campfire |","diaries, a map, caiman |"),
 ("(PinDrop, Knoef, Steamah, Bloxodes, news.) The notebook marks","(PinDrop, Knoef, Steamah, Bloxodes, news.) The drawings for buildings that are learnt at these places stand under \"Buildings\". The notebook marks"),
])
ed("01-gameplay.md",[("(22 such places, PinDrop), or from","(22 such places, PinDrop; list: 02, \"Buildings\"), or from")])
ed("_work/notes.md",[("most pad buttons (seven are known, 07)","most pad buttons (six are known, 07)"),("9 logs or 30 long sticks (N755, 2025)","9 logs or 30 long sticks (N755, November 2024)")])
