N,K=map(int,input().split())
coins=[int(input()) for _ in range(N)]

dp=[[0]*(K+1) for _ in range(2)]
dp[0][0]=1

a,b=1,0
ans=0
for i,coin in enumerate(coins):
    for k in range(K+1):
        dp[a][k]=dp[b][k]
        
        if k-coin>=0:
            dp[a][k]+=dp[a][k-coin]
    ans=dp[a][k]
    a,b=b,a

print(ans)