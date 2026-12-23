import sys
data = sys.stdin.read().split("\n")

s1 = data[0]
s2 = data[1]
Dict1 = {}
Dict2 = {}
for i in s1:
    Dict1[i] = Dict1.get(i,0)+1
for i in s2:
    Dict2[i] = Dict2.get(i,0)+1

def check(d1,d2):
    d = d1 if len(d1) > len(d2) else d2
    for k, v in d.items():
        if k in d2 and k in d1:
            if d1[k] != d2[k]: return "NO"
        else: return "NO"
    return "YES"
print(check(Dict1, Dict2))

    

