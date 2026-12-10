from heapq import heappop, heappush
data=open("./data/day10.txt").read()

maps = []
starts = []
ends = []
for reg in data.split("\n\n"):
    mp = []
    sts = []
    ens = []
    for y, l in enumerate(reg.splitlines()):
        r = []
        for x, t in enumerate(l):
            r.append(t != "#")
            if t == "@":
                sts.append((x, y))
            if t == "S":
                ens.append((x, y))
        mp.append(r)
    starts.append(sts)
    ends.append(ens)
    maps.append(mp)

def solve_start(mp, start, end):
    i = 0
    stack = [(0, i, start)]
    i+=1
    vs = set([start])
    while stack:
        d, _, (x,y) = heappop(stack)

        if (x,y) == end:
            return d

        for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            nx, ny = x+dx, y+dy

            if ny < 0 or ny >= len(mp):
                continue
            if nx < 0 or nx >= len(mp[ny]):
                continue
            if not mp[ny][nx]:
                continue
            if (nx, ny) in vs:
                continue

            vs.add((nx, ny))
            heappush(stack, (d+1, i, (nx,ny)))
            i+=1

def solve_shelter(mp, start):
    sp = {}
    stack = [(0, 0, start)]
    i=1
    vs = set([start])
    while stack:
        d, _, (x,y) = heappop(stack)
        sp[x, y] = d
        for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            nx, ny = x+dx, y+dy
            if ny < 0 or ny >= len(mp):
                continue
            if nx < 0 or nx >= len(mp[ny]):
                continue
            if not mp[ny][nx]:
                continue
            if (nx, ny) in vs:
                continue
            vs.add((nx, ny))
            heappush(stack, (d+1, i, (nx,ny)))
            i+=1
    return sp

def solve_starts(mp, starts, ends, sp):
    stack = [(0 + max(sp[j][p] for j, p in enumerate(starts)), 0, 0, starts)]
    i = 1
    vs = set([starts])
    while stack:
        _, d, _, ps = heappop(stack)

        if ps == ends:
            return d

        for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            np = []
            for x, y in ps:
                nx, ny = x+dx, y+dy
                if ny < 0 or ny >= len(mp):
                    np.append((x, y))
                elif nx < 0 or nx >= len(mp[ny]):
                    np.append((x, y))
                elif not mp[ny][nx]:
                    np.append((x, y))
                else:
                    np.append((nx, ny))

            np = tuple(np)
            if np in vs:
                continue
            vs.add(np)

            nh = max(sp[j][p] for j, p in enumerate(np))
            heappush(stack, (d + nh + 1, d + 1, i, np))
            i+=1

tot=1
for mp,sts,ens in zip(maps,starts,ends):
    tot *= sum(solve_start(mp,st,en) for st,en in zip(sts,ens))
print(tot)

tot=1
for mp,sts,ens in zip(maps,starts,ends):
    sp = [solve_shelter(mp, en) for en in ens]
    tot *= solve_starts(mp, tuple(sts), tuple(ens), sp)
print(tot)
