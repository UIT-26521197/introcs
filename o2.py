str = input()
cha = input()

s = ""
n = len(str)
for i in range(n):
    if str[i] != cha:
        s += str[i]

print(s)
