p='/home/user/gmwork/games/081-it-takes-two/01-gameplay.md'
s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('it is the talking that players remember (P751-type praise, see `08`)','the talking is what many players remember (see `08`)')
r('some players say that the pairs are only "red keys and blue keys": a button','some players say that the gifts are "nothing more than red or blue keys" (N866): a button')
r('a button that only one can reach (N866), a wire','a button that only one can reach, a wire')
r('a weak player becomes good: "it was the happiest i ever heard her" is how one tells of the partner winning the tug of war or button duel (P755).','a weak player becomes good; when his partner won a button-mashing duel, her laughter "was the happiest i ever heard her in my life" (P755).')
r('Many checkpoints; a small sign shows the saving (P434, N773).','Many checkpoints (P434, N204); a sign shows the saving, though one player found that it really saves only at certain story points (N773).')
r('P2, P8, P85, N203. Runs without internet since 29 May 2024 without an EA account (Steam news); before that even local play asked for the EA sign-in (N316, N352, N389)','P2, P8, P85, N203. Since 29 May 2024 no EA account is needed for this (Steam news); before that even local play asked for the EA sign-in (N316, N352, N389)')
open(p,'w',encoding='utf-8').write(s)
