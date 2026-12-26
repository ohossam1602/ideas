import sys
def rep(fn, old, new):
    s = open(fn, encoding='utf-8').read()
    if s.count(old) != 1:
        sys.exit("count %d in %s: %s" % (s.count(old), fn, old[:60]))
    open(fn, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print("ok", fn, old[:40])
rep('02-content.md', "| Puzzles named in sources | a box that throws slide pictures on a wall (`053-justine-slide-projector-puzzle-a.jpg`, `054-justine-slide-projector-puzzle-b.jpg`); a machine under time pressure;",
    "| Puzzles named in sources | a slide puzzle, a box that throws shadow pictures on a wall (`053-justine-slide-projector-puzzle-a.jpg`, `054-justine-slide-projector-puzzle-b.jpg`), followed by hide and seek with the blind enemy in a large store room (TV Tropes, `051-justine-dark-storage.jpg`); a machine under time pressure;")
rep('02-content.md', "White Night (a hospital, 2011; its ModDB page calls it award winning, `064-custom-story-hospital.jpg`)",
    "White Night (a hospital, 2011, `064-custom-story-hospital.jpg`; its start window shows a ModDB Mod of the Year 2011 editors' choice badge, `063-custom-story-start-window.jpg`)")
rep('images/index.md', "Two castle plans pinned on a board while a memory plays", "Two pages with castle floor plans on a slanted reading board while a memory plays")
