p='04-art-and-look.md'
s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("can be told from guests at once (`063-counter-with-three-baristas.jpg`).","can be told from guests at once; cleaners wear green (`063-counter-with-three-baristas.jpg`, `100-counter-money-number.jpg`).")
r("The social group is shown mainly by an icon in the windows, less by the model.","The social group is read more from the icon in the windows than from the model (our reading).")
r("and few drinking poses (P308, P357; a wish for more interaction is common in Chinese reviews).","and too little interaction between people (P308, P357; P102 in Chinese).")
r("35 at most against about 50 at low (N195);","35 at maximum settings and about 50 at very low (N195);")
r("7. Real-brand parody and street clutter that reads as stock assets (one player calls all of it AI or bought assets, N155; he has no proof).",
  "7. One player calls everything either AI art or bought assets (N155), without proof; but his review has 229 helpful votes, so the suspicion alone does harm.")
r("- **Animals** are the best loved figures:","- **Key art** shows a golden sunlit cafe that does not exist in the game (`001`): the promise is warmer and smoother than the game itself.\n- **Animals** are the best loved figures:")
open(p,'w',encoding='utf-8').write(s)
