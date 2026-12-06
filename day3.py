from itertools import combinations
data=open("./data/day3.txt").read().splitlines()
h=len(data)
w=len(data[0])

s=0
for y in range(h):
    for x in range(w):
        if data[y][x] != "#": continue
        for d in range(1,min(w-x, h-y)):
            if all(c=="#" for c in [data[y][x+d],data[y+d][x],data[y+d][x+d]]):
                s += 1
print(s)

s=0
coords=[(x,y) for y in range(h) for x in range(w) if data[y][x]=='#']
found=set()
for (x1,y1), (x2,y2) in combinations(coords,2):
    dx=x2-x1
    dy=y2-y1
    
    x3=x2-dy
    y3=y2+dx

    if not (0 <= x3 < w and 0 <= y3 < h and data[y3][x3] == '#'):
        continue

    x4=x3-dx
    y4=y3-dy

    if not (0 <= x4 < w and 0 <= y4 < h and data[y4][x4] == '#'):
        continue
    
    k=tuple(sorted([(x1,y1),(x2,y2),(x3,y3),(x4,y4)]))
    if k in found:
        continue

    found.add(k)
    s += 1 
print(s)
