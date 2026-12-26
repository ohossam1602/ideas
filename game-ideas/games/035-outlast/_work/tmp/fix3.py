# -*- coding: utf-8 -*-
"""Layout of the add-on chapters (gamepressure), death and struggle details, two picture-based mends."""
import sys, pathlib

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(r"D:\Omar Games\games\035-outlast")

LAYOUT = {
    "Underground Lab": "a straight walk from storage room over reception to the work desk; after the break-out a cell, washroom, corridors, one vent and a decontamination chamber",
    "Hospital": "rooms patrolled by the cook around the trapped doctor (canteen with ice room, washroom, dark side rooms); then crematorium, an upper floor by ladder and ledge, library, corridors hung with plastic sheets, gas room",
    "Recreation Area": "open yards joined by jumps, a tunnel and ladders; keep to the fence in the fog; a court; at a fork a bridge and a ladder up",
    "Prison": "indoors again, one way only: through a room of the dead to the radio, then narrow shelves, a barred door, the same hole as in the base game, a long run to a window",
    "Drying Ground": "under a broken fence to the church; control room and back to the fence, twice; then a run into another building, a pool, a ladder, a climb and a fall",
    "Vocational Block": "attic of gaps between shelves; walls to climb; a sewing room with the way on behind the hunter; flight to a lift shaft; then Gluskin's house: kitchen, vent, hall of bodies, and back the same way",
    "Exit": "known rooms in a new order: Male Ward, TV room, stairs down to the front door, the car",
}

def once(t, old, new, where):
    n = t.count(old)
    if n != 1:
        sys.exit(f"{where}: found {n}x: {old[:90]!r}")
    return t.replace(old, new)

p = ROOT / "02-content.md"
t = p.read_text("utf-8").replace("\r\n", "\n")
head = "## The chapters of Whistleblower\n\n"
a = t.index(head) + len(head)
b = t.index("\n## ", a)
lines = t[a:b].rstrip("\n").split("\n")
assert lines[0].startswith("| Chapter | Place | Goal |"), lines[0]
new = ["| Chapter | Place | Layout | Goal | Hunter | New |", "|---|---|---|---|---|---|"]
for ln in lines[2:]:
    cells = [c.strip() for c in ln.strip().strip("|").split("|")]
    assert len(cells) == 5, cells
    new.append("| " + " | ".join([cells[0], cells[1], LAYOUT[cells[0]]] + cells[2:]) + " |")
t = t[:a] + "\n".join(new) + "\n\nThe layouts follow gamepressure's add-on walkthrough (read 2026-12-25).\n" + t[b:]
p.write_text(t, "utf-8", newline="")
print("02: table with layout written,", len(new) - 2, "rows")

p = ROOT / "01-gameplay.md"
t = p.read_text("utf-8").replace("\r\n", "\n")
t = once(t, "The Twins' machete kills at once on every level (TV Tropes; gamepressure).",
         "The Twins' machete kills at once on every level (TV Tropes; gamepressure). A one-hit kill is shown through the hero's eyes: Walker takes off the head, Trager stabs and cuts it off (TV Tropes).", "01 health")
t = once(t, "| Shake off | when a normal patient grabs you, a short struggle; then you may run | does not work on Walker (one player) |",
         "| Shake off | when a normal patient grabs you, a short struggle (first version: shake the mouse; reworked on 24 Sep 2013, the new input is not named in the sources read); then you may run | it can be failed (PCGamingWiki shows how to stop that); does not work on Walker (one player) |", "01 struggle")
p.write_text(t, "utf-8", newline="")
print("01 done")

p = ROOT / "04-art-and-look.md"
t = p.read_text("utf-8").replace("\r\n", "\n")
t = once(t, "| Soldiers | black armour, helmets, rifles (`064-dead-soldiers-in-the-lab.jpg`, `091-dlc-soldiers-and-tragers-body.jpg`)",
         "| Soldiers | grey camouflage, face masks, helmets, rifles (`064-dead-soldiers-in-the-lab.jpg`, `091-dlc-soldiers-and-tragers-body.jpg`)", "04 soldiers")
t = once(t, "Damage is shown as a red edge with drops (`060-walker-grabs-the-player.jpg`, `070-hangar-daylight-and-damage.jpg`)",
         "Damage is shown as a reddish edge (`060-walker-grabs-the-player.jpg`) and red stains at the side of the view (`070-hangar-daylight-and-damage.jpg`)", "04 damage")
p.write_text(t, "utf-8", newline="")
print("04 done")
