import os,json,re
here=os.path.dirname(os.path.abspath(__file__))
rows=[json.loads(l) for l in open(os.path.join(here,'..','reviews','raw.jsonl'),encoding='utf-8') if l.strip()]
old=r"music|musik|musiqu|m[uú]sica|muzyk|muzik|müzi|hudb|soundtrack|sound track|\bost\b|\bsong|\btheme\b|\btunes?\b|banger|jazz|audio|sound design|trilha|bande[- ]son|colonna sonora|banda sonora|музык|саундтрек|音乐|音樂|bgm|音效|配乐|配樂|歌|음악|브금|サウンド|曲"
extra=r"muziek|musiik|muzic|\bzene|μουσικ|canci|chanson|canzon|\blied|音楽|เพลง|موسيق|nhạc|\bsounds?\b|\bson\b|trackl|\btrack"
new=re.compile(extra,re.I); o=re.compile(old,re.I)
# 1) reviews matched only by the extra words
for r in rows:
    t=r['text'].replace('\n',' ')
    if not o.search(t):
        m=new.search(t)
        if m: print(r['n'],'|',t[max(0,m.start()-60):m.end()+60])
print('--- recheck of beat-only hits')
for r in rows:
    if r['n'] in 'P10 P65 P140 P173 P183 P258 P284 P300 P335 P383 P386 P470 P501 P537 P567 P571 P575 P731 P812 P871 P925 P936'.split():
        t=r['text'].replace('\n',' '); ms=list(o.finditer(t))
        print(r['n'],'|',' ~ '.join(t[max(0,m.start()-70):m.end()+70] for m in ms[:3]) or '(no music word)')
