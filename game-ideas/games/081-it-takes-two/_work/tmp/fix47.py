b='/home/user/gmwork/games/081-it-takes-two/'
def ed(f,pairs):
    s=open(b+f,encoding='utf-8').read()
    for a,c in pairs:
        assert s.count(a)==1,(f,a,s.count(a)); s=s.replace(a,c)
    open(b+f,'w',encoding='utf-8').write(s)
ed('04-art-and-look.md',[
(' The film scenes in the house keep them short and mostly show Rose alone or from the side.',''),
('Story scenes have hand-animated faces; brows and lids carry the joke (002, 041).','In story scenes the faces do much: brows, lids and mouth carry the joke (002, 041); P68 praises the small movements of the doll faces.'),
])
ed('07-controls-and-interface.md',[
('N649 ("every skip-able cut-scene"), N979, P963','N979, N649 ("every skip-able cut-scene"), P963'),
('(P545, P738-type remark in N738: possible each time)','(P545; possible each time one enters: N738)'),
])
ed('06-sound-and-music.md',[('| Bad | N797. |','| Bad | N797 dislikes it altogether. |')])
