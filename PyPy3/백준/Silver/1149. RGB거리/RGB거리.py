n=int(input())

dp=[[0,0,0] for _ in range(n)]
dp[0]=list(map(int,input().split()))
for i in range(1,n):
    r,g,b=map(int,input().split())
    dp[i][0] = r+min(dp[i-1][1],dp[i-1][2])
    dp[i][1] = g+min(dp[i-1][0],dp[i-1][2])
    dp[i][2] = b+min(dp[i-1][0],dp[i-1][1])

print(min(dp[-1]))