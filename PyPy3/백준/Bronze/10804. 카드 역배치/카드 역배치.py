arr=list(range(21))

for i in range(10):
    s,e=map(int,input().split())
    arr=arr[:s] + arr[e:s-1:-1] + arr[e+1:]
print(*arr[1:])