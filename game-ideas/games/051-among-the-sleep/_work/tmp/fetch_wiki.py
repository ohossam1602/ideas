import sys
sys.dont_write_bytecode = True
sys.path.insert(0, "D:/Omar Games/tools")
import gm
r = gm.get("https://images.pcgamingwiki.com/d/d7/Among_the_Sleep_-_Input.png")
open("D:/Omar Games/games/051-among-the-sleep/_work/tmp/wiki_input.png", "wb").write(r["data"])
print(r["type"], len(r["data"]))
