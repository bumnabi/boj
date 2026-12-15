N,W=map(int,input().split())
jewel=[tuple(map(int,input().split())) for _ in range(N)]
# print(jewel)

dp=[0]*(W+1)

for w,p in jewel:
    for j in range(W+1):
        if j-w>=0:
            dp[j]=max(dp[j-w]+p,dp[j])
print(dp[W])