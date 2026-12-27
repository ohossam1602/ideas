import re,json,glob
base='/home/user/gmwork/games/098-superliminal/'
R=[json.loads(l) for l in open(base+'_work/reviews/raw.jsonl',encoding='utf8')]
R=[d for d in R if d.get('n')]
man=' '.join(open(f,encoding='utf8').read() for f in glob.glob(base+'[01]*.md'))
cited=set(re.findall(r'\b[NP]\d{1,4}\b',man))
nouns=r'whale|duck|fish|balloon|\bsnow|rain|umbrella|forest|tree|beach|ocean|swimming|sofa|fridge|freezer|office|storage|library|mall|parking|theat|church|train|\bbus\b|\bcar\b|planet|\bsun\b|\bsky\b|window|painting|graffiti|mirror|shadow|silhouett|bridge|plank|fan\b|vent|pipe|generator|knife|paint\b|red room|bathroom|toilet|sink|shower|\bbed\b|alarm clock|snooze|television|\btv\b|whiteboard|poster|sign\b|note\b|paper|soda|vending|can of|popcorn|banana|egg|cheese|wedge|cake|apple|cube|dice|chess|pawn|\bking\b|queen|rook|knight|bishop|moon|star(s|ry)|constell|dollhouse|doll house|little house|bouncy|castle|pool|keyhole|escher|kaleidos|staircase|elevator|lift|loading screen|credits|dog|cat\b'
r=re.compile(nouns,re.I)
out=[]
for d in R:
    if d['n'] in cited: continue
    t=d['text']; hs=set(m.group(0).lower() for m in r.finditer(t))
    if len(hs)>=3: out.append((len(hs),d['n'],d['language'],sorted(hs)))
out.sort(reverse=True)
print(len(cited),len(out))
for o in out[:70]: print(*o)
