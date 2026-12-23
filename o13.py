import sys
data = sys.stdin.read().split()

def check(d1,d2):
    d = d1 if len(d1) > len(d2) else d2
    for k, v in d.items():
        if k in d2 and k in d1:
            if d1[k] != d2[k]: return False
        else: return False
    return False
def con_dict(s):
    d = {}
    for i in s:
        d[i] = d.get(i,0)+1
    return d

S = data[1:]
B = []
for s in S:
    B.append(con_dict(s))


