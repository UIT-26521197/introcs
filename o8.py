import sys
data = sys.stdin.read().split("\n")

S = data[1:]
n = int(data[0])
L = []
for i in S:
    L.append(len(i))


L.sort()
for i in L:
    for j in S:
        if len(j) == i:
            print(j)
            S.remove(j)
            break

