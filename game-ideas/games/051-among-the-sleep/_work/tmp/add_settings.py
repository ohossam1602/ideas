# add the four PCGamingWiki settings screenshots by hand (526 px wide: below the gm size filter, no larger ones exist)
import sys
from PIL import Image
base = "D:/Omar Games/games/051-among-the-sleep/"
src = "https://www.pcgamingwiki.com/wiki/Among_the_Sleep"
rows = [
 ("116-settings-general.jpg", "wiki_general.png", "Options, general (screenshot of July 2019, 526 pixels wide): Show Subtitles, Commentary Track, Show Crosshair Dot, Field of View 90, Language, Pajamas \"Bear\" with a small picture of the pattern, Apply", "Few settings in thin storybook letters on black; the pyjamas are picked with a small picture beside their name"),
 ("117-settings-video.jpg", "wiki_video.png", "Options, video: Resolution, Quality level, Fullscreen, Gamma \"Adjust\", SSAO, FXAA, Depth Of Field, V-Sync, Dynamic Light Shafts", "Depth of field and light shafts can be switched off; there is no switch for the sway or the fear effect"),
 ("118-settings-controls.jpg", "wiki_input.png", "Options, controls: Look Sensitivity, Look Smoothing, Invert Look Up/Down, Use Joystick; keys W A S D, Q and E to lean, LeftControl crawl, LeftShift sprint, Space climb, Tab View Memories, F hug, Mouse0 interact, R Rotate Object, Throw Object \"None\", Console \"None\"", "A full key list; an action that a puzzle needs (throwing) must never start with no key"),
 ("119-settings-audio.jpg", "wiki_audio.png", "Options, audio: master, effects, ambient and music volume, all at 100 %, and a 5.1 switch", "Separate volumes let a player turn down one loud layer and keep the others"),
]
ix = base + "images/index.md"
text = open(ix, encoding="utf-8").read()
for name, png, shows, learn in rows:
    assert name not in text, name
    Image.open(base + "_work/tmp/" + png).convert("RGB").save(base + "images/" + name, quality=94, subsampling=0)
    text = text.rstrip("\n") + f"\n| {name} | interface | {shows} | {learn} | {src} |\n"
# notes and the line of picture 018
def rep(t, old, new):
    assert t.count(old) == 1, old[:60]
    return t.replace(old, new)
text = rep(text, "No usable picture was found of the main menu, the options menu, the game-over pacifier, the touch controls or the furnace monster of the Prologue.",
  "No usable picture was found of the main menu, the game-over pacifier, the touch controls or the furnace monster of the Prologue. The four option screens (116 to 119, from PCGamingWiki) are only 526 pixels wide; no larger ones are offered there.")
old018 = "| Door handle seen from below with the hand icon on it; the handle is as large as the hand | Nothing is explained by text: the icon alone says that a door now needs height and a pull |"
new018_shows = "A door with a large black lever handle; under it a small brass latch and keyhole, the hand icon on the latch"
new018_learn = "The lock is a second, smaller part: climb up, flip the latch, then push the door; the hand icon marks the part that works, without a word"
text = rep(text, old018, f"| {new018_shows} | {new018_learn} |")
open(ix, "w", encoding="utf-8", newline="\n").write(text)
kt = base + "_work/keep.txt"
k = open(kt, encoding="utf-8").read()
k = rep(k, "c032 | interface | door-handle-hand-icon | Door handle seen from below with the hand icon on it; the handle is as large as the hand | Nothing is explained by text: the icon alone says that a door now needs height and a pull",
  f"c032 | interface | door-handle-hand-icon | {new018_shows} | {new018_learn}")
k = k.rstrip("\n") + "\n# repair 2026-12-25: 002, 033, 069 and 092 dropped to make room; 116-119 (PCGamingWiki option screens, 526 px) added by hand to images/ and index.md\n"
open(kt, "w", encoding="utf-8", newline="\n").write(k)
print("done")
