def rep(f, old, new):
    s = open(f, encoding='utf-8').read()
    n = s.count(old)
    if n != 1:
        print('NOT DONE (found %d): %s | %s' % (n, f, old[:60])); return
    open(f, 'w', encoding='utf-8', newline='\n').write(s.replace(old, new))
    print('ok', f, old[:40])
f = '10-similar-games.md'
rep(f, "| What it is | A goose bothers an English village; each area has a to-do list; about one story, ending with a stolen golden bell |", "| What it is | A goose bothers an English village; each area has a to-do list; it ends with the goose stealing a golden bell. A second goose (two players) came with a 2020 update |")
rep(f, "| Better | Clear, funny goals; people notice and react, which gives comedy a partner; a calm look; sold over a million copies by the end of 2019 |", "| Better | Clear, funny goals; people notice and react, which gives comedy a partner; co-op; sold over a million copies by the end of 2019 |")
rep(f, "| Worse | Far heavier to learn; guns and crime at the centre; contains drinking, drugs and sexual scenes (**not for ours**) |", "| Worse | Far heavier to learn (guess); guns and crime at the centre; has strip clubs (**not for ours**) |")
