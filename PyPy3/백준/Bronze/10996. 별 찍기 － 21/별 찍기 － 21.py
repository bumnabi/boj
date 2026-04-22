N=int(input())
arr=[[' ']*N for _ in range(2*N)]

dy,dx=[1,-1],[1,1]
for j in range(0,2*N,2):
    y=j
    x=0
    for i in range(N):
        arr[y][x]='*'
        y+=dy[i%2]
        x+=dx[i%2]

for row in arr:
    print(*row,sep='')