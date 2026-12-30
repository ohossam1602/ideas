b='/home/user/gmwork/games/081-it-takes-two/'
def ed(f,pairs):
    s=open(b+f,encoding='utf-8').read()
    for a,c in pairs:
        assert s.count(a)==1,(f,a,s.count(a)); s=s.replace(a,c)
    open(b+f,'w',encoding='utf-8').write(s)
ed('12-sources.md',[('about 35 also singly','24 also singly, larger')])
ed('05-story-and-characters.md',[('P110 lists more than thirty: space films','P110 gives a long list: space films')])
ed('01-gameplay.md',[
('an unused adult needs about three hours','an inexperienced adult needed about three hours'),
('smashes glass, hits buttons, swings on nails','smashes glass, swings on nails'),
('throws them into yellow-painted wood and calls them back','throws them into yellow-painted wood'),
])
