N=int(input())
dp=[10**8]*(N+1)

dp[0]=0
coins=[1,2,5,7]
for i,coin in enumerate(coins):
    for j in range(N+1):
        if j-coin>=0 and dp[j]>dp[j-coin]+1:
            dp[j]=dp[j-coin]+1
print(dp[N])