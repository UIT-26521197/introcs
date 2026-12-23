import sys
data = list(map(int,sys.stdin.read().split()))

l = data[0]
t = data[1]
A = data[2:]

d = {}

for i in range(l):
    x = t - A[i]
    if x in d:
        print(d[x]+1,i+1)
        break
    d[A[i]] = i

else:
    print(-1)
    


