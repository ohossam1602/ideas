import re,sys
sys.stdout.reconfigure(encoding="utf-8")
src=r"\b[PN]\d{1,4}\b|\b0\d\d\b|\b100\b-|Knoef|Guide|guide|Steam|news|Gaming\.net|Thumb Culture|Movies Games|TestingBuddies|SVG|COGconnected|TheXboxHub|Rapid Reviews|Item Level|Hinsusta|WayTooMany|PCGamingWiki|Gamepressure|magicgameworld|[Pp]atch|studio|[Ss]creenshot|store|PlayStation|Xbox|guess|estimate|not found|Not found|trophy"
for f in ["01-gameplay.md","03-progression-and-economy.md","04-art-and-look.md","05-story-and-characters.md","07-controls-and-interface.md"]:
    for i,l in enumerate(open(f,encoding="utf-8"),1):
        s=l.strip()
        if not s or s.startswith("#") or re.fullmatch(r"\|[-| :]+\|?",s): continue
        if re.match(r"\|\s*[^|]*\|",s) and (s.count("|")>=2):
            if re.search(r"^\|\s*(Where|Counter|Action|Source of money|Item|Event|Guest|Who|Point|Sound|Setting|Feature|Quest|Character)\s*\|",s): continue
        elif not (s.startswith("- ") or s.startswith("* ") or re.match(r"\d+\.",s)):
            continue
        if not re.search(src,s): print(f[:2],i,s[:175])
