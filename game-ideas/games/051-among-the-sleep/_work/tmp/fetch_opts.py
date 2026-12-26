import sys
sys.dont_write_bytecode = True
sys.path.insert(0, "D:/Omar Games/tools")
import gm
base = "D:/Omar Games/games/051-among-the-sleep/_work/tmp/"
for name, url in [("wiki_general.png", "https://images.pcgamingwiki.com/1/11/Among_the_Sleep_-_General.png"),
                  ("wiki_video.png", "https://images.pcgamingwiki.com/1/1c/Among_the_Sleep_-_Video.png"),
                  ("wiki_audio.png", "https://images.pcgamingwiki.com/f/fb/Among_the_Sleep_Audio_settings.png")]:
    r = gm.get(url)
    open(base + name, "wb").write(r["data"])
    from PIL import Image
    print(name, r["type"], len(r["data"]), Image.open(base + name).size)
