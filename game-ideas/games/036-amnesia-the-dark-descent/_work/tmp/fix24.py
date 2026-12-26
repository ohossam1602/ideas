import sys
def rep(fn, old, new):
    s = open(fn, encoding='utf-8').read()
    if s.count(old) != 1:
        sys.exit("count %d in %s: %s" % (s.count(old), fn, old[:60]))
    open(fn, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print("ok", fn, old[:40])
rep('11-how-ours-could-be-better.md', "| **Naked prisoners** (**not for ours**) | studio rule | prisoners in plain worn clothes, seen through doors |\n",
    "| **Naked prisoners** (**not for ours**) | studio rule | prisoners in plain worn clothes, seen through doors |\n"
    "| **Former lovers as hunters and captives, hints of sexual abuse** (Justine, **not for ours**) | studio rule | rivals or former colleagues of one trade who were cheated by the same person; a childhood of cold experiments by a parent, with no abuse of that kind |\n")
rep('00-overview.md', "a potion of forgetting, rituals and a magic orb, naked prisoners.",
    "a potion of forgetting, rituals and a magic orb, naked prisoners, and in the side story Justine former lovers turned hunters and victims and hints of sexual abuse.")
