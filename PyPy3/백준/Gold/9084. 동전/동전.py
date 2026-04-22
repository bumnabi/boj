def solve(m,coins,T):
    dp=[[0]*(T+1) for _ in range(m+1)]
    dp[0][0]=1
    for i,coin in enumerate(coins):
        for j in range(0,T+1):
            if j-coin>=0:
                dp[i+1][j]=dp[i+1][j-coin]+dp[i][j]
            else:
                dp[i+1][j]=dp[i][j]

    print(dp[-1][-1])

N=int(input())
for _ in range(N):
    m=int(input())
    coins=list(map(int,input().split()))
    target=int(input())
    solve(m,coins,target)