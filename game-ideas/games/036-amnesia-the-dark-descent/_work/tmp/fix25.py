import sys
def rep(fn, old, new):
    s = open(fn, encoding='utf-8').read()
    if s.count(old) != 1:
        sys.exit("count %d in %s: %s" % (s.count(old), fn, old[:60]))
    open(fn, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print("ok", fn, old[:40])
rep('01-gameplay.md', "What it does not teach: whether a thing must be pushed or pulled, that some obstacles can be broken (one player found that a message said a wall could not be broken, N502; a cracked window hardly looks cracked, N389; a rusty pipe must be jerked to and fro, met about 60% into the game with no hint, N725), that the side story is in the start window.",
    "What it does not teach: whether a thing must be pushed or pulled; that some obstacles can be broken (a wall for which the game even says it cannot be, N502; a cracked window that hardly looks cracked, N389; a rusty pipe to be jerked to and fro, met about 60% into the game without a hint, N725); that the side story is in the start window.")
s = open('07-controls-and-interface.md', encoding='utf-8').read()
i = s.index("4. Not taught:")
j = s.index("\n", i)
line = s[i:j]
print(line)
s = s[:i] + "4. Not taught: whether a door is pushed or pulled; that some obstacles can be broken (a wall for which the game even says it cannot be, N502; a cracked window that hardly looks cracked, N389; a rusty pipe to be jerked to and fro about 60% into the game, N725); where the side story is." + s[j:]
open('07-controls-and-interface.md', 'w', encoding='utf-8', newline='\n').write(s)
