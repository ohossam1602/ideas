p='/home/user/gmwork/checks/097-1.md'; s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r("Not a word of it in the manual, though five reviews name it as the reason to stop.","Not a word of it in the manual, though five bad reviews complain of it.")
r("About 230 of the 302 reviews cited in files 02 to 09 were looked up; most say what the manual says.","Well over 200 of the cited reviews were looked up; nearly all say what the manual says.")
r("The cannon has fired 9,318,067 times when the player reads the result, and shot 9,318,054 was the one that found the Eye (P88): so the find lies 13 loops back, and only then did the statues wake somebody. (That link between the two numbers is my conclusion; mark it.)","When P88 read the result, the cannon had fired 9,318,067 times, and shot 9,318,054 was the one that found the Eye. So the find lies before the first loop of that player, and the counter shows how many loops one has lived since (my conclusion; mark it).")
r("- 09-14: \"N12\" is a keyboard fault of 2020 and not the fish; N145, N153 and N839 fit.\n","")
r("- 01, section 11 and 02: \"bells\" as part of the add-on's puzzles has no source in N828 (alarm clocks, candles, power cut, lights).\n","")
r("| right for alarm clocks; N828 names no bells |","| alarm clocks right; \"bells\" stand in no saved review (row above) |")
r("    - `00`, \"Length\": add-on","    - `02`, section 10, and `06`, section 4: \"bells\" in the add-on: no saved review speaks of them; N828 names alarm clocks, candles, lights and a power cut.\n    - `00`, \"Length\": add-on")
r("07-controls-and-interface.md | right trigger","06-sound-and-music.md | bells and alarm clocks are part of the puzzles (N828) | alarm clocks are part of the puzzles (N828) | N828\n02-content.md | with houses, lifts, candles, bells. | with houses, lifts, candles, alarm clocks. | N828, P970\n07-controls-and-interface.md | right trigger")
open(p,'w',encoding='utf-8').write(s)
