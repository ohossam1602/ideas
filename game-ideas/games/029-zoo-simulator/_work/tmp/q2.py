exec(open('tmp/kwc.py',encoding='utf-8').read())
pos=[r for r in rows if r['kind']=='positive']
print('positive',len(pos),'with text(>=15 chars)', sum(len(r['text'].strip())>=15 for r in pos))
pat=re.compile(r'relax|chill|cos[yz]|calm|peace|soothing|entspann|gem[uü]tlich|ruhig|расслаб|спокой|уют|релакс|медитат|relaj|tranquil|relaxa|relaxa|détent|detend|reposant|relaks|odpręż|rahat|sakin|放松|休闲|治愈|轻松|悠闲|解压|のんびり|癒|まったり|ゆったり|편안|힐링|rilass|розслаб|спокій|ontspan|avslapp', re.I)
hits=[r['n'] for r in pos if pat.search(r['text'])]
print('relax-like:',len(hits), hits)
neg=[r for r in rows if r['kind']=='negative']
