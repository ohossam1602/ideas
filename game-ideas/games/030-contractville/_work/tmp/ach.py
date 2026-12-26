import sys,re
sys.stdout.reconfigure(encoding="utf-8")
names="""Fine Addition To Collection
Welcome to CreekHarbour
Home, my sweet home
New Venture
Captain
Labourer
Foreman
Civil Engineer
Wrecker
Demolition Expert
Destroyer
Logistics Novice
Super Carrier
Cargo Baron
Contract Rookie
Contract Ace
Contractor
Skilled Master
Millionaire
Wealth Owner
Landowner
Land King
Estate Emperor
Lord of the Lands
Spotless
Spotless Specialist
Sparkling Master
Neat Picker
Trash Collector
Garbage Guru
Home Decorator
Interior Stylist
Design Virtuoso
All the Way
Oh, Shiny
Campaign Contract
Propaganda Pro
Propaganda Master
Awareness Advocate
Nature's Nurse
Green Reviver
Nature's Guardian Angel
Forest Guardian
Current Affairs
Stream Beam
Small Seeds Big Deeds
Seeds to Trees
Deeds to Dreams, Growth
Greener City
Hands-On Approach
Slaps-On Approach
Like a Slap Machine
Crime Cleaner
Cleanup Crusader
All for The Museum
All for The CITY
Play Cleanup
McRide in Style
Hail to the Driver
Ride and Shine
Chauffeur
Take Me There
Take Me Far Away
Fly Me To The Moon
Cargo Novice
Cargo Professional
Cargo Conqueror
Handle with Care
Careful Courier
Smooth Operator
Zero Breaks
First Wheels
Fuelled-Up
E-Car-Go
Your First Microwave
Low Battery""".split("\n")
s=open("02-content.md",encoding="utf-8").read()
def norm(x): return re.sub(r"[^a-z0-9]+"," ",x.lower().replace("\u2019","'").replace("'",""))
a=s.lower()
i=s.find("## "); 
secs=re.split(r"(?m)^## ",s)
ach=[x for x in secs if x.lower().startswith(("15.","14.","13.")) and "achievement" in x[:80].lower()]
body=norm(ach[0]) if ach else norm(s)
print("achievement section:", ach[0].split("\n")[0] if ach else "NOT FOUND; searching whole file")
missing=[n for n in names if " "+norm(n).strip()+" " not in " "+body+" "]
print(len(names),"names;", "missing:",missing)
