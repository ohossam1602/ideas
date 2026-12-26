p='06-sound-and-music.md'
s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r('- The decoration tune is too loud or "has terrible parts in it" (P159, N185).','- The decoration tune "has terrible parts in it" (N185); another player finds it too loud (P159, Chinese).')
r('- Guests judge the music in their remarks, for example "The music here could be better, but Soundtrack is fine."',
  '- Guests judge the music in their remarks, for example "The music here could be better, but Soundtrack is fine." (`050-customer-info-tourist-remarks.jpg`)')
open(p,'w',encoding='utf-8').write(s)
