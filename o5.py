import sys

data = list(map(int, sys.stdin.read().split()))
n = data[-1]

A = [i for i in data[:-1] if i != n]

print(*A)
print(len(A))
