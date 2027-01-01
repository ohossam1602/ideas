exec(open('/home/claude/gmwork/games/043-visage/_work/tmp/check4/c.py').read().split("if __name__")[0])
for n in ['P412','P397','N221','N227','N257','N533','P192','N581','N532','N28','N845','P20','N686','N695','N388','N740']:
    t=[r for r in rs if r['n']==n][0]['text']
    print(n,[re.sub(r'\s+',' ',t[max(0,m.start()-120):m.end()+120]) for m in re.finditer(r'\d+ ?(-\d+ )?(hours?|minutes|h\b)|janitor|pause|loading|standing',t)][:5])
