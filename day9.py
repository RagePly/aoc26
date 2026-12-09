from tracemalloc import start
from heapq import heappop, heappush
from pprint import pprint
from collections import defaultdict
from time import time, perf_counter
from itertools import product, chain
data=open("./data/day9.txt").read().splitlines()
m=list(map(list, data))
mp={(x, y): set("-|FLJ7") if t == "." else set(t) for y,r in enumerate(m) for x,t in enumerate(r)}

# Disjoint set
def find(t, x):
    if t[x][0] == x:
        return x
    t[x] = [find(t, t[x][0]), t[x][1]]
    return t[x][0]

def add(t, x):
    if x not in t:
        t[x] = [x, 0]

def same(t, x, y):
    x = find(t, x)
    y = find(t, y)
    return x == y

def union(t, x, y):
    x = find(t, x)
    y = find(t, y)
    if x == y:
        return False
    # x highest rank
    if t[x][1] < t[y][1]:
        y,x = x,y
    t[y] = [x, t[y][1]]
    if t[x][1] == t[y][1]:
        t[x] = [t[x][0], t[x][1] + 1]

    return True

def resolve(tree, cons, mp, p2):
    while True:
        made_changes=False
        for (x, y), t in mp.items():
            l=len(t)

            if l > 1:
                if y == 0 or mp[x,y-1] <= set("#-LJ"):
                    t.difference_update("|JL")
                if y == len(m)-1 or mp[x,y+1] <= set("#-7F"):
                    t.difference_update("|7F")
                if x == 0 or mp[x-1,y] <= set("#|7J"):
                    t.difference_update("-7J")
                if x == len(m[0])-1 or mp[x+1,y] <= set("#|FL"):
                    t.difference_update("-FL")

                if y != 0 and mp[x,y-1] <= set("|7F"):
                    t.difference_update("-F7")
                if y != len(m)-1 and mp[x,y+1] <= set("|JL"):
                    t.difference_update("-JL")
                if x != 0 and mp[x-1,y] <= set("-LF"):
                    t.difference_update("|LF")
                if x != len(m[0])-1 and mp[x+1,y] <= set("-J7"):
                    t.difference_update("|J7")

            if p2 and len(cons[x,y]) < 2:
                if t <= set("|JL") and mp[x,y-1] <= set("|F7"):
                    if (x,y-1) not in cons[x,y]:
                        made_changes = True
                    cons[x,y].add((x,y-1))
                    union(tree, (x,y), (x,y-1))
                if t <= set("|F7") and mp[x,y+1] <= set("|JL"):
                    if (x,y+1) not in cons[x,y]:
                        made_changes = True
                    cons[x,y].add((x,y+1))
                    union(tree, (x,y), (x,y+1))
                if t <= set("-J7") and mp[x-1,y] <= set("-LF"):
                    if (x-1,y) not in cons[x,y]:
                        made_changes = True
                    cons[x,y].add((x-1,y))
                    union(tree, (x, y), (x-1,y))
                if t <= set("-FL") and mp[x+1,y] <= set("-J7"):
                    if (x+1,y) not in cons[x,y]:
                        made_changes = True
                    cons[x,y].add((x+1,y))
                    union(tree, (x, y), (x+1,y))

            if p2 and l > 1:
                if y != 0 and mp[x,y-1] & set("|F7") and (x,y-1) not in cons[x,y] and same(tree, (x,y), (x,y-1)):
                    t.difference_update("|JL")
                if y != len(m) - 1 and mp[x,y+1] & set("|JL") and (x,y+1) not in cons[x,y] and same(tree, (x,y), (x,y+1)):
                    t.difference_update("|F7")
                if x != 0 and mp[x-1,y] & set("-FL") and (x-1,y) not in cons[x,y] and same(tree, (x,y), (x-1,y)):
                    t.difference_update("-J7")
                if x != len(m[0]) - 1 and mp[x+1,y] & set("-J7") and (x+1,y) not in cons[x,y] and same(tree, (x,y), (x+1,y)):
                    t.difference_update("-FL")

            if len(t) < l:
                made_changes = True

        if not made_changes:
            break

def score(mp):
    s=0
    for (x,y), t in mp.items():
        p = 1 + 1000*x + y
        s += {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}.get("".join(t), 0) * p
    return s

tree = {}
for x, y in mp:
    add(tree, (x, y))
cons = defaultdict(set)

resolve(tree, cons, mp, False)
print(score(mp))

# Don't allow the path to connect
resolve(tree, cons, mp, True)
for t in mp.values():
    if len(t) == 0:
        t.update("-|FLJ7")
# Now do
resolve(tree, cons, mp, False)
print(score(mp))
