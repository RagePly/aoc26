data=open("./data/day11.txt").read()
code = data.splitlines()

acc = 2026
for l in code:
    _, _, x, _, y, *a = l.split()
    if a:
        _, _, c, z = a
        if c == "<" and acc >= int(z):
            continue
        if c == ">" and acc <= int(z):
            continue

    if x == "acc":
        acc = acc + int(y)
    else:
        acc = int(x) - acc

print(acc)

accs=[(2026,2026)]
for l in reversed(code):
    _, _, x, _, y, *a = l.split()
    naccs = []
    for acc in accs:
        if a:
            _,_,c,z = a
            z=int(z)
            if x == "acc":
                y=int(y)
                if c == "<":
                    if acc[1] >= z:
                        naccs.append((max(acc[0],z), acc[1]))
                    if acc[0]-y < z:
                        naccs.append((acc[0]-y,min(acc[1]-y,z-1)))
                else:
                    if acc[0] <= z:
                        f1 = True
                        naccs.append((acc[0],min(acc[1],z)))
                    if acc[1]-y > z:
                        f2 = True
                        naccs.append((max(acc[0]-y,z+1), acc[1]-y))
            else:
                x=int(x)
                if c == "<":
                    if acc[1] >= z:
                        naccs.append((max(acc[0],z), acc[1]))
                    if x-acc[1] < z:
                        naccs.append((x-acc[1], min(x-acc[0],z-1)))
                else:
                    if acc[0] <= z:
                        naccs.append((acc[0], min(acc[1],z)))
                    if x-acc[0] > z:
                        naccs.append((max(x-acc[1],z+1), x-acc[0]))
        else:
            if x == "acc":
                y=int(y)
                naccs.append((acc[0]-y,acc[1]-y))
            else:
                x=int(x)
                naccs.append((x-acc[1], x-acc[0]))

    # Fuse ranges
    accs=sorted(naccs)
    while True:
        for i in range(len(accs)-1):
            if accs[i+1][0] <= accs[i][1]+1:
                r=accs.pop(i+1)
                l=accs.pop(i)
                accs.insert(i, (l[0],r[1]))
                break
        else:
            break

print(sum(r-l+1 for l,r in accs))
