N,M=map(int,input().split())
arr=[tuple(map(int,input().split())) for _ in range(M)]

dp=[0]*(N+1)
for i,(day,page) in enumerate(arr):
    for x in range(N,0,-1):
        if x-day >= 0:
            dp[x]=max(dp[x-day]+page,dp[x])
print(dp[-1])