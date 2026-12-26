exec(open('tmp/kwc.py',encoding='utf-8').read())
show('french care', r'caresse|abreuvoir|mangeoire', n=2, w=220, limit=4)
show('german boring hour', r'nach (ca\.? )?(einer|1) ?(Stunde|h)\b[^.]{0,60}|egal welches Tier|immer das ?(selbe|gleiche)', n=2, w=200, limit=5)
show('german only highlight', r'highlight|lichtblick|Einzige', n=2, w=220, limit=8)
