import json,re,glob,sys
exec(open('/home/claude/gmwork/games/099-the-witness/_work/tmp/rem.py').read().split('rest=')[0])
for n in sys.argv[1:]:
    s=re.sub(r'\s+',' ',D[n]['text']).strip();k=cut.get(n,0)
    print(f'[{n} {D[n]["date"]} {D[n]["hours_then"]}h]',s[:len(s)-k] if k else s,'\n')
