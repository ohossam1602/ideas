"""prompts.py: the start message for each teammate, so that every one of a kind gets the same words. For the lead only.
  prompts.py finish|check|repair|new NNN [ROUND]
"""
import json, sys
G = {int(g["no"]): g for g in json.load(open(r"D:\Omar Games\tools\state\games.json", encoding="utf-8"))}
kind, no = sys.argv[1], int(sys.argv[2]); rnd = int(sys.argv[3]) if len(sys.argv) > 3 else 1
g = G[no]; n, name, fo = f"{no:03d}", g["name"], g["folder"]
print({
 "finish": f"Finish the manual for ONE game: {name} (game {n}). Teammates before you were stopped; you take over. Read your whole brief first, D:\\Omar Games\\briefs\\{fo}.md, then _work\\handover.md and the end of _work\\notes.md in your folder D:\\Omar Games\\games\\{fo} (write only there), see what is really there, and carry the brief out to its end; it holds the task, the rules and the tools. Keep what is good, do nothing twice, invent nothing. You work in advisor mode: ask the advisor when the brief says so. End with at most ten lines, as the brief says.",
 "new": f"Make the manual for ONE game: {name} (game {n}). Read your whole brief first, D:\\Omar Games\\briefs\\{fo}.md, and carry it out from start to end; it holds the task, the rules and the tools. Your folder: D:\\Omar Games\\games\\{fo} (write only there); if it already holds work, go on from it. Invent nothing. You work in advisor mode: ask the advisor when the brief says so. End with at most ten lines, as the brief says.",
 "check": f"Check the manual of ONE game: {name} (game {n}), round {rnd}. You didn't write it. Read your whole brief first, D:\\Omar Games\\tools\\check-brief.md, and carry it out from start to end. The manual: D:\\Omar Games\\games\\{fo} (change nothing there). Rules and tool: D:\\Omar Games\\briefs\\{fo}.md. Your report: D:\\Omar Games\\checks\\{n}-{rnd}.md. You work in advisor mode: ask the advisor when the brief says so. Be strict and fair, prove every gap. End with at most five lines, as the brief says.",
 "repair": f"Repair the manual of ONE game: {name} (game {n}). Read your whole brief first, D:\\Omar Games\\tools\\repair-brief.md, and carry it out from start to end. The manual: D:\\Omar Games\\games\\{fo}. The checker's gaps: D:\\Omar Games\\checks\\{n}-{rnd}.md. Mend exactly those gaps, look every fact up yourself first, keep everything else as it is. You work in advisor mode: ask the advisor when the brief says so. End with at most five lines, as the brief says.",
}[kind])
