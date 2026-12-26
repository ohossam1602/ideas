import re,glob,io,sys
files=glob.glob("pages/*.txt")+["steam/news.md","steam/store.md","steam/community.json","steam/review-history.tsv"]
texts={f:io.open(f,encoding="utf-8",errors="replace").read() for f in files}
checks=[
 ("founded2015",r"2015.{0,120}Gromadowski|Gromadowski.{0,120}2015"),
 ("skisniper",r"Ski Sniper"),
 ("consolelabs",r"Console Labs"),
 ("unity",r"2022\.3\.62"),
 ("zloty",r"(2|two) million (zloty|PLN)|2 mln|PLN 2"),
 ("wish290",r"290[ ,.]?000"),
 ("ccu6500",r"6[ ,.]?500"),
 ("49000",r"49[ ,.]?000"),
 ("250000",r"250[ ,.]?000"),
 ("400000",r"400[ ,.]?000"),
 ("600000",r"600[ ,.]?000"),
 ("million",r"(1|one) million (copies|players|sold)|milion"),
 ("15million",r"1\.5 million|1,5 million"),
 ("376",r"\b376\b"),
 ("demo2020",r"25 September|September 25"),
 ("mobilway",r"MobilWay"),
 ("quest",r"Meta Quest|Quest (2|3)"),
 ("ps423",r"4\.23"),
 ("2814",r"2[ ,.]?814"),
 ("18lang",r"18 languages|Languages.{0,400}"),
 ("esrb",r"Mature 17|ESRB"),
]
for name,pat in checks:
    rx=re.compile(pat,re.I|re.S)
    hit=None
    for f,t in texts.items():
        m=rx.search(t)
        if m:
            s=t[max(0,m.start()-90):m.end()+90].replace("\n"," ")
            hit=(f.split("/")[-1].split(chr(92))[-1][:34],s[:230]); break
    print(name,"->",hit)
