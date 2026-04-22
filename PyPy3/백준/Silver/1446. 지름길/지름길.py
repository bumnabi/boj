def dfs(i,pe,dist):
    global ans
    for j in range(i,N):
        cs,ce,cdist=arr[j]
        if pe<=cs and ce<=D:
            dfs(i+1,ce,dist+cs-pe+cdist)

    if pe<=D:
        dist+=D-pe
        ans=min(ans,dist)
    
N,D=map(int,input().split())
arr=[list(map(int,input().split())) for _ in range(N)]
arr.sort()
ans=10**10
dfs(0,0,0)
print(ans)