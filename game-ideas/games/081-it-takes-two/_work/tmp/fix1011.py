b='/home/user/gmwork/games/081-it-takes-two/'
def ed(f,pairs):
    s=open(b+f,encoding='utf-8').read()
    for a,c in pairs:
        assert s.count(a)==1,(f,a,s.count(a)); s=s.replace(a,c)
    open(b+f,'w',encoding='utf-8').write(s)
ed('10-similar-games.md',[
('## Side by side\n','## Side by side\nCells without a review number are general knowledge, not proven here.\n'),
('What is known only in general is marked "(general knowledge, not proven here)".','What is known only in general carries the words: general knowledge, not proven here.'),
])
ed('11-how-ours-could-be-better.md',[
('one small promise to the partner for the evening ("I don\'t say: jump now").','one small promise to the partner for the evening, for example not to give orders while the other jumps.'),
])
