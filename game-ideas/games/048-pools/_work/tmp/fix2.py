import pathlib
def rep(name, old, new):
    p = pathlib.Path(name)
    t = p.read_bytes().decode("utf-8")
    assert t.count(old) == 1, (name, old[:60], t.count(old))
    p.write_bytes(t.replace(old, new).encode("utf-8"))
rep("05-story-and-characters.md", '(a "lost sheep" note and a Morse code message in Chapter 0, a whisper)', '(a "lost sheep" note in Chapter 0, a secret Morse code message, a whisper)')
rep("05-story-and-characters.md", "A secret Morse code message is hidden in this chapter; a player's comment under the studio's itch.io post says it reads", "There is also a secret Morse code message: a player's comment under the studio's itch.io post on this chapter says it reads")
rep("07-controls-and-interface.md", "(file 01, the first 15 minutes).", "(file 01, the first 15 minutes; its times are guesses).")
rep("10-similar-games.md", "a builder is a cheap source of new rooms, but only a few POOLS players ask for one:", "players can supply new rooms, but only a few POOLS players ask for an editor:")
