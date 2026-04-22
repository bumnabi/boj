from collections import deque

V,E=map(int,input().split())

INF=float('INF')
arr=[[INF]*(V+1) for _ in range(V+1)]
for i in range(V+1):
    arr[i][i]=0

for _ in range(E):
    a,b,c=map(int,input().split())
    arr[a][b]=min(arr[a][b],c)

for k in range(1,V+1):
    for j in range(1,V+1):
        for i in range(1,V+1):
            arr[i][j]=min(arr[i][j],arr[i][k]+arr[k][j])

ans = 10**10
for i in range(1,V+1):
    for j in range(1,V+1):
        if arr[i][j]==0 or arr[j][i]==0: continue
        ans=min(ans,arr[i][j]+arr[j][i])

print(-1 if ans==10**10 else ans)