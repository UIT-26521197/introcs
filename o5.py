n = int(input())
Arr = list(map(int,input().split()))

for i in range(int(n/2)):
    Arr[i], Arr[n-i-1] = Arr[n-i-1], Arr[i]

for i in Arr:
    print(i)
