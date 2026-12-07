from itertools import product, combinations
from pprint import pprint
from functools import reduce
data=open("./data/day7.txt").read().splitlines()

locs={}
deps={}
rdeps={}
for l in data:
    if "at" in l:
        x,_,_,c = l.split()
        locs[x] = tuple(map(int,c.split(",")))
    elif "from" in l:
        x,_,d,_,y = l.split()
        dval = tuple(map(int,d.split(",")))
        if not x in deps:
            deps[x] = []
        deps[x].append(("from",y,dval))
        if y not in rdeps:
            rdeps[y]=[]
        rdeps[y].append(("from",x,dval))
    elif "between" in l:
        x,_,_,y,_,z = l.split()
        if x not in deps:
            deps[x] = []
        deps[x].append(("between",y,z))
        if y not in rdeps:
            rdeps[y]=[]
        rdeps[y].append(("between",x,z))
        if z not in rdeps:
            rdeps[z]=[]
        rdeps[z].append(("between",x,y))

# Simplify common patterns
new_deps={}
for s, dep in deps.items():
    # If two between rules's respective children are linked by the 
    #   same offset (one is reversed), then the target of that rule
    #   also share that offset.
    #       X
    #       |\ v
    #       | \
    #       S  X'
    #       |\ |
    #       | \|
    #       Y  S'
    #        \ | 
    #      -v \|
    #          Y'
    for t,x,y in dep:
        if t != "between":
            continue
        
        # A hint, not a catch-all
        if (x in deps and x in rdeps) and (y in rdeps and y not in deps):
            dfrom = x
            dto = y
        elif (y in deps and y in rdeps) and (x in rdeps and x not in deps):
            dfrom = y
            dto = x
        else:
            continue

        offFrom = None
        offTo = None
        for fd, td in product(deps[dfrom], rdeps[dto]):
            if fd[0] != "from" or td[0] != "from":
                continue

            # Match reversed vectors
            if fd[2][0] == -td[2][0] and fd[2][1] == -td[2][1]:
                offFrom = fd
                offTo = td

        # Catch all criteria
        if offFrom is None or offTo is None:
            continue

        dest = None
        # Find the mirrored "between" rule (S')
        for fd, td in product(rdeps[offFrom[1]], rdeps[offTo[1]]):
            if fd[0] != "between" or td[0] != "between":
                continue
            if fd[1] == td[1]:
                assert dest is None
                dest = fd[1]

        # Add the link
        if not s in new_deps:
            new_deps[s] = []
        if not dest in new_deps:
            new_deps[dest] = []
        new_deps[s].append(("from", dest, offFrom[2]))
        new_deps[dest].append(("from", s, offTo[2]))
    
    # "Two between-rules that share direct children are the same"
    for t, x, y in dep:
        if t != "between":
            continue
        
        if x not in rdeps or y not in rdeps:
            continue

        # Find the other equivalend between-rule
        for xd, yd in product(rdeps[x], rdeps[y]):
            # If there's a between rules that is shared by both children, we have a match
            if not (xd[0] == "between" and yd[0] == "between" and xd[1] == yd[1] and xd[1] != s):
                continue
                
            if s not in new_deps:
                new_deps[s] = []
            new_deps[s].append(("from", xd[1], (0, 0)))
            if xd[1] not in new_deps:
                new_deps[xd[1]] = []
            new_deps[xd[1]].append(("from", s, (0, 0)))

    # "If one node is defined by a between rules where these ules share one direct child, 
    # their other, respective childs are the same"
    for xd, yd in combinations(dep, 2):
        if xd[0] != "between" and yd[0] != "between":
            continue

        xref = set(xd[1:])
        yref = set(yd[1:])

        # Common children between the two rules
        comm = xref & yref

        # Uncommon children between the two rules
        ncom = xref ^ yref

        if len(comm) != 1:
            continue

        # Pair up uncommon
        l, r = ncom
        if l not in new_deps:
            new_deps[l] = []
        new_deps[l].append(("from", r, (0,0)))
        if r not in new_deps:
            new_deps[r] = []
        new_deps[r].append(("from", l, (0,0)))

# Add these updated rules to the depedency resolver
for k,v in new_deps.items():
    if k not in deps:
        deps[k] = []
    deps[k].extend(v)

C={}
def reset():
    # Cleanup the cache if a new node has been resolved
    global C
    Clean = { k: v for k, v in C.items() if v is not None }
    C.clear()
    C.update(Clean)

def resolve(tgt,path=None):
    # Just try the first rule that works
    global C
    path = path or []
    if tgt in C:
        return C[tgt]
    if tgt in locs:
        C[tgt] = locs[tgt]
        reset()
        return locs[tgt]
    if tgt in path:
        C[tgt] = None
        return C[tgt]
    path = path + [tgt]
    if tgt in deps:
        for t,x,y in deps[tgt]:
            if t == "from":
                v = resolve(x, path)
                if v is not None:
                    C[tgt] = v[0]+y[0],v[1]+y[1]
                    reset()
                    return C[tgt]
            else:
                v1 = resolve(x, path)
                v2 = resolve(y, path)
                if v1 is not None and v2 is not None:
                    C[tgt] = ((v1[0] + v2[0])//2, (v1[1] + v2[1])//2)
                    reset()
                    return C[tgt]
    if tgt in rdeps:
        for t,x,y in rdeps[tgt]:
            if t == "from":
                v = resolve(x, path)
                if v is not None:
                    C[tgt] = v[0]-y[0],v[1]-y[1]
                    reset()
                    return C[tgt]
            else:
                v1 = resolve(x, path)
                v2 = resolve(y, path)
                if v1 is not None and v2 is not None:
                    C[tgt] = (2*v1[0] - v2[0], 2*v1[1] - v2[1])
                    reset()
                    return C[tgt]
    C[tgt] = None
    return C[tgt]

print(",".join(map(str,resolve("SHOVEL"))))
print(",".join(map(str,resolve("X"))))
