mii=lambda:map(int,input().split())

N,M,R = mii()
item=[0]+list(mii())

INF = float("INF")
arr = [[INF]*(N+1) for _ in range(N+1)]

for i in range(N+1):
    arr[i][i]=0

for _ in range(R):
    i,j,c=mii()
    arr[i][j]=min(arr[i][j],c)
    arr[j][i]=min(arr[j][i],c)

for k in range(1,N+1):
    for i in range(1,N+1):
        if arr[i][k]==INF: continue
        for j in range(1,N+1):
            arr[i][j]=min(arr[i][j],arr[i][k]+arr[k][j])

ans=0
for y in range(N+1):
    t=0
    for x in range(N+1):
        if arr[y][x]<=M: 
            t+=item[x]
            ans=max(ans,t)

print(ans)