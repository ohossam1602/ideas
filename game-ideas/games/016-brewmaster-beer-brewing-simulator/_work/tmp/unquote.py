import io, sys
root = r"D:\Omar Games\games\016-brewmaster-beer-brewing-simulator"
jobs = {
    "01-gameplay.md": ["stop at 50 minutes"],
    "05-story-and-characters.md": ["own a medium tub", "make something for my mother's birthday"],
    "07-controls-and-interface.md": ["Take the bag out first."],
    "09-what-players-disliked.md": ["stop at 65 degrees", "wake me when it is done", "do the obvious thing here",
                                    "something dark for a cold evening", "show me what this recipe needs", "skip", "do it again"],
    "10-similar-games.md": ["judged from the store page", "it is too sour and a bit flat", "too many things at once"],
    "11-how-ours-could-be-better.md": ["two notes that differ by one at most", "own a medium tub", "take exactly 35 g",
        "when it is clear", "book of happy accidents", "make a series of this design",
        "something that tastes like the last day of the holidays", "Last time it was the one with ginger. I dreamt of it.",
        "make a batch in a medium vessel", "The bag is still inside. Take it out?",
        "My grandfather's drink. It was orange, it pricked the nose, and there was a tree.", "Warmer. And less loud.",
        "Sleep, or one more?", "65 degrees", "10 minutes"],
}
for fn, strings in jobs.items():
    p = root + "\\" + fn
    t = io.open(p, encoding="utf-8").read()
    for s in strings:
        q = '"' + s + '"'
        n = t.count(q)
        if n:
            t = t.replace(q, "*" + s + "*")
        print(fn, n, s)
    io.open(p, "w", encoding="utf-8", newline="\n").write(t)
