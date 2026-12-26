p="10-similar-games.md"
L=open(p,encoding="utf-8").read().split("\n")
M={6:("14.99 (on sale 1.49)","US$24.99 (on sale 2.49)"),12:("15.99 (8.56)","US$39.99 (21.99)"),18:("19.99 (7.99)","US$24.99 (9.99)"),
24:("5.73 (2.57)","US$19.99 (8.99)"),30:("9.99 (3.99)","US$19.99 (7.99)"),36:("10.00 (3.50)","US$19.99 (6.99)"),42:("18.99 (1.51)","US$18.99 (1.51)"),
48:("14.49 (10.14)","US$29.99 (20.99)"),54:("10.49 (3.35)","US$19.99 (6.39)"),60:("9.29 (4.64)","US$17.99 (8.99)"),66:("10.49 (5.76)","US$19.99 (10.99)"),72:("12.99 (1.29)","US$19.99 (1.99)")}
for n,(a,b) in M.items():
    assert L[n-1].count(a)==1,(n,a,L[n-1][:80]); L[n-1]=L[n-1].replace(a,b)
old="Prices are the Steam list shown to this PC (a regional dollar list that is lower than the US list; in the same list Hotel Renovator is 17.99, on sale at 3.59)."
assert old in L[2],L[2]
L[2]=L[2].replace(old,"Prices are US Steam prices read the same day with the US country setting; the number in brackets is the sale price of that day. Hotel Renovator itself is US$24.99, on sale US$4.99.")
open(p,"w",encoding="utf-8").write("\n".join(L)); print("ok")
