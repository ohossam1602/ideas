import io
p="01-gameplay.md"
s=io.open(p,encoding="utf-8").read()
a="Not found: exact numbers of enemy health and weapon damage, the exact size of the perception bar per level (looked in guides, wiki pages, news and reviews)."
assert s.count(a)==1
s=s.replace(a,"Not found: exact numbers of enemy health and the exact size of the perception bar per level (looked in guides, wiki pages, news and reviews). Weapon damage as one player measured it is in `02-content.md`, section 9.")
io.open(p,"w",encoding="utf-8",newline="\n").write(s)
print("ok")
