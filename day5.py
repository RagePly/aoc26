from itertools import product
data=open("./data/day5.txt").read().split()

def apply(disp,op):
    disp=list(disp)
    if op[1:-1].isdigit():
        if len(disp) == 1 and disp[0] == '0':
            disp = [op[1:-1]]
        else:
            disp = disp + [op[1:-1]]
    elif "->" in op:
        fr, to = op[1:-1].split("->")
        disp = [to if d == fr else d for d in disp]
    elif "*" in op:
        disp = list(str(int("".join(disp)) * int(op[2:-1])))
    elif "/" in op:
        disp = list(str(int("".join(disp)) // int(op[2:-1])))
    elif op == "[oct]":
        disp = list(oct(int("".join(disp)))[2:])
    elif op == "[bksp]":
        if len(disp) == 1:
            disp = ['0']
        else:
            disp.pop()
    return disp

uniq = set()
for seq in product(data, repeat=3):
    disp = ['0']
    for op in seq:
        disp = apply(disp, op)
    uniq.add(int("".join(disp)))
print(sum(uniq))

uniq=set()
todo=[['0']]
while todo:
    disp = todo.pop()
    for op in data:
        new_disp = apply(disp, op)
        if len(new_disp) > 4:
            continue
        dgt = int("".join(new_disp))
        if dgt in uniq:
            continue
        uniq.add(dgt)
        todo.append(new_disp)

print(sum(uniq))
