from collections import Counter
from itertools import product
from operator import mul
from functools import reduce

data=open("./data/day2.txt").read()
c="roygbv"
dst={(s,e): ((c.find(e) - c.find(s))%len(c) if e != s else len(c)) for s, e in product(c, repeat=2)}

x=0
for o in data.strip():
    x += dst[c[x%len(c)],o]
print(x)

d=Counter(data.strip())
x=0
while d:
    xd,k=max((dst[c[x%6],e],e) for e in d.keys())
    x+= xd + 6*(d[k]-1)
    del d[k]
print(x)
