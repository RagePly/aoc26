from itertools import permutations
from collections import defaultdict
import numpy
import numpy.linalg as linalg

data=open("./data/day6.txt").read().splitlines()

adj=defaultdict(list)
for l in data:
    fr,tos=l.split("-")
    for to in tos.split(","):
        adj[fr].append(to)
        adj[to].append(fr)

crns=[n for n,tos in adj.items() if len(tos) == 2]

tl = crns[0]
top = [tl, adj[tl][0]]
m = { tl: (0, 0), top[-1]: (1, 0) }
x = 1
while top[-1] not in crns:
    for c in adj[top[-1]]:
        if c != top[-2] and len(adj[c]) <= 3:
            top.append(c)
            x += 1
            m[c] = (x, 0)
            break

y = 1
while not all(crn in m for crn in crns):
    row = []

    for c in adj[top[0]]:
        if c not in m:
            row.append(c)
            break
    x = 0
    m[row[x]] = (x, y)
    while len(row) < len(top):
        for c in adj[row[x]]:
            if c not in m and c in adj[top[x+1]]:
                row.append(c)
                x += 1
                m[row[x]] = (x, y)
                break
    top = row
    y += 1
L = y
tgt = L // 2

print(next(n for n, p in m.items() if p == (tgt, tgt)))

t1, t2, t3 = (47,30), (29,59), (56,35)
c1, c2, c3 = m["1"], m["2"], m["3"]

a = [
        [c1[0], c1[1], 1],
        [c2[0], c2[1], 1],
        [c3[0], c3[1], 1],
    ]
b = [
        [t1[0], t1[1], 1],
        [t2[0], t2[1], 1],
        [t3[0], t3[1], 1],
    ]
x, y = m["2026"]
gx, gy, _ = linalg.solve(a, b).T @ numpy.array([x, y, 1])
print(int(gx),int(gy),sep=",")

