N,K=map(int,input().split())

dp=[[-1]*(K+1) for _ in range(N+1)]
l=[list(map(int,input().split())) for _ in range(N)]

for i in range(K+1):
    dp[0][i]=0
for i in range(N):
    w_t,w_m,b_t,b_m=l[i]
    for j in range(K+1):
        if j-w_t >= 0 and dp[i][j-w_t]!=-1:
            dp[i+1][j] = max(dp[i][j-w_t]+w_m,dp[i+1][j])
        if j-b_t >= 0 and dp[i][j-b_t]!=-1:
            dp[i+1][j] = max(dp[i][j-b_t]+b_m,dp[i+1][j])

print(dp[-1][-1])