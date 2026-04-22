N = int(input())
M = int(input())

INF = float("INF")
arr = [[INF]*(N+1) for _ in range(N+1)]

for i in range(N+1):
    arr[i][i]=0

for _ in range(M):
    i,j,c=map(int,input().split())
    arr[i][j]=min(arr[i][j],c)

for k in range(1,N+1):
    for i in range(1,N+1):
        for j in range(1,N+1):
            arr[i][j]=min(arr[i][j],arr[i][k]+arr[k][j])

for row in arr[1:]:
    for v in row[1:]:
        print( v if v!=INF else 0,end=' ' )
    print()