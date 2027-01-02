import pathlib
B=pathlib.Path("/home/user/gmwork/games/036-amnesia-the-dark-descent")
def run(fn,reps):
    p=B/fn; t=p.read_text("utf-8")
    for x,y in reps:
        assert t.count(x)==1,(fn,t.count(x),x[:90])
    for x,y in reps: t=t.replace(x,y)
    p.write_text(t,"utf-8"); print(fn,len(t.split()))
