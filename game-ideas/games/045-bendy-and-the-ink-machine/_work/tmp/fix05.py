p = r'D:/Omar Games/games/045-bendy-and-the-ink-machine/05-story-and-characters.md'
lines = open(p, encoding='utf-8').read().split('\n')
for i, l in enumerate(lines):
    if l.startswith('**Looks.** Bare black body in dungarees'):
        add = (' The tapes are read as hinting at a tie between Sammy and Susie Campbell (Wikipedia, "Bendy (franchise)"): '
               '**not for ours**; make them two colleagues who write a song together and fall out over the credit.')
        if 'two colleagues who write a song' not in l:
            lines[i] = l.rstrip() + add
            print('added at line', i + 1)
open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
