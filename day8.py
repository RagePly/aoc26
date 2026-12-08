from math import sqrt, floor

data=open("./data/day8.txt").read().splitlines()
seed,pwds,pwdl=[l.split(": ")[-1] for l in data]

sl=len(seed)
pwds=int(pwds)
pwdl=int(pwdl)

def sol(i):
    while i >= sl:
        # Is this allowed???
        N = floor((sqrt(8*(i-sl) + 1) + 1) / 2)
        L = sl + (N+1)*N//2
        base = L - N
        off = i - base
        sub_base = 2*N - 2
        i = sub_base - off
    return seed[i]

solve = lambda r: "".join(map(sol, r))

O = 100000000000000
print(solve(range(pwds-1,pwds-1+pwdl)))
print(solve(range(O+pwds-1, O+pwds-1+pwdl)))
