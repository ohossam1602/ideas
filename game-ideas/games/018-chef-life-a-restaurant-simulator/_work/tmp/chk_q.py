import json, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
root = sys.argv[1]
R = [json.loads(l) for l in open(root + '/_work/reviews/raw.jsonl', encoding='utf-8') if l.strip()]
def norm(s): return re.sub(r'[^\w]+', ' ', s.lower().replace('’', "'")).strip()
for r in R: r['_t'] = norm(r['text'])
for f in ['08-what-players-liked.md', '09-what-players-disliked.md', '07-controls-and-interface.md', '05-story-and-characters.md', '06-sound-and-music.md', '00-overview.md', '01-gameplay.md', '03-progression-and-economy.md']:
    for i, line in enumerate(open(root + '/' + f, encoding='utf-8'), 1):
        for m in re.finditer(r'"([^"]{8,})"', line):
            q = m.group(1)
            nq = norm(q)
            hits = [r for r in R if nq and nq in r['_t']]
            tail = line[m.end():m.end()+110].strip()
            if hits:
                h = hits[0]
                print(f[:2], i, '|', q[:45], '|', h['n'], h['kind'][:3], 'h=%s' % h['hours_then'], 'hp=%s' % h['helpful'], h['language'][:5], '(n=%d)' % len(hits), '|| says:', tail[:70])
            elif 'translated' in line or f[:2] in ('08','09'):
                print(f[:2], i, '|', q[:45], '| NOT IN REVIEWS || says:', tail[:70])
