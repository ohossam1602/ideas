import os, io, re, sys

base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


def load(f):
    with open(os.path.join(base, f), encoding='utf-8', newline='') as h:
        return h.read()


def save(f, t):
    with open(os.path.join(base, f), 'w', encoding='utf-8', newline='') as h:
        h.write(t)


def rep(f, t, old, new):
    n = t.count(old)
    print(f, 'x%d' % n, old[:60])
    return t.replace(old, new) if n == 1 else t


# caption also in keep.txt
f = '_work/keep.txt'
t = load(f)
t = rep(f, t, 'a stack of 4 pink hellebore bouquets for 360 florins',
        'a stack of 4 pink hellebore bouquets with "Price 360" (for one or for all four: not shown)')
save(f, t)

# 08: one label; a reason without a player review is marked as a guess
f = '08-what-players-liked.md'
t = load(f)
out, g, s = [], 0, 0
for line in t.split('\n'):
    if line.startswith('- **Why it works:**'):
        rest = line[len('- **Why it works:**'):]
        if re.search(r'\b[PN]\d+', rest):
            line, s = '- **Why:**' + rest, s + 1
        else:
            line, g = '- **Why (guess):**' + rest, g + 1
    out.append(line)
t = '\n'.join(out)
print(f, 'sourced', s, 'guess', g)
t = rep(f, t, 'Even in the negative reviews about one in five has a word of praise for the look (word search: 88 of 411).',
        'Even among the negative reviews 88 of 411 use a word for good looks (keyword hits, not read).')
t = rep(f, t, '(word search in several languages, rough)', '(word search in several languages, the hits read; rough)')
save(f, t)

# 09: same label; two reasons rewritten, own readings marked
f = '09-what-players-disliked.md'
t = load(f)
t = rep(f, t, '- **Reason:** each plant is calculated and drawn branch by branch, so the limit protects the computer.',
        '- **Why:** each plant is calculated and drawn branch by branch, so the limit protects the computer (P861).')
t = rep(f, t, '- **Reason:** luck is lovely', '- **Why (guess):** luck is lovely')
t = rep(f, t, '- **Reason:** the rules do not change: no plant needs different care, no season, soil or neighbour matters.',
        '- **Why:** players find that the rules never change: no kind seems to need other care, and season, soil or neighbours do not seem to matter (N121, N371; others disagree, see `01-gameplay.md`).')
t = rep(f, t, '- **Reason:** the precise cutting is', '- **Why (guess):** the precise cutting is')
t = rep(f, t, '- **Reason:** a single unclear answer turned a doubt into a wave.',
        '- **Why:** players point at faults in the portraits that they know from picture machines (N135, P1097). **Guess:** the film of objects, with no portraits, did not take the doubt away.')
t = t.replace('- **Reason (guess):**', '- **Why (guess):**').replace('- **Reason:**', '- **Why:**')
print(f, 'why lines:', len(re.findall(r'^- \*\*Why( \(guess\))?:\*\*', t, re.M)))
save(f, t)
