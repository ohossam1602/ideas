import os, sys
sys.stdout.reconfigure(encoding="utf-8")
p = r"D:\Omar Games\games\039-little-nightmares\06-sound-and-music.md"
t = open(p, encoding="utf-8").read()
E = []
E.append(("| Helpers | Christian Vasselbring (audio designer), Christian Björklund (support) | search text of an interview in The Sound Architect; the page itself could not be opened |",
          "| Helpers | Christian Vasselbring (audio designer; he also wrote the soundtrack piece \"Prison Walls\"), Christian Björklund (support) | search text of an interview in The Sound Architect, the page itself could not be opened; Audiomack |"))
E.append(("Known titles from the soundtrack, as named in reviews:", "Titles that reviews and notes speak about:"))
E.append(("| Hunger 1 and 2 | Same family, broken | The hunger attacks |", "| Hunger I, II and III | Same family, broken | The hunger attacks |"))
E.append(("and came to all music services on 8 November 2018 (Bandai Namco). Number of tracks: not found (looked on the Steam page and at Bandai Namco).",
          "and came to all music services on 8 November 2018 (Bandai Namco; Audiomack dates the album 31 October 2018)."))
tracks = (
"**The whole main album, 24 tracks** (Audiomack; all by Tobias Lilja except number 3): "
"1 Lure of the Maw, 2 Parasites, 3 Prison Walls, 4 Hunger I, 5 Lights Out, 6 The Death Waltz, 7 Little Lost Things, 8 Six's Theme Part I, "
"9 The Janitor Awaits, 10 The Nomes' Nest, 11 Cold Feet, 12 Cornered, 13 Moaning Drone, 14 Hunger II, 15 A Feeling for Meat, 16 New Arrivals, "
"17 March of the Guests, 18 The Way Out, 19 Hypnosis, 20 The Lady Circles, 21 Hunger III, 22 Six's Theme Part II, 23 Beneath the Waves, 24 Prison Toys. "
"The order seems to walk through the game, chapter by chapter (guess).\n\n"
"**The add-on album \"Secrets of the Maw\", 13 tracks** (Audiomack, dated there 30 June 2021): March of the Guests (launch trailer version), "
"Surface Tension, Looking Up, Nothing but a Nome, Idle Hands, Fire in the Belly, Inner Life, Ascent of the Lady, In Residence, What Do You See?, "
"The Lady Circles (trailer version), A Room with a View, The Masked Remains.\n\n"
"## 6. How sound helps you play")
E.append(("## 6. How sound helps you play", tracks))
bad = 0
for old, new in E:
    n = t.count(old)
    if n != 1:
        print("COUNT", n, old[:80]); bad += 1; continue
    t = t.replace(old, new)
open(p + ".tmp", "w", encoding="utf-8", newline="\n").write(t)
os.replace(p + ".tmp", p)
print("problems", bad)
