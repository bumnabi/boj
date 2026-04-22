N=int(input())

arr=[]
for _ in range(N):
    arr = arr + list(map(int,input().split()))
    arr.sort(reverse=True)
    arr=arr[:N]

print(arr[-1])