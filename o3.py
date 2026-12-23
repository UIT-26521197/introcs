s1 = input()
s2 = input()

n = len(s1)
k = len(s2)

maxid = -1
i = 0
while i < (n-k)+1:
    if s1[i:i+k] == s2:
        maxid = i
    i += 1

print(maxid)
