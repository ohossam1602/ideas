import io, sys, os
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
BASE = r"D:\Omar Games\games\051-among-the-sleep"
M = {
 "07-controls-and-interface.md": [('"here you can do something"', 'says: here you can do something')],
 "08-what-players-liked.md": [('"About 447 of 998" is a count by hand', 'A figure such as *about 447 of 998* is a count by hand'),
                              ('"how would a two-year-old do this?"', '*how would a two-year-old do this?*')],
 "10-similar-games.md": [('"child, bear, dark house"', '*child, bear, dark house*')],
 "11-how-ours-could-be-better.md": [
   ('"how would *this* hero do it?"', '*how would this hero do it?*'),
   ('"Find three, bring them back" as the main task', 'The task *find three, bring them back* as the main task'),
   ('"Saved just now" or "You will start again at the kitchen door"', '*Saved just now* or *You will start again at the kitchen door*'),
   ('"A quiet night, an uneasy night, a bad night?"', '*A quiet night, an uneasy night, a bad night?*'),
   ('"Is it my fault?" or "Who is looking after whom?"', '*Is it my fault?* or *Who is looking after whom?*'),
   ('"one night, about three hours"', '*one night, about three hours*'),
   ('"wish there was more"', '*wish there was more*'),
   ('"The first half hour is free. The whole story costs X, once. No advertising."', '*The first half hour is free. The whole story costs X, once. No advertising.*'),
   ('"weak, at home, with a human secret"', '*weak, at home, with a human secret*'),
 ],
}
for name, pairs in M.items():
    p = os.path.join(BASE, name)
    t = open(p, encoding="utf-8", newline="").read()
    for old, new in pairs:
        c = t.count(old)
        if c != 1:
            print("MISS", name, c, old[:80]); continue
        t = t.replace(old, new)
    open(p, "w", encoding="utf-8", newline="").write(t)
    print(name, "done")
