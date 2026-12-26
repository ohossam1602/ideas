base='D:/Omar Games/games/029-zoo-simulator/'
def sub(f,old,new,count=1):
    s=open(base+f,encoding='utf-8',newline='').read()
    c=s.count(old)
    if c!=count: print('PROBLEM',f,c,old[:60]); return
    open(base+f,'w',encoding='utf-8',newline='').write(s.replace(old,new))
    print('ok',f,old[:50])
sub('05-story-and-characters.md',"- a **name** that you give it (players chose names such as Bruce, Milo and Maggie, or their favourite football club),",
    "- a **name** that you give it (Bruce in one review, Milo and Maggie in the press test, the fans of a football club on a gazelle in `060-gazelle-and-the-care-tasks.jpg`),")
