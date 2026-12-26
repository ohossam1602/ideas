import json,re,sys
sys.stdout.reconfigure(encoding="utf-8")
rows=[json.loads(l) for l in open('reviews/raw.jsonl',encoding='utf-8')]
def long_en(r): return r['language']=='english' and len(r['text'].split())>=8
pos=[r for r in rows if r['n'].startswith('P')]; neg=[r for r in rows if r['n'].startswith('N')]
pe=[r for r in pos if long_en(r)]; ne=[r for r in neg if long_en(r)]
print('english 8+ words: pos',len(pe),'neg',len(ne))
themes={
 'each hospital different/new': r"(each|every|new|different) (new )?(level|hospital|map|scenario|area|region|location|stage)s?[^.!?]{0,90}(different|unique|own|variety|varied|challeng|twist|something new|new thing|new mechanic|new illness|new disease|new room)",
 'special hospitals named': r"\b(mitton|duckworth|topless|overgrowth|roquefort|chasm|mudbury|flottering|tumble|smogley|croquembouche|blighton|flemington|sweaty palms|grockle|pelican|rotting hill|melt downs|goldpan)\b",
 'templates / copy': r"\b(template|copy|copy ?/? ?paste|blueprint)",
 'sandbox/free play': r"\b(sandbox|free ?play)",
 'decorate/customise': r"\b(decorat|customi[sz]|wallpaper|rugs?\b|paintings?|workshop)",
 'sick, disabled, anxiety, baby, stress, comfort': r"\b(disab|chronic|anxiety|panic|depress|cancer|illness myself|comfort game|stress(ful)? (day|relief)|baby|therap|calm)",
 'nurse/doctor/health worker myself': r"\b(as a nurse|as a doctor|i'?m a (real )?(nurse|doctor)|i am a (real )?(nurse|doctor)|work in (a )?(hospital|healthcare)|nhs)\b",
 'satire of real health care': r"\b(nhs|healthcare system|health care system|american health|us health|capitalis|insurance)",
 'gameplay loop satisfying': r"\b(satisf(y|ying|action|ied))",
 'faithful': r"\b(spiritual successor|successor|theme hospital|bullfrog)",
}
for name,rx in themes.items():
    c=re.compile(rx,re.I)
    a=[r['n'] for r in pe if c.search(r['text'])]; b=[r['n'] for r in ne if c.search(r['text'])]
    print(f"{name}: pos {len(a)} ({100*len(a)/len(pe):.0f}%) neg {len(b)} ({100*len(b)/len(ne):.0f}%) | {' '.join(a[:22])} || {' '.join(b[:12])}")
zh=[r for r in pos if r['language'] in('schinese','tchinese')]; zhn=[r for r in neg if r['language'] in('schinese','tchinese')]
for name,rx in {'voice/dubbing':'配音|语音|語音','radio/broadcast':'广播|廣播|电台|電台','localisation':'本地化|翻译|翻譯|中文','repetition':'重复|重複|枯燥|无聊|無聊|腻|膩'}.items():
    c=re.compile(rx); print(name,'zh pos',sum(bool(c.search(r['text'])) for r in zh),'of',len(zh),'neg',sum(bool(c.search(r['text'])) for r in zhn),'of',len(zhn))
from collections import Counter
print('languages pos',Counter(r['language'] for r in pos).most_common(16)); print('languages neg',Counter(r['language'] for r in neg).most_common(16))
