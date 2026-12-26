import sys
def rep(fn, old, new):
    s = open(fn, encoding='utf-8').read()
    if s.count(old) != 1:
        sys.exit("count %d in %s: %s" % (s.count(old), fn, old[:60]))
    open(fn, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print("ok", fn, old[:40])
rep('07-controls-and-interface.md', 'Destructoid judged the controls "awkward and ponderous" for fighting, which the game does not offer (2010).',
    'Destructoid wrote that the physics controls, the slow walk and the dark make play feel "awkward and ponderous" and would punish any try to fight back, which the game rightly does not offer (2010).')
