import sys; sys.path.insert(0,".")
from count import D
for x in sys.argv[2:]:
    print(x,D[x][1],D[x][2],D[x][3][:int(sys.argv[1])]); print()
