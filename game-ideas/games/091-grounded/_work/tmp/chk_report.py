fd='/home/user/gmwork/games/091-grounded/_work/tmp/'
rows=[ [x.strip() for x in l.rstrip('\n').split('|')] for l in open(fd+'chk_rows2.txt',encoding='utf8') if l.strip()]
rows.sort(key=lambda c:c[0])
head=open(fd+'chk_head.md',encoding='utf8').read(); tail=open(fd+'chk_tail.md',encoding='utf8').read()
t=head.rstrip()+'\n\n## Exact corrections\n\n'+f'{len(rows)} rows, tested by script: each old text stands word for word and exactly once in its file, also when the rows are put in one after the other.\n\n| FILE | old text | new text | source |\n|---|---|---|---|\n'
t+=''.join('| '+' | '.join(r)+' |\n' for r in rows)+'\n'+tail
open('/home/user/gmwork/checks/091-1.md','w',encoding='utf8').write(t)
print(len(t),len(rows))
