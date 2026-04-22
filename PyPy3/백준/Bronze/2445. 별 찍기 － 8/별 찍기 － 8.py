N=int(input())

arr=[[' ']*2*N for _ in range(2*N-1)]
for i in range(1,N+1):
    for j in range(i):
        arr[i-1][j]='*'
        arr[i-1][2*N-1-j]='*'

for i in range(N+1,2*N):
    for j in range(2*N-i):
        arr[i-1][j]='*'
        arr[i-1][2*N-1-j]='*'

for row in arr:
    print(*row,sep='')