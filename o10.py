import sys
s = sys.stdin.read()
d = {}

ls = len(s)
for i in range(ls):
    d[s[i]] = d.get(s[i], 0) + 1

sdict = dict(sorted(d.items(), key=lambda item: (-item[1], item[0])))

for k, v in sdict.items():
    if k == "\n":
        continue
    else:
        print(k, v)
