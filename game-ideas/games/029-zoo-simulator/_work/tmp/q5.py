exec(open('tmp/kwc.py',encoding='utf-8').read())
show('wet guests', r'nass|abspritz|bespritz|nassspritz|besucher[^.]{0,60}(wasser|strahl|kärcher)|(wasser|kärcher|reiniger)[^.]{0,60}besucher|spray[^.]{0,40}(guest|visitor|people)|обли|mojar|arroser|molhar', n=2, w=220, limit=8)
show('simba', r'simba|симба', n=2, w=150, limit=8)
