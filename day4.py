from itertools import permutations
data=open("./data/day4.txt").read().splitlines()

def sol(inp):
    s=0
    for bc in inp:
        for size in range(1, len(bc)+1):
            bucket = ['?' for _ in range(size)]
            for i, c in enumerate(bc):
                if c == '?': continue
                if bucket[i%size] == '?' or bucket[i%size] == c:
                    bucket[i%size] = c
                else:
                    break
            else:
                s += size
                break
    return s

print(sol(data))
print(sol(["".join(data)]))
