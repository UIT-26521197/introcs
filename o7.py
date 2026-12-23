import sys
A = list(map(int,sys.stdin.read().split()))

mean = sum(A)/len(A)
B = []
for i in A:
    if i < mean:
        B.append(i)

print(*B)
print(*A)
