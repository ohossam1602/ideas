import io, re

def load(p):
    return io.open(p, encoding='utf-8').read()

def save(p, s):
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)

p = '04-art-and-look.md'
s = load(p)
for n in range(13, 6, -1):
    a = '## %d. ' % n
    assert s.count(a) == 1, a
    s = s.replace(a, '## %d. ' % (n + 1))
new = """## 7. Animation, weather and time

**Animation**

- The only actor on screen is mostly the player's own arm: the broom or mop swings, the roller swells and runs up the wall, the hammer swings (`019-sweeping-kitchen-with-broom.jpg`, `024-painting-next-strip-outlined.jpg`, `027-hammer-with-flying-bricks.jpg`).
- Assembly is a close view in which one part glows and is turned (`031-valves-with-blue-glow.jpg` to `035-fuse-box-close-up.jpg`).
- Movements repeat exactly: "every movement while fixing or building is seemingly the same" (N450). The Spinoff (2018) asks of the slow ones: "If the game knows that its animations are tedious, slow and pointless, what's their worth in the first place?"
- Rubbish has no animation: it vanishes.
- In the add-ons animals move and play (a husky pulls a rope toy, `081-tug-of-war-with-a-husky.jpg`; parrots fly, `082-aviary-with-two-parrots.jpg`). No person walks anywhere: buyers are still portraits, clients of later add-ons are drawn figures beside a text box (`075-client-speaks-over-fly-through.jpg`).

**Weather and time of day**

- Day turns into night while you work; it can be switched off, and since September 2026 a slider fixes the hour.
- Winter houses have snow, which is shovelled (`041-snow-shovel-in-the-garden.jpg`).
- The Farm add-on (2023) brought changing weather with rain; the settings can switch overcast and rain off (`089-settings-gameplay-with-hands.jpg`).

"""
a = '## 8. People and characters'
assert s.count(a) == 1
s = s.replace(a, new + a)
save(p, s)

p = '05-story-and-characters.md'
s = load(p)
a = 'Sources for wishes: GP, TG, yekbot.com, powerupgaming.co.uk.'
assert s.count(a) == 1
looks = ("**Looks** (3D heads in a round frame; read from the buyer cards and pictures): Chang has short dark hair, thin glasses and a blue collar. "
         "Gorgio has spiky pink hair, red glasses and a small beard (`055-buyer-stylist-and-his-bathroom.jpg`). "
         "Jack is a grey-haired man with glasses and a dark jacket (`058-buyer-investor-and-cheap-room.jpg`). "
         "The Jantarts are a grey couple, he with glasses and moustache (`056-buyer-retired-couple-and-carriage.jpg`). "
         "The Jonsons crowd six faces into one circle, the grandmother in dark glasses (`057-buyer-big-family-and-snow-villa.jpg`). "
         "Raphael has a blond quiff and a goatee, the Smoths are a woman with long hair and glasses beside a dark-haired man, and Veronica has a purple bob and dark lipstick (`018-tablet-buyer-likes-and-dislikes.jpg`). "
         "Dolan is a fair-haired man in suit and tie (the small icon beside his line in `040-buyers-comment-while-working.jpg`). "
         "Maria has dark hair tied back and a dark top (`064-bunker-buyer-and-teal-kitchen.jpg`). "
         "Pictures that show Jimmy Traitor, Lonewolf37 and Ted Arrown by name were not found.\n\n")
s = s.replace(a, looks + a)
save(p, s)

p = '03-progression-and-economy.md'
s = load(p)
a = 'There is no level, no star rating and no reputation. A done job at 70 percent opens the next one just like 100 percent.'
assert s.count(a) == 1
s = s.replace(a, a + ' I found no daily tasks, streaks or timed events in any of the sources on the PC and console game; new content comes only with updates.')
save(p, s)
print('ok')
