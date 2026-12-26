import sys
def rep(fn, old, new):
    s = open(fn, encoding='utf-8').read()
    if s.count(old) != 1:
        sys.exit("count %d in %s: %s" % (s.count(old), fn, old[:60]))
    open(fn, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print("ok", fn, old[:40])
f = '12-sources.md'
rep(f, "all 18 achievements with descriptions (Russian games site, English texts for 15) (02) |\n",
       "all 18 achievements with descriptions (Russian games site, English texts for 15) (02) |\n"
       "| https://gamepretty.com/amnesia-the-dark-descent-all-notes-tinderboxes-guide/ | a text list (8 October 2021), said to be compiled from the wiki: all 21 notes and 9 Justine notes by area, all 151 tinderboxes, missable ones (02, 03) |\n"
       "| https://steamcommunity.com/app/57300/discussions/0/810919691058945136 | players on Justine's slide puzzle, 2013-2018 (02) |\n")
rep(f, "The Steam community guides page asked for a pause and could not be opened.",
       "The Steam community guides list asked for a pause earlier and was not opened.")
rep(f, "| Full list and texts of notes, diaries, loading texts | Fandom and StrategyWiki refuse; two walkthroughs do not give them |",
       "| Full texts of notes, diaries and loading texts; number of diary pages | Fandom and StrategyWiki refuse; two walkthroughs and a note list do not give them |")
rep(f, "| Exact solutions in Justine, especially the second room | no open walkthrough gave the steps |",
       "| Full steps of the second and third rescue in Justine | no open walkthrough gave the steps; a forum answer gives only the slide order |")
