from itertools import combinations
from heapq import heappop, heappush
data=open("./data/day12.txt").read()

def solve_path(mp, s, e):
    stack = [(0, 0, s)]
    i = 0
    v = set()
    while stack:
        d, _, (x, y) = heappop(stack)

        if (x, y) == e:
            return d

        for dx, dy in [(1,0),(0,1),(0,-1),(-1,0)]:
            nx, ny = x + dx, y + dy

            if ny < 0 or ny >= len(mp) or nx < 0 or nx >= len(mp[0]) or not mp[ny][nx]:
                continue
            if (nx, ny) in v:
                continue
            v.add((nx, ny))
            heappush(stack, (d+1, i, (nx, ny)))
            i += 1

def solve_room(mp):
    pos = [(len(mp[0])//2, 0), (0, len(mp)//2), (len(mp[0])-1,len(mp)//2), (len(mp[0])//2,len(mp)-1)]

    g = {}
    for (sl, s), (el, e) in combinations(zip("ULRD", pos), 2):
        s = solve_path(mp, s, e)
        if s is not None:
            g[sl,el] = s
            g[el,sl] = s

    return g

def rev(d):
    return dict(zip("LRDU", "RLUD"))[d]

C = {}
# Memoized recursive eval
def solve_rec(room, sd, ed, rl, mrs, sols):
    sol = sols[room]
    mr = mrs[room]

    if rl == 1 + 8: # initial + 8 steps
        return sol.get((sd, ed), None)

    if (room, sd, ed, rl) in C:
        return C[room, sd, ed, rl]

    pos = {"L": (0, len(mr)//2),
           "R": (len(mr[0])-1, len(mr)//2),
           "U": (len(mr[0])//2, 0),
           "D": (len(mr[0])//2, len(mr)-1),
    }

    e = pos[ed]
    stack = [(0, 0, *pos[sd], sd, [])]
    i = 0
    v = set([*pos[sd], sd])

    while stack:
        d, _, x, y, dr,p = heappop(stack)
        p = p + [(mr[y][x], d)]

        if (x, y) == e:
            C[room, sd, ed, rl] = d
            return d

        for dx, dy, dd in [(1, 0, "L"), (-1,0,"R"), (0,-1,"D"), (0,1,"U")]:
            nx, ny = x+dx, y+dy
            if nx < 0 or nx >= len(mr[0]) or ny < 0 or ny >= len(mr):
                continue

            # don't go backwards
            if dd == rev(dr):
                continue

            if (nx,ny,dd) in v:
                continue
            v.add((nx,ny,dd))

            sp = solve_rec(mr[y][x], dr, rev(dd), rl+1, mrs, sols)
            if sp is None:
                continue

            if (nx,ny) == e:
                exit_step = solve_rec(mr[ny][nx], dd, ed, rl+1, mrs, sols)
                if exit_step is None:
                    continue
                # only +1 to exit the first recursive block but not the exit
                heappush(stack, (d + sp + 1 + exit_step,i,nx,ny,ed,p))
            else:
                # +1 to exit the recursive block
                heappush(stack, (d + sp + 1,i,nx,ny,dd,p))
            i += 1
    C[room,sd,ed,rl] = None

mrs = {}
sols = {}

for room in data.split("\n\n\n"):
    name, rec, mun = room.split("\n\n")

    mr = [list(l) for l in rec.splitlines()]
    mp = [[t != '#' for t in l] for l in mun.splitlines()]

    _, l = name.split()
    sol = solve_room(mp) # build LL-lookup
    l = l[1:-2]

    mrs[l] = mr
    sols[l] = sol

print(solve_rec("T", "L", "R", 0, mrs, sols))
