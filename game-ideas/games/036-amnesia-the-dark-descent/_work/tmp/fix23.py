fn = 'images/index.md'
lines = open(fn, encoding='utf-8').read().split('\n')
n = 0
for i, l in enumerate(lines):
    if l.startswith('| 088-') or l.startswith('| 089-'):
        parts = l.split('|')
        if '(not for ours)' not in parts[3]:
            parts[3] = parts[3].rstrip() + ' (not for ours) '
            lines[i] = '|'.join(parts)
            n += 1
open(fn, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
print(n)
