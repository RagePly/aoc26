from collections import Counter
from operator import mul
from functools import reduce

data=open("./data/day1.txt").read().splitlines()
ctr=Counter(map(int, data))
print(reduce(mul, (k for k, _ in ctr.most_common(3))))
print(reduce(mul, (k for k, _ in list(ctr.most_common())[-3:])))

