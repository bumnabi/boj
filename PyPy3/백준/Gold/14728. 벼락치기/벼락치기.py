def mii():
    return map(int,input().split())

N,T=mii()
chapter=[tuple(mii()) for _ in range(N)]
dp=[[0]*(T+1) for _ in range(N+1)]

for i,(k,s) in enumerate(chapter):
    for j in range(1,T+1):
        if (j-k)>=0:
            dp[i+1][j] = max(dp[i][j-k]+s,dp[i][j])
        else:
            dp[i+1][j] = dp[i][j]

print(dp[-1][-1])