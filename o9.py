import sys
data = list(map(int,sys.stdin.read().split()))

sl = data[0]
Arr = data[1:]

Dict = {}
for i in Arr:
    Dict[i] = Dict.get(i,0)+1

for key, val in Dict.items():
    print(key, val, end = "\n")


