def add_after_table(name, first_row_prefix, note):
    s = open(name, encoding='utf-8').read().split('\n')
    i = next(k for k, l in enumerate(s) if l.startswith(first_row_prefix))
    while i < len(s) and s[i].startswith('|'):
        i += 1
    s[i:i] = ['', note]
    open(name, 'w', encoding='utf-8', newline='\n').write('\n'.join(s))
note = 'Numbers are counts from our reading; "some", "few", "regular" and "now and then" are estimates.'
add_after_table('08-what-players-liked.md', '| 1 | Being naughty', note)
add_after_table('09-what-players-disliked.md', '| 1 | Chores', note)
p = '04-art-and-look.md'
s = open(p, encoding='utf-8').read()
a = 'over a startled person (`064`).'
assert s.count(a) == 1
open(p, 'w', encoding='utf-8', newline='\n').write(s.replace(a, 'over a startled person (`064-two-geese-scare-the-boy.jpg`).'))
print('ok')
